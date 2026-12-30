#!/usr/bin/env python3
"""
build_catalog.py -- Owned-catalog builder for the My-AI-Skills library (Phase 1, Child A).

WHAT IT DOES (local only; no network, no installs, no executing skill code)
  Scans ~/workspace/custom-skills/*/SKILL.md (the user's already-installed skill
  bodies), parses frontmatter tolerantly, classifies each skill, detects
  duplicates, applies heuristic security flags (text/filename patterns only --
  nothing inside a skill folder is ever executed or imported), and writes:
    - SKILLS-CATALOG.csv / SKILLS-CATALOG.xlsx   (library root, 20 columns)
    - CLASSIFIER.md                              (library root, rules below)
    - .state/owned-stats.json                    (counts + example dup groups)
    - README.md index in each top category folder (+ existing subfolders,
      Other/, Unverified/, Quarantined/)
    - Duplicate-Reports/README.md + DUPLICATE-REPORT.md
  Skill bodies are NOT copied or moved; rows point at custom-skills/<folder>.

CLASSIFIER (transparent keyword scoring; full rules also in CLASSIFIER.md)
  Disciplines A-O map to category folders:
    A AI-Agents | B Development | C Testing-QA (incl. DevTools) | D DevOps |
    E Databases | F Image-Generation | G Video-Generation | H Marketing |
    I SEO | J UI-UX | K Research / Analytics | L Business | M Security |
    N Documentation / Education | O Other (Blockchain-Web3 gets its own folder;
    Finance/Ecommerce/etc. are Other subcategories; else Other/Unclassified).
  Each (category, subcategory) has a keyword group (KEYWORD_GROUPS below, in
  tie-break order: specific disciplines first, generic Development late).
  Score per keyword, counted once per field: folder+name x3, tags/frontmatter
  category x2, description+body-excerpt (headings + first paragraph) x1. Highest group wins; ties go to the
  group listed first. Best score < 2 -> Other/Unclassified.
  This is a heuristic: a skill about e.g. "database security testing" lands in
  exactly one category. Re-running after editing KEYWORD_GROUPS reclassifies.

DUPLICATES (nothing is deleted)
  Duplicate-name: same normalized name (lowercase, non-alphanumerics removed).
  Duplicate-description: same SHA-256 of normalized full description
    (empty/short <20 chars excluded).
  Duplicate-content: same SHA-256 of normalized first body paragraph,
    first 500 chars (paragraphs <50 chars excluded, headings skipped).

SECURITY FLAGS (heuristic triage only -- NOT a safety verdict)
  Per folder: script/executable file counts by extension (.py/.sh/.ps1/.js/
  .mjs/.cjs/.ts/.tsx/.rb/.php/.exe/.bat/.cmd, shebang-less; filenames only).
  In SKILL.md text: shell-command patterns, credential keywords (flagged by
  name/count only -- values are never copied), network-call patterns, and
  obfuscation markers (long base64-like blobs, eval/exec, encoded payloads).
  Many legitimate skills mention these words in prose; flags mean "look
  before trusting", not "malicious". Absence of flags proves nothing.
  Priority = "Review-High" if obfuscation markers are present OR
  (credential keywords AND network patterns AND >=1 script file); else
  "Normal". Quarantine candidates = Review-High count (report only).

HONESTY RULES
  Security Grade is always NOT RATED (no grade source read). License/source
  come only from frontmatter; unknown license = UNVERIFIED, unknown source =
  blank. "Last Updated" is the SKILL.md file modification date, not a
  verified upstream release date. Descriptions truncated to ~300 chars.

Dependencies: Python stdlib + openpyxl (XLSX only).
"""
import csv
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

LIBRARY = Path(__file__).resolve().parent.parent
SKILLS_ROOT = Path.home() / "workspace" / "custom-skills"

COLUMNS = [
    "Skill ID", "Skill Name", "Category", "Subcategory", "Description",
    "Original Source URL", "GitHub Repository", "Installation Command",
    "Security Grade", "Verification Status", "License", "Last Updated",
    "Dependencies", "Compatible Agents", "Installation Status",
    "Duplicate Status", "Audit Notes", "Local Folder", "Tags", "Priority",
]

TOP_CATEGORIES = [
    "AI-Agents", "Development", "DevOps", "Databases", "Testing-QA",
    "Security", "Image-Generation", "Video-Generation", "Marketing", "SEO",
    "UI-UX", "Research", "Analytics", "Business", "Documentation",
    "Education", "Blockchain-Web3", "Other",
]

# (discipline, category, subcategory, keywords) -- ORDER = tie-break order.
KEYWORD_GROUPS = [
    # I. SEO (before Marketing: SEO skills often mention marketing)
    ("I", "SEO", "Technical-SEO", ["technical seo", "seo audit", "site audit seo", "crawl budget", "indexing", "sitemap", "robots txt", "canonical", "hreflang", "core web vitals", "search console", "gsc", "structured data", "schema markup", "indexnow"]),
    ("I", "SEO", "Keyword-Research", ["keyword research", "keyword difficulty", "search volume", "keyword clustering", "serp"]),
    ("I", "SEO", "Local-SEO", ["local seo", "google business profile", "local search"]),
    ("I", "SEO", "GEO-AEO", ["geo seo", "aeo", "answer engine", "generative engine", "ai overviews", "llms txt"]),
    ("I", "SEO", "SEO", ["seo", "search engine optimization", "backlink", "link building", "on page seo", "off page seo", "rank tracking", "organic traffic", "meta tags"]),
    # M. Security
    ("M", "Security", "Pentesting", ["pentest", "penetration test", "red team", "exploit", "vulnerability scan", "bug bounty", "ethical hacking"]),
    ("M", "Security", "AppSec", ["owasp", "appsec", "threat model", "secure code", "sast", "dast", "code security", "xss", "sql injection", "csrf"]),
    ("M", "Security", "Security-Audit", ["security audit", "security review", "hardening", "compliance audit", "soc 2", "iso 27001", "gdpr compliance"]),
    ("M", "Security", "Security", ["security", "cybersecurity", "infosec", "encryption", "authentication security", "incident response", "blue team", "malware", "phishing", "firewall", "privilege escalation", "vulnerability", "threat", "iam", "access control", "permission audit", "access review", "secrets management", "1password", "password manager"]),
    # F. Image generation
    ("F", "Image-Generation", "ComfyUI", ["comfyui"]),
    ("F", "Image-Generation", "FLUX", ["flux", "flux.1", "flux2"]),
    ("F", "Image-Generation", "Midjourney", ["midjourney"]),
    ("F", "Image-Generation", "Stable-Diffusion", ["stable diffusion", "sdxl", "sd3", "lora training", "controlnet"]),
    ("F", "Image-Generation", "Nano-Banana", ["nano banana", "nano-banana", "gemini image"]),
    ("F", "Image-Generation", "Image-Editing", ["image editing", "photo editing", "background removal", "image upscale", "upscaler", "inpainting", "outpainting", "image resize", "image resizer", "favicon"]),
    ("F", "Image-Generation", "Graphic-Design", ["graphic design", "logo design", "poster design", "brand identity", "illustration", "vector art", "svg design", "thumbnail design"]),
    ("F", "Image-Generation", "Image-Generation", ["image generation", "generate image", "text to image", "image prompt", "ai image", "dall-e", "dalle", "imagen", "image model", "qr code design", "image", "photo generation", "picture generation", "visual generation", "openart", "seedream", "ideogram"]),
    # G. Video generation
    ("G", "Video-Generation", "Text-To-Video", ["text to video", "text-to-video", "video generation", "generate video", "ai video", "sora", "veo", "runway", "kling", "seedance", "pika"]),
    ("G", "Video-Generation", "Image-To-Video", ["image to video", "image-to-video", "animate image"]),
    ("G", "Video-Generation", "Video-Editing", ["video editing", "video editor", "edit video", "premiere", "davinci", "ffmpeg", "video captions", "subtitles", "shorts editing", "reels editing"]),
    ("G", "Video-Generation", "Animation", ["animation", "animated", "motion graphics", "2d animation", "3d animation", "lottie", "gsap animation"]),
    ("G", "Video-Generation", "Audio", ["audio generation", "music generation", "text to speech", "tts", "voiceover", "voice cloning", "podcast", "podcast production", "sound design", "speech synthesis", "transcription", "whisper"]),
    ("G", "Video-Generation", "Cinematic", ["cinematic", "cinematography", "film making", "filmmaking", "storyboard", "shot list"]),
    ("G", "Video-Generation", "VFX", ["vfx", "visual effects", "after effects", "compositing"]),
    ("G", "Video-Generation", "Video", ["video", "youtube video", "video production", "media production", "media generation", "short form video", "youtube", "tiktok video"]),
    # O (own folder). Blockchain / Web3
    ("O", "Blockchain-Web3", "Smart-Contracts", ["smart contract", "solidity", "hardhat", "foundry", "erc20", "erc721", "evm"]),
    ("O", "Blockchain-Web3", "DeFi-Crypto", ["defi", "crypto trading", "cryptocurrency", "tokenomics", "nft", "web3", "blockchain", "ethereum", "solana", "bitcoin", "wallet connect", "dapp"]),
    # E. Databases
    ("E", "Databases", "SQL", ["sql", "postgresql", "postgres", "mysql", "sqlite", "sql server", "query optimization"]),
    ("E", "Databases", "NoSQL", ["mongodb", "mongo", "redis", "cassandra", "dynamodb", "firestore", "supabase", "nosql", "vector database"]),
    ("E", "Databases", "ORM-Migrations", ["orm", "prisma", "drizzle", "mongoose", "database migration", "schema design", "database design"]),
    ("E", "Databases", "Databases", ["database", "databases", "data modeling", "etl pipeline", "data warehouse", "data pipeline", "query", "airtable", "spreadsheet database"]),
    # D. DevOps
    ("D", "DevOps", "CI-CD", ["ci/cd", "ci cd", "github actions", "gitlab ci", "jenkins", "continuous integration", "continuous deployment", "deployment pipeline"]),
    ("D", "DevOps", "Containers", ["docker", "kubernetes", "k8s", "container", "helm chart"]),
    ("D", "DevOps", "Cloud", ["aws", "azure", "gcp", "google cloud", "cloudflare", "vercel", "netlify", "terraform", "infrastructure as code", "serverless", "cloud deployment", "devops"]),
    ("D", "DevOps", "Monitoring", ["monitoring", "observability", "logging", "prometheus", "grafana", "sentry", "uptime", "site reliability", "sre"]),
    ("D", "DevOps", "DevOps", ["deploy", "deployment", "hosting", "nginx", "linux server", "vps", "linux", "infrastructure", "server administration", "system administration", "cloud infrastructure", "finops", "devsecops", "mlops"]),
    # C. Testing / QA / DevTools
    ("C", "Testing-QA", "Testing", ["unit test", "integration test", "e2e test", "end to end test", "playwright", "cypress", "jest", "vitest", "pytest", "test automation", "testing", "test suite", "tdd", "test driven", "evals", "evaluation", "verification", "validation", "acceptance test", "test"]),
    ("C", "Testing-QA", "QA", ["qa", "quality assurance", "manual testing", "bug report", "test case", "test plan", "regression test", "audit", "review", "quality", "checklist verification", "acceptance"]),
    ("C", "Testing-QA", "Code-Review", ["code review", "pull request review", "pr review", "linting", "linter", "eslint", "prettier", "static analysis"]),
    ("C", "Testing-QA", "DevTools", ["devtools", "developer tools", "debugging", "debug", "git workflow", "git ", "github workflow", "cli tool", "command line tool", "terminal", "vscode", "ide", "refactoring", "code quality", "performance optimization", "profiling", "claude code", "codex", "cursor ide", "github", "cli", "performance", "optimization", "developer experience", "dx", "tool design", "build tool", "package manager"]),
    # A. AI agents
    ("A", "AI-Agents", "MCP", ["mcp", "model context protocol", "mcp server"]),
    ("A", "AI-Agents", "RAG", ["rag", "retrieval augmented", "embeddings", "vector search", "semantic search", "knowledge base retrieval"]),
    ("A", "AI-Agents", "Orchestration", ["agent orchestration", "multi agent", "multi-agent", "agent swarm", "langgraph", "crewai", "autogen", "agent framework", "subagent", "orchestrator"]),
    ("A", "AI-Agents", "Memory", ["agent memory", "memory system", "long term memory", "context management", "context window"]),
    ("A", "AI-Agents", "Agent-Architecture", ["agent architecture", "ai agent", "ai agents", "agentic", "agent design", "autonomous agent", "agent skill", "skill creation", "skill smith", "claude skill", "agent harness", "agent", "agents", "ai", "agent behavior", "agent tooling", "gsd", "hermes agent", "openclaw", "claude"]),
    ("A", "AI-Agents", "Prompt-Engineering", ["prompt engineering", "prompt design", "system prompt", "prompt optimization", "prompt library", "prompt", "prompts"]),
    ("A", "AI-Agents", "LLM", ["llm", "large language model", "gpt", "claude api", "openai api", "anthropic", "fine tuning", "fine-tuning", "model training", "machine learning", "deep learning", "neural network", "ai model", "transformer", "pytorch", "tensorflow", "onnx", "hugging face", "huggingface", "inference", "ai ml", "ml pipeline", "model provider", "embeddings model", "llm judge", "judge model"]),
    ("A", "AI-Agents", "Automation", ["automation", "automate", "workflow automation", "n8n", "zapier", "make.com", "rube", "ai automation", "browser automation", "web scraping", "scraping", "data extraction", "workflow", "browser", "integration automation", "api automation", "webhook automation", "task automation"]),
    # J. UI / UX
    ("J", "UI-UX", "Accessibility", ["accessibility", "wcag", "aria", "screen reader", "a11y"]),
    ("J", "UI-UX", "Design-System", ["design system", "component library", "design tokens", "figma", "tailwind design"]),
    ("J", "UI-UX", "UX-Research", ["ux research", "user research", "usability", "user testing", "ux audit", "heuristic evaluation"]),
    ("J", "UI-UX", "UI-UX", ["ui design", "ux design", "ui/ux", "user interface", "user experience", "interface design", "web design", "landing page design", "responsive design", "visual design", "product design", "ui", "ux", "design", "color palette", "color system", "typography", "human interface", "microcopy", "prototype", "wireframe", "mockup", "design foundations", "visual identity"]),
    # H. Marketing
    ("H", "Marketing", "Social-Media", ["social media", "instagram marketing", "tiktok marketing", "twitter marketing", "linkedin marketing", "facebook ads", "social content", "content calendar"]),
    ("H", "Marketing", "Email-Marketing", ["email marketing", "newsletter", "email campaign", "drip campaign", "cold email"]),
    ("H", "Marketing", "Paid-Ads", ["paid ads", "google ads", "meta ads", "ad campaign", "advertising", "ppc", "ad creative", "retargeting"]),
    ("H", "Marketing", "Growth-CRO", ["growth marketing", "growth hacking", "conversion rate", "cro", "landing page conversion", "funnel", "lead generation", "lead gen"]),
    ("H", "Marketing", "Content-Marketing", ["content marketing", "content strategy", "blog writing", "copywriting", "sales copy", "content creation", "brand voice", "storytelling"]),
    ("H", "Marketing", "Marketing", ["marketing", "brand strategy", "branding", "go to market", "product launch", "audience growth", "influencer", "campaign", "audience", "customer acquisition", "content", "ads", "social"]),
    # K. Analytics / Research
    ("K", "Analytics", "Experimentation", ["a/b test", "ab test", "ab testing", "experiment design", "experimentation", "statistical significance"]),
    ("K", "Analytics", "Analytics", ["analytics", "data analysis", "data analytics", "dashboard", "business intelligence", "data visualization", "google analytics", "metrics", "kpi", "reporting", "spreadsheet analysis", "excel analysis", "pandas", "data science", "statistics", "analysis", "data", "excel", "spreadsheet", "chart", "visualization", "forecasting", "survey analysis"]),
    ("K", "Research", "Academic", ["academic", "research paper", "literature review", "thesis", "scholarly", "citation", "peer review", "scientific writing"]),
    ("K", "Research", "Research", ["research", "market research", "competitive analysis", "deep research", "web research", "investigation", "fact checking", "survey design", "competitor analysis", "competitive intelligence", "intelligence gathering", "dossier"]),
    # L. Business
    ("L", "Business", "Sales-CRM", ["sales", "crm", "cold outreach", "sales pipeline", "b2b sales", "negotiation", "proposal writing"]),
    ("L", "Business", "Product-Management", ["product management", "product manager", "product strategy", "roadmap", "prd", "user stories", "prioritization"]),
    ("L", "Business", "Operations-HR", ["operations", "human resources", "hiring", "recruiting", "onboarding", "project management", "agile", "scrum", "kanban", "team management", "business process", "sop"]),
    ("L", "Business", "Business", ["business", "startup", "entrepreneur", "business plan", "business model", "consulting", "strategy", "management consulting", "freelancing", "agency", "product", "client management", "customer success", "revenue", "operations management", "communication", "internal communications", "consultant", "business operations"]),
    # N. Documentation / Education
    ("N", "Documentation", "Technical-Writing", ["technical writing", "documentation", "docs writing", "api documentation", "readme", "user manual", "knowledge base", "wiki", "changelog"]),
    ("N", "Documentation", "Documentation", ["document writing", "writing assistant", "proofreading", "editing writing", "grammar", "summarization", "translation", "translate", "writing", "prose", "docs", "document", "document processing", "pdf", "presentation", "slides", "spreadsheet writing"]),
    ("N", "Education", "Education", ["education", "tutoring", "tutor", "teaching", "course creation", "curriculum", "lesson plan", "learning", "study guide", "exam prep", "flashcards", "e-learning", "elearning", "training program", "tutorial", "course", "learn", "academy", "guide to learning", "skill development"]),
    # B. Development (generic; late tie-break)
    ("B", "Development", "NextJS", ["nextjs", "next.js", "next js"]),
    ("B", "Development", "React", ["react", "react native", "redux", "zustand", "jsx"]),
    ("B", "Development", "TypeScript", ["typescript", "tsconfig"]),
    ("B", "Development", "JavaScript", ["javascript", "node.js", "nodejs", "node js", "deno", "bun", "npm package"]),
    ("B", "Development", "Python", ["python", "django", "flask", "fastapi", "pandas development"]),
    ("B", "Development", "Frontend", ["frontend", "front end", "html", "css", "tailwind", "vue", "angular", "svelte", "web component", "three.js", "threejs", "webgl", "html5", "css3", "animation css", "gsap"]),
    ("B", "Development", "Backend", ["backend", "back end", "api development", "rest api", "graphql", "microservices", "server side", "express", "authentication", "authorization", "websocket", "api", "spring boot", "springboot", "java", "dotnet", ".net", "ruby on rails", "rails", "payments integration", "stripe integration"]),
    ("B", "Development", "Mobile", ["mobile app", "ios development", "android development", "flutter", "swift", "kotlin", "expo"]),
    ("B", "Development", "FullStack", ["fullstack", "full stack", "web app", "web application", "saas development", "website development", "web development"]),
    ("B", "Development", "Development", ["software development", "programming", "coding", "developer", "code generation", "sdk", "api integration", "integration", "open source", "algorithm", "data structure", "compiler", "rust", "golang", "java ", "php", "laravel", "wordpress", "shopify development", "game development", "unity", "godot", "development", "engineering", "code", "coding", "codebase", "software", "architecture", "implementation", "functional programming", "app", "apps", "application development", "system design", "design patterns", "api integration", "integration", "framework", "library development"]),
    # O. Other subcategories
    ("O", "Other", "Finance", ["finance", "financial", "accounting", "bookkeeping", "invoice", "tax", "investing", "stock market", "trading strategy", "budgeting", "profit calculator", "pricing calculator", "payroll", "billing", "financial modeling", "financial model", "bookkeeper", "payments", "stripe", "revenue accounting", "excel financial", "valuation", "portfolio"]),
    ("O", "Other", "Ecommerce", ["ecommerce", "e-commerce", "online store", "shopify store", "woocommerce", "amazon seller", "etsy seller", "ebay seller", "dropshipping", "marketplace seller", "product listing", "shopping", "store", "marketplace", "retail", "merchandising"]),
    ("O", "Other", "Healthcare", ["healthcare", "medical", "health", "fitness", "nutrition", "mental health", "clinical", "patient"]),
    ("O", "Other", "Legal", ["legal", "contract law", "lawyer", "attorney", "terms of service", "privacy policy", "compliance legal"]),
    ("O", "Other", "Productivity", ["productivity", "task management", "note taking", "notes", "calendar management", "email management", "personal assistant", "time management", "todo", "organization", "inbox", "email triage", "personal productivity", "planning", "task"]),
    ("O", "Other", "3D-Design", ["3d modeling", "blender", "3d design", "cad", "3d printing"]),
    ("O", "Other", "Gaming", ["gaming", "game design", "video game", "esports"]),
    ("O", "Other", "Real-Estate", ["real estate", "property management", "rental property"]),
    ("O", "Other", "Travel", ["travel", "trip planning", "flight booking", "hotel booking", "itinerary"]),
    ("O", "Other", "Food", ["recipe", "cooking", "meal planning", "restaurant"]),
]

SCRIPT_EXTS = {".py", ".sh", ".ps1", ".js", ".mjs", ".cjs", ".ts", ".tsx",
               ".rb", ".php", ".exe", ".bat", ".cmd", ".pl", ".lua"}

SHELL_RE = re.compile(r"(?i)(\bbash\b|\bsh\s+-c\b|\bcurl\b|\bwget\b|powershell|rm\s+-rf|\bsudo\b|chmod\s+\+x|\bnpx\b|\bpip\s+install\b|\bnpm\s+install\b)")
CRED_RE = re.compile(r"(?i)(api[_-]?key|password|passwd|\btoken\b|\bsecret\b|credential|private[_-]?key|access[_-]?key)")
NETWORK_RE = re.compile(r"(?i)(https?://|fetch\(|requests\.(get|post|put|delete)|urllib|axios|http\.request|websocket|api call|webhook)")
OBFUSC_RE = re.compile(r"(?i)(\beval\s*\(|\bexec\s*\(|base64\s*[-d]|atob\s*\(|fromhex|bytes\.fromhex|encoded payload|obfuscat|[A-Za-z0-9+/]{120,}={0,2})")


def norm_text(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def truncate(s, n=300):
    s = re.sub(r"\s+", " ", (s or "")).strip()
    # Never carry long opaque blobs (possible encoded payloads) into catalog.
    s = re.sub(r"[A-Za-z0-9+/=_-]{80,}", "[long-token-redacted]", s)
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def parse_frontmatter(text):
    """Tolerant YAML-subset parser. Returns (dict, body, malformed_bool).
    Handles: key: value, quoted values, inline [a, b] lists, block lists,
    nested metadata: version, folded/literal block scalars (> / |)."""
    if not text.startswith("---"):
        return {}, text, False
    m = re.match(r"---[ \t]*\r?\n(.*?)\r?\n---[ \t]*\r?\n?", text, re.S)
    if not m:
        return {}, text, True
    raw, body = m.group(1), text[m.end():]
    data, malformed = {}, False
    lines = raw.splitlines()
    i = 0
    current_key = None
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        # block list item under current key
        item = re.match(r"^\s*-\s+(.*)$", line)
        if item and current_key:
            val = item.group(1).strip().strip("'\"")
            if isinstance(data.get(current_key), list):
                data[current_key].append(val)
            elif data.get(current_key) in ("", None):
                data[current_key] = [val]
            continue
        # nested key (e.g. metadata: / version: x) -> flatten as parent_child
        nested = re.match(r"^\s+([A-Za-z0-9_-]+):\s*(.*)$", line)
        if nested and current_key and not line[0].isalnum():
            k, v = nested.group(1).lower(), nested.group(2).strip().strip("'\"")
            if v:
                data.setdefault(f"{current_key}_{k}", v)
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not kv:
            if line[:1] in (" ", "\t") and current_key and isinstance(data.get(current_key), str):
                data[current_key] = (data[current_key] + " " + line.strip()).strip()
            else:
                malformed = True
            continue
        key, val = kv.group(1).lower(), kv.group(2).strip()
        current_key = key
        if val in (">", "|", ">-", "|-", ">+", "|+"):
            block = []
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(b for b in block if b)
        elif val.startswith("[") and val.endswith("]"):
            data[key] = [x.strip().strip("'\"") for x in val[1:-1].split(",") if x.strip()]
        elif val == "":
            data[key] = ""  # may become block list / nested
        else:
            # strip surrounding quotes only if balanced
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
                val = val[1:-1]
            data[key] = val
    return data, body, malformed


def first_paragraph(body):
    for chunk in re.split(r"\n\s*\n", body or ""):
        c = chunk.strip()
        if not c or c.startswith("#") or c.startswith("---"):
            continue
        c = re.sub(r"^[-*>#\s]+", "", c)
        if len(c) >= 20:
            return c
    return ""


def fallback_name_desc(folder, body):
    heading = re.search(r"^#\s+(.+)$", body or "", re.M)
    name = heading.group(1).strip() if heading else folder
    return name, first_paragraph(body)


def as_str(v):
    if isinstance(v, list):
        return ", ".join(str(x) for x in v)
    return str(v) if v not in (None, "") else ""


# Precompile keyword matchers on normalized text (hyphens -> spaces).
def kw_pattern(kw):
    k = norm_text(kw)
    return re.compile(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])")

COMPILED_GROUPS = [
    (disc, cat, sub, [(kw, kw_pattern(kw)) for kw in kws])
    for disc, cat, sub, kws in KEYWORD_GROUPS
]


def classify(folder, name, tags, fm_category, description, body_excerpt=""):
    fields = [
        (norm_text(folder + " " + name), 3),
        (norm_text(tags + " " + fm_category), 2),
        (norm_text(description + " " + body_excerpt), 1),
    ]
    best, best_score = None, 0
    for disc, cat, sub, kws in COMPILED_GROUPS:
        score = 0
        for _kw, pat in kws:
            for text, weight in fields:
                if text and pat.search(text):
                    score += weight
        if score > best_score:  # strict: earlier group wins ties
            best, best_score = (disc, cat, sub), score
    if best is None or best_score < 2:
        return "O", "Other", "Unclassified", best_score
    return best[0], best[1], best[2], best_score


def scan_folder(folder_path):
    ext_counts = Counter()
    total_files = 0
    for dirpath, dirnames, filenames in os.walk(folder_path):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules", "__pycache__")]
        for fn in filenames:
            total_files += 1
            ext = os.path.splitext(fn)[1].lower()
            if ext in SCRIPT_EXTS:
                ext_counts[ext] += 1
    return total_files, ext_counts


def main():
    folders = sorted(
        d for d in os.listdir(SKILLS_ROOT)
        if (SKILLS_ROOT / d / "SKILL.md").is_file()
    )
    rows, meta = [], []
    stats = Counter()
    for idx, folder in enumerate(folders, 1):
        path = SKILLS_ROOT / folder / "SKILL.md"
        text = path.read_text(encoding="utf-8", errors="replace")
        fm, body, malformed = parse_frontmatter(text)
        if malformed:
            stats["malformed_frontmatter"] += 1
        if not fm:
            stats["no_frontmatter"] += 1
        fb_name, fb_desc = fallback_name_desc(folder, body)
        name = as_str(fm.get("name")).strip()
        if not name:
            stats["missing_name"] += 1
            name = fb_name
        description = as_str(fm.get("description")).strip()
        if not description:
            stats["missing_description"] += 1
            description = fb_desc
        tags = as_str(fm.get("tags"))
        headings = " ".join(re.findall(r"^#{1,3}\s+(.+)$", body, re.M)[:20])
        body_excerpt = headings + " " + first_paragraph(body)[:800]
        disc, category, subcategory, score = classify(
            folder, name, tags, as_str(fm.get("category")), description, body_excerpt)

        # --- heuristic security flags (patterns only; no execution) ---
        total_files, script_exts = scan_folder(SKILLS_ROOT / folder)
        script_count = sum(script_exts.values())
        flags = []
        if script_count:
            flags.append("scripts:%d(%s)" % (script_count,
                         ",".join(f"{e}:{c}" for e, c in sorted(script_exts.items()))))
            stats["flag_scripts"] += 1
        shell = bool(SHELL_RE.search(text))
        cred = bool(CRED_RE.search(text))
        network = bool(NETWORK_RE.search(text))
        obfusc = bool(OBFUSC_RE.search(text))
        if shell:
            flags.append("shell-patterns"); stats["flag_shell"] += 1
        if cred:
            flags.append("credential-keywords"); stats["flag_credential"] += 1
        if network:
            flags.append("network-patterns"); stats["flag_network"] += 1
        if obfusc:
            flags.append("obfuscation-markers"); stats["flag_obfuscation"] += 1
        if malformed:
            flags.append("malformed-frontmatter")
        if not fm:
            flags.append("no-frontmatter")
        priority = "Review-High" if (obfusc or (cred and network and script_count)) else "Normal"
        if priority == "Review-High":
            stats["priority_review_high"] += 1

        # --- source / license: frontmatter only, never invented ---
        source_repo = as_str(fm.get("source_repo")).strip()
        source = as_str(fm.get("source")).strip()
        github_repo, source_url = "", ""
        if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", source_repo):
            github_repo = source_repo
            source_url = f"https://github.com/{source_repo}"
        elif source.startswith("http"):
            source_url = source
        if github_repo or source_url:
            verification = "Installed-local (frontmatter source, unverified live)"
            stats["with_frontmatter_source"] += 1
        else:
            verification = "Installed-local (source unverified)"
        license_ = as_str(fm.get("license")).strip() or "UNVERIFIED"
        if license_ == "UNVERIFIED":
            stats["license_unverified"] += 1
        deps = as_str(fm.get("requires") or fm.get("dependencies") or fm.get("compatibility"))
        author = as_str(fm.get("author")).strip()
        version = as_str(fm.get("version") or fm.get("metadata_version")).strip()
        extra = []
        if author:
            extra.append(f"author(fm):{truncate(author, 60)}")
        if version:
            extra.append(f"version(fm):{truncate(version, 30)}")
        extra.append(f"files:{total_files}")
        extra.append(f"classifier:{disc}/{score}")
        audit = "; ".join(flags + extra)
        mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc).date().isoformat()

        row = {
            "Skill ID": f"OWN-{idx:05d}",
            "Skill Name": truncate(name, 120),
            "Category": category,
            "Subcategory": subcategory,
            "Description": truncate(description, 300),
            "Original Source URL": source_url,
            "GitHub Repository": github_repo,
            "Installation Command": "",
            "Security Grade": "NOT RATED",
            "Verification Status": verification,
            "License": truncate(license_, 60),
            "Last Updated": mtime,
            "Dependencies": truncate(deps, 200),
            "Compatible Agents": "Muse (others unverified)",
            "Installation Status": "Installed (Muse)",
            "Duplicate Status": "Unique",  # filled below
            "Audit Notes": audit,
            "Local Folder": f"custom-skills/{folder}",
            "Tags": truncate(tags, 200),
            "Priority": priority,
        }
        rows.append(row)
        # duplicate keys from FULL (untruncated) values
        para = norm_text(first_paragraph(body))[:500]
        meta.append({
            "folder": folder, "name": name,
            "name_key": re.sub(r"[^a-z0-9]", "", name.lower()),
            "desc_key": hashlib.sha256(norm_text(description).encode()).hexdigest()
                        if len(norm_text(description)) >= 20 else "",
            "para_key": hashlib.sha256(para.encode()).hexdigest() if len(para) >= 50 else "",
        })

    # --- duplicates ---
    dup_groups = {"Duplicate-name": defaultdict(list),
                  "Duplicate-description": defaultdict(list),
                  "Duplicate-content": defaultdict(list)}
    for key_field, label in [("name_key", "Duplicate-name"),
                             ("desc_key", "Duplicate-description"),
                             ("para_key", "Duplicate-content")]:
        buckets = defaultdict(list)
        for i, m in enumerate(meta):
            if m[key_field]:
                buckets[m[key_field]].append(i)
        for k, idxs in buckets.items():
            if len(idxs) > 1:
                dup_groups[label][k] = idxs
    dup_counts = Counter()
    for label, groups in dup_groups.items():
        members = set()
        for idxs in groups.values():
            members.update(idxs)
        dup_counts[label + "_groups"] = len(groups)
        dup_counts[label + "_rows"] = len(members)
    for i, row in enumerate(rows):
        labels = [label for label, groups in dup_groups.items()
                  if any(i in idxs for idxs in groups.values())]
        # (membership precomputed below for speed on re-runs is unnecessary at this scale)
        row["Duplicate Status"] = "+".join(labels) if labels else "Unique"
    stats["duplicate_rows_any"] = sum(1 for r in rows if r["Duplicate Status"] != "Unique")

    # --- write CSV ---
    csv_path = LIBRARY / "SKILLS-CATALOG.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    # --- counts ---
    per_category = Counter(r["Category"] for r in rows)
    per_subcategory = Counter((r["Category"], r["Subcategory"]) for r in rows)
    flag_counts = {k: stats[k] for k in sorted(stats) if k.startswith("flag_")}

    # --- write XLSX ---
    from openpyxl import Workbook
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    ws = wb.active
    ws.title = "Skills Catalog"
    ws.append(COLUMNS)
    for r in rows:
        ws.append([r[c] for c in COLUMNS])
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{len(rows) + 1}"
    widths = {"Skill ID": 11, "Skill Name": 34, "Category": 18, "Subcategory": 20,
              "Description": 70, "Original Source URL": 36, "GitHub Repository": 30,
              "Installation Command": 22, "Security Grade": 13, "Verification Status": 30,
              "License": 14, "Last Updated": 13, "Dependencies": 26,
              "Compatible Agents": 24, "Installation Status": 20,
              "Duplicate Status": 24, "Audit Notes": 60, "Local Folder": 36,
              "Tags": 34, "Priority": 13}
    for i, c in enumerate(COLUMNS, 1):
        ws.column_dimensions[get_column_letter(i)].width = widths.get(c, 18)
    summ = wb.create_sheet("Summary")
    summ.append(["My-AI-Skills owned catalog summary",
                 datetime.now(timezone.utc).date().isoformat()])
    summ.append(["Total owned skills catalogued", len(rows)])
    summ.append([])
    summ.append(["Category", "Count"])
    for cat in TOP_CATEGORIES:
        summ.append([cat, per_category.get(cat, 0)])
    summ.append([])
    summ.append(["Duplicate type", "Groups", "Rows involved"])
    for label in dup_groups:
        summ.append([label, dup_counts[label + "_groups"], dup_counts[label + "_rows"]])
    summ.append(["Any duplicate flag", "", stats["duplicate_rows_any"]])
    summ.append([])
    summ.append(["Heuristic flag", "Rows"])
    for k, v in flag_counts.items():
        summ.append([k, v])
    summ.append(["Priority Review-High (quarantine candidates)",
                 stats["priority_review_high"]])
    summ.append(["Malformed frontmatter", stats["malformed_frontmatter"]])
    summ.append(["No frontmatter", stats["no_frontmatter"]])
    summ.append(["Missing name (fallback used)", stats["missing_name"]])
    summ.append(["Missing description (fallback used)", stats["missing_description"]])
    summ.append(["License UNVERIFIED", stats["license_unverified"]])
    summ.append(["With frontmatter source", stats["with_frontmatter_source"]])
    summ.column_dimensions["A"].width = 52
    summ.column_dimensions["B"].width = 16
    summ.column_dimensions["C"].width = 16
    xlsx_path = LIBRARY / "SKILLS-CATALOG.xlsx"
    wb.save(xlsx_path)

    # --- stats JSON ---
    def example_groups(label, limit=20):
        groups = sorted(dup_groups[label].values(), key=len, reverse=True)[:limit]
        return [{"size": len(g),
                 "names": sorted({meta[i]["name"] for i in g})[:5],
                 "folders": [meta[i]["folder"] for i in g][:10]} for g in groups]

    state_dir = LIBRARY / ".state"
    state_dir.mkdir(exist_ok=True)
    owned_stats = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "total": len(rows),
        "per_category": {c: per_category.get(c, 0) for c in TOP_CATEGORIES},
        "per_subcategory": {f"{c}/{s}": n for (c, s), n in sorted(per_subcategory.items())},
        "duplicate_counts": dict(dup_counts),
        "duplicate_rows_any": stats["duplicate_rows_any"],
        "duplicate_example_groups": {label: example_groups(label) for label in dup_groups},
        "security_flag_counts": flag_counts,
        "priority_review_high": stats["priority_review_high"],
        "malformed_frontmatter": stats["malformed_frontmatter"],
        "no_frontmatter": stats["no_frontmatter"],
        "missing_name": stats["missing_name"],
        "missing_description": stats["missing_description"],
        "license_unverified": stats["license_unverified"],
        "with_frontmatter_source": stats["with_frontmatter_source"],
    }
    (state_dir / "owned-stats.json").write_text(
        json.dumps(owned_stats, indent=2, ensure_ascii=False), encoding="utf-8")

    write_classifier_md()
    write_category_readmes(rows, per_category, per_subcategory)
    write_special_readmes(rows, stats, dup_counts)
    write_duplicate_report(rows, meta, dup_groups, dup_counts, stats)

    print(json.dumps({"total": len(rows),
                      "per_category": owned_stats["per_category"],
                      "duplicate_counts": dict(dup_counts),
                      "duplicate_rows_any": stats["duplicate_rows_any"],
                      "flags": flag_counts,
                      "review_high": stats["priority_review_high"],
                      "malformed": stats["malformed_frontmatter"],
                      "no_frontmatter": stats["no_frontmatter"],
                      "missing_name": stats["missing_name"],
                      "missing_description": stats["missing_description"],
                      "license_unverified": stats["license_unverified"],
                      "with_source": stats["with_frontmatter_source"]}, indent=2))


def write_classifier_md():
    lines = [
        "# CLASSIFIER — how owned skills were categorised",
        "",
        "Generated by `tools/build_catalog.py` (re-running regenerates this file).",
        "Transparent keyword scoring — no ML model, no external service.",
        "",
        "## Method",
        "",
        "- Disciplines A–O map to category folders: A AI-Agents, B Development,",
        "  C Testing-QA (incl. DevTools), D DevOps, E Databases,",
        "  F Image-Generation, G Video-Generation, H Marketing, I SEO, J UI-UX,",
        "  K Research/Analytics, L Business, M Security,",
        "  N Documentation/Education, O Other (Blockchain-Web3 has its own",
        "  folder; Finance/Ecommerce/etc. are Other subcategories).",
        "- Each (category, subcategory) below has a keyword group. Score per",
        "  keyword, once per field: folder+name ×3, tags/frontmatter-category ×2,",
        "  description + body excerpt (headings + first paragraph) ×1. Highest",
        "  group wins; **ties go to the group listed",
        "  first** (specific disciplines before generic Development).",
        "- Best score < 2 → `Other/Unclassified`.",
        "- Limits: one category per skill; prose mentions count; a skill about",
        "  'database security testing' lands in one place only. The winning",
        "  discipline+score is in each row's Audit Notes (`classifier:X/n`).",
        "",
        "## Field rules",
        "",
        "- `Last Updated` = SKILL.md **file modification date** (not a verified",
        "  upstream release date).",
        "- `Security Grade` = NOT RATED for every owned row (no grade source read).",
        "- `License` / source fields come only from frontmatter; unknown license",
        "  = UNVERIFIED, unknown source = blank. A frontmatter `source_repo` of",
        "  the form `owner/repo` also yields `https://github.com/owner/repo`.",
        "- `Installation Command` is blank: already installed, source unverified.",
        "- Descriptions truncated to ~300 characters; long opaque tokens redacted.",
        "",
        "## Security-flag heuristics (triage only, not a verdict)",
        "",
        "- Script files counted by extension in the folder (filenames only;",
        "  nothing is executed): " + ", ".join(sorted(SCRIPT_EXTS)) + ".",
        "- SKILL.md text patterns: shell commands (bash/curl/wget/powershell/",
        "  rm -rf/sudo/…), credential keywords (api_key/password/token/secret —",
        "  flagged by presence only, values never copied), network patterns",
        "  (http/fetch/requests/urllib/…), obfuscation markers (long base64-like",
        "  blobs, eval/exec, encoded-payload wording).",
        "- Many legitimate skills mention these in prose. Flags mean 'review",
        "  before trusting'; no flags does **not** mean safe.",
        "- Priority = `Review-High` if obfuscation markers, or credential +",
        "  network + ≥1 script file together; otherwise `Normal`.",
        "",
        "## Duplicate rules (nothing deleted)",
        "",
        "- Duplicate-name: same normalized name (lowercase, punctuation removed).",
        "- Duplicate-description: same hash of normalized full description",
        "  (descriptions <20 normalized chars excluded).",
        "- Duplicate-content: same hash of normalized first body paragraph,",
        "  first 500 chars (paragraphs <50 chars excluded, headings skipped).",
        "",
        "## Keyword groups in tie-break order",
        "",
    ]
    for disc, cat, sub, kws in KEYWORD_GROUPS:
        lines.append(f"- **{disc} · {cat} / {sub}**: " + ", ".join(kws))
    lines.append("")
    (LIBRARY / "CLASSIFIER.md").write_text("\n".join(lines), encoding="utf-8")


def entry_lines(entries, limit=25):
    out = []
    for r in entries[:limit]:
        desc = truncate(r["Description"], 110)
        out.append(f"- **{r['Skill Name']}** (`{r['Local Folder']}`) — {desc}")
    return out


def write_category_readmes(rows, per_category, per_subcategory):
    by_cat = defaultdict(list)
    for r in rows:
        by_cat[r["Category"]].append(r)
    for cat in TOP_CATEGORIES:
        entries = sorted(by_cat.get(cat, []), key=lambda r: r["Skill Name"].lower())
        folder = LIBRARY / cat
        folder.mkdir(exist_ok=True)
        subs = sorted([(s, n) for (c, s), n in per_subcategory.items() if c == cat],
                      key=lambda x: -x[1])
        lines = [
            f"# {cat} — owned skills index",
            "",
            f"**{len(entries)}** owned (already-installed) skills classified here.",
            "Bodies stay in `~/workspace/custom-skills/`; this folder is an index only.",
            "Full data: filter `../SKILLS-CATALOG.csv` where Category = "
            f"`{cat}` (method: `../CLASSIFIER.md`). Security Grade is NOT RATED",
            "for all owned rows; check Audit Notes flags before trusting a skill.",
            "",
            "## Subcategories",
            "",
        ]
        lines += [f"- {s}: {n}" for s, n in subs] or ["- (none)"]
        lines += ["", f"## Top {min(25, len(entries))} entries (alphabetical sample)", ""]
        lines += entry_lines(entries) or ["- (none yet)"]
        lines.append("")
        (folder / "README.md").write_text("\n".join(lines), encoding="utf-8")
        # Existing subfolders: index where subcategory maps, else filter note.
        for sub_dir in sorted(p for p in folder.iterdir() if p.is_dir()):
            sub_entries = [r for r in entries if r["Subcategory"] == sub_dir.name]
            sub_entries.sort(key=lambda r: r["Skill Name"].lower())
            slines = [
                f"# {cat} / {sub_dir.name} — owned skills index",
                "",
                f"**{len(sub_entries)}** owned skills classified "
                f"`{cat}/{sub_dir.name}`. Bodies stay in "
                "`~/workspace/custom-skills/`.",
                f"Full list: filter `../../SKILLS-CATALOG.csv` where Category = "
                f"`{cat}` and Subcategory = `{sub_dir.name}`.",
                "",
                f"## Top {min(25, len(sub_entries))} entries (alphabetical sample)",
                "",
            ]
            slines += entry_lines(sub_entries) or [
                "- (none classified here yet — see the catalog filter above)"]
            slines.append("")
            (sub_dir / "README.md").write_text("\n".join(slines), encoding="utf-8")


def write_special_readmes(rows, stats, dup_counts):
    total = len(rows)
    unverified = sum(1 for r in rows if "source unverified" in r["Verification Status"])
    (LIBRARY / "Unverified").mkdir(exist_ok=True)
    (LIBRARY / "Unverified" / "README.md").write_text("\n".join([
        "# Unverified — purpose",
        "",
        "Skills whose original source, license, or security grade has not been",
        "verified. Nothing is moved here; this folder documents the state.",
        "",
        f"- Owned skills catalogued: **{total}** (all Security Grade NOT RATED).",
        f"- Owned rows with no frontmatter source: **{unverified}**",
        "  (Verification Status = `Installed-local (source unverified)`).",
        f"- Owned rows with UNVERIFIED license: **{stats['license_unverified']}**.",
        "",
        "Filter `../SKILLS-CATALOG.csv` on Verification Status / License for",
        "the exact lists. A row leaves 'unverified' only when its source repo",
        "and license are actually checked — never by assumption.",
        "",
    ]), encoding="utf-8")
    (LIBRARY / "Quarantined").mkdir(exist_ok=True)
    (LIBRARY / "Quarantined" / "README.md").write_text("\n".join([
        "# Quarantined — purpose",
        "",
        "Quarantine **candidates** from heuristic flags only. No skill body has",
        "been moved, disabled, or deleted by the catalog build.",
        "",
        f"- Review-High priority rows (candidates): **{stats['priority_review_high']}**",
        "  of " + str(total) + " owned skills.",
        "- Rule: obfuscation markers in SKILL.md, or credential keywords +",
        "  network patterns + at least one script file together",
        "  (see `../CLASSIFIER.md`).",
        "",
        "Filter `../SKILLS-CATALOG.csv` where Priority = `Review-High`.",
        "Flags are triage, not proof of malice — review before any action,",
        "and never execute a flagged skill's scripts to 'test' it.",
        "",
    ]), encoding="utf-8")
    (LIBRARY / "Duplicate-Reports").mkdir(exist_ok=True)
    (LIBRARY / "Duplicate-Reports" / "README.md").write_text("\n".join([
        "# Duplicate-Reports — purpose",
        "",
        "Duplicate analysis for the owned catalog. Nothing is deleted or",
        "merged automatically; see `DUPLICATE-REPORT.md` for method, counts,",
        "and the largest groups. Per-row status is in",
        "`../SKILLS-CATALOG.csv` (Duplicate Status column).",
        "",
        f"- Rows with any duplicate flag: **{stats['duplicate_rows_any']}** of {total}.",
        f"- Duplicate-name: {dup_counts['Duplicate-name_groups']} groups / "
        f"{dup_counts['Duplicate-name_rows']} rows.",
        f"- Duplicate-description: {dup_counts['Duplicate-description_groups']} groups / "
        f"{dup_counts['Duplicate-description_rows']} rows.",
        f"- Duplicate-content: {dup_counts['Duplicate-content_groups']} groups / "
        f"{dup_counts['Duplicate-content_rows']} rows.",
        "",
    ]), encoding="utf-8")


def write_duplicate_report(rows, meta, dup_groups, dup_counts, stats):
    lines = [
        "# DUPLICATE-REPORT — owned skills",
        "",
        f"Generated by `tools/build_catalog.py` over **{len(rows)}** owned skills.",
        "Nothing was deleted or merged. Groups below are candidates for manual",
        "review; same-name skills from different sources can both be legitimate.",
        "",
        "## Method",
        "",
        "- Duplicate-name: same normalized name (lowercase, punctuation removed).",
        "- Duplicate-description: same SHA-256 of normalized full description",
        "  (descriptions <20 normalized chars excluded).",
        "- Duplicate-content: same SHA-256 of normalized first body paragraph,",
        "  first 500 chars (paragraphs <50 chars excluded, headings skipped).",
        "- A row can carry several flags, joined with `+` in the catalog.",
        "",
        "## Counts",
        "",
        f"- Rows with any duplicate flag: **{stats['duplicate_rows_any']}**",
    ]
    for label in dup_groups:
        lines.append(f"- {label}: **{dup_counts[label + '_groups']} groups**, "
                     f"**{dup_counts[label + '_rows']} rows**")
    for label, groups in dup_groups.items():
        lines += ["", f"## Largest {label} groups (top 20)", ""]
        top = sorted(groups.values(), key=len, reverse=True)[:20]
        if not top:
            lines.append("- (none)")
        for g in top:
            names = sorted({meta[i]["name"] for i in g})
            folders = [meta[i]["folder"] for i in g]
            lines.append(f"- **{len(g)}×** {'; '.join(names[:3])} — "
                         + ", ".join(f"`custom-skills/{f}`" for f in folders[:10])
                         + (" …" if len(folders) > 10 else ""))
    lines.append("")
    (LIBRARY / "Duplicate-Reports" / "DUPLICATE-REPORT.md").write_text(
        "\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
