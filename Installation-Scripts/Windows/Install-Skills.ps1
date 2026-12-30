<#
.SYNOPSIS
    My-AI-Skills installer (Windows 11, PowerShell 5.1+).

.DESCRIPTION
    Menu-driven, confirm-everything installer. It reads SKILLS-CATALOG.csv and
    DISCOVERY-BATCH-1.csv from the library root, lets you search / filter /
    inspect skills, and installs ONE selected skill at a time only after
    showing the exact command and getting your Y/N confirmation.

    Safety rules built in (see INSTALLATION-GUIDE.md):
      * Never installs everything automatically. One skill, one confirmation.
      * Grade F  : refused, always.
      * Grade D  : do-not-install by default; you must type the skill name.
      * Grade C / NOT RATED : extra warning + second confirmation.
      * Commands containing shell chaining characters ( ; & | ` or newlines )
        are NOT run by this script - run those manually after reading them.
      * Downloaded scripts are never executed automatically by this script.
      * Uninstall only removes folders recorded in managed-skills.json, and
        never anything under a "custom-skills" (owned) folder.
      * First-run default = confirm everything. Use -DryRun (or menu option 7,
        or -WhatIf) to preview without changing anything.

    NOTE: Written and statically reviewed on Linux; NOT yet tested on Windows.
    First Windows run: use -DryRun and one Grade A/B skill, then verify.

.PARAMETER Agent
    claude-code | codex | cursor | opencode | openclaw  (default claude-code)
.PARAMETER CatalogPath
    Path to SKILLS-CATALOG.csv (default: <library root>\SKILLS-CATALOG.csv)
.PARAMETER DiscoveryPath
    Path to DISCOVERY-BATCH-1.csv (default: <library root>\DISCOVERY-BATCH-1.csv)
.PARAMETER TargetDir
    Override the agent skills folder. Defaults (user level, see
    AGENT-COMPATIBILITY.md for sources / verification status):
      claude-code : %USERPROFILE%\.claude\skills
      codex       : %USERPROFILE%\.agents\skills
      cursor      : %USERPROFILE%\.cursor\skills
      opencode    : %USERPROFILE%\.config\opencode\skills
      openclaw    : %USERPROFILE%\.openclaw\skills   (UNVERIFIED - see guide)
.PARAMETER LogPath
    Install log CSV (default: install-log.csv next to this script)
.PARAMETER ManifestPath
    Manifest JSON (default: managed-skills.json next to this script)
.PARAMETER DryRun
    Preview only: show what would run, change nothing.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\Install-Skills.ps1 -DryRun
.EXAMPLE
    .\Install-Skills.ps1 -Agent codex
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [ValidateSet('claude-code','codex','cursor','opencode','openclaw')]
    [string]$Agent = 'claude-code',
    [string]$CatalogPath,
    [string]$DiscoveryPath,
    [string]$TargetDir,
    [string]$LogPath,
    [string]$ManifestPath,
    [switch]$DryRun
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# ---------- Paths ----------
$ScriptDir   = Split-Path -Parent $MyInvocation.MyCommand.Path
$LibraryRoot = (Resolve-Path (Join-Path $ScriptDir '..\..')).Path
if (-not $CatalogPath)   { $CatalogPath   = Join-Path $LibraryRoot 'SKILLS-CATALOG.csv' }
if (-not $DiscoveryPath) { $DiscoveryPath = Join-Path $LibraryRoot 'DISCOVERY-BATCH-1.csv' }
if (-not $LogPath)       { $LogPath       = Join-Path $ScriptDir 'install-log.csv' }
if (-not $ManifestPath)  { $ManifestPath  = Join-Path $ScriptDir 'managed-skills.json' }

$DefaultTargets = @{
    'claude-code' = Join-Path $env:USERPROFILE '.claude\skills'
    'codex'       = Join-Path $env:USERPROFILE '.agents\skills'
    'cursor'      = Join-Path $env:USERPROFILE '.cursor\skills'
    'opencode'    = Join-Path $env:USERPROFILE '.config\opencode\skills'
    'openclaw'    = Join-Path $env:USERPROFILE '.openclaw\skills'
}
if (-not $TargetDir) { $TargetDir = $DefaultTargets[$Agent] }

$script:DryRunMode = [bool]$DryRun -or [bool]$WhatIfPreference

# ---------- Helpers ----------
function Get-Field {
    param($Row, [string[]]$Names)
    foreach ($n in $Names) {
        if ($Row.PSObject.Properties.Name -contains $n) {
            $v = $Row.$n
            if ($null -ne $v -and "$v".Trim() -ne '') { return "$v".Trim() }
        }
    }
    return ''
}

function Normalize-Grade {
    param([string]$Grade)
    if (-not $Grade) { return 'NOT RATED' }
    $g = $Grade.Trim().ToUpperInvariant()
    if ($g -in @('A','B','C','D','F')) { return $g }
    if ($g -match '^[A-F][+-]?$') { return $g.Substring(0,1) }
    return 'NOT RATED'
}

function ConvertTo-SafeFolderName {
    param([string]$Name)
    $s = $Name.ToLowerInvariant() -replace '[^a-z0-9\-_]', '-'
    $s = $s -replace '-+', '-'
    return $s.Trim('-')
}

function Read-CatalogFile {
    param([string]$Path, [string]$Label)
    if (-not (Test-Path -LiteralPath $Path)) {
        Write-Warning "$Label not found: $Path  (continuing without it)"
        return @()
    }
    try {
        $rows = @(Import-Csv -LiteralPath $Path -Encoding UTF8)
    } catch {
        Write-Warning "Could not read $Label ($Path): $($_.Exception.Message)"
        return @()
    }
    $out = @()
    foreach ($r in $rows) {
        $name = Get-Field $r @('Name','Skill Name','name','slug','Slug')
        if (-not $name) { continue }
        $out += [pscustomobject]@{
            Id          = Get-Field $r @('Skill ID','SkillID','ID','Id','id','slug','Slug')
            Name        = $name
            Category    = Get-Field $r @('Category','category')
            Grade       = Normalize-Grade (Get-Field $r @('Security Grade','Grade','grade','security_grade'))
            Status      = Get-Field $r @('Installation Status','Status','status')
            Command     = Get-Field $r @('Installation Command','Install Command','command','install_command')
            LocalFolder = Get-Field $r @('Local Folder','LocalFolder','local_folder','Folder')
            Description = Get-Field $r @('Description','description','Summary')
            Source      = $Label
            Raw         = $r
        }
    }
    Write-Host "Loaded $($out.Count) rows from $Label"
    return $out
}

function Get-Manifest {
    if (-not (Test-Path -LiteralPath $ManifestPath)) { return @() }
    try {
        $data = Get-Content -LiteralPath $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($null -eq $data) { return @() }
        return @($data)
    } catch {
        Write-Warning "Manifest unreadable ($ManifestPath): $($_.Exception.Message). Treating as empty; NOT overwriting it automatically."
        return @()
    }
}

function Save-Manifest {
    param([object[]]$Entries)
    if ($script:DryRunMode) { Write-Host '[DryRun] Would update manifest.'; return }
    $json = ConvertTo-Json -InputObject @($Entries) -Depth 5
    Set-Content -LiteralPath $ManifestPath -Value $json -Encoding UTF8
}

function Write-InstallLog {
    param([string]$Action, [string]$Name, [string]$Result, [string]$Command)
    if ($script:DryRunMode) { $Result = "dry-run: $Result" }
    $row = [pscustomobject]@{
        Date    = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
        Action  = $Action
        Skill   = $Name
        Agent   = $Agent
        Target  = $TargetDir
        Result  = $Result
        Command = $Command
    }
    try {
        if (Test-Path -LiteralPath $LogPath) {
            $row | Export-Csv -LiteralPath $LogPath -Append -NoTypeInformation -Encoding UTF8
        } else {
            $row | Export-Csv -LiteralPath $LogPath -NoTypeInformation -Encoding UTF8
        }
    } catch {
        Write-Warning "Could not write install log: $($_.Exception.Message)"
    }
}

function Confirm-YesNo {
    param([string]$Prompt)
    $answer = Read-Host "$Prompt [y/N]"
    return ($answer -match '^(y|yes)$')
}

function Test-CommandSafeToRun {
    param([string]$Command)
    # Refuse shell chaining / substitution: those must be read and run manually.
    if ($Command -match '[;&|`\r\n]') { return $false }
    if ($Command -match '\$\(') { return $false }
    return $true
}

function Invoke-ConfirmedCommand {
    param([string]$Command)
    if (-not (Test-CommandSafeToRun $Command)) {
        Write-Warning 'This command contains shell chaining characters ( ; & | ` or $(...).'
        Write-Warning 'This script will NOT run it. Read it, then run it yourself if you trust it:'
        Write-Host "  $Command"
        return $false
    }
    if ($script:DryRunMode) {
        Write-Host "[DryRun] Would run: $Command"
        return $true
    }
    Write-Host "Running: $Command"
    # The command comes from the catalog and was shown + confirmed above.
    & cmd.exe /c $Command
    if ($LASTEXITCODE -ne 0) {
        Write-Warning "Command exited with code $LASTEXITCODE."
        return $false
    }
    return $true
}

function Show-SkillList {
    param([object[]]$Skills)
    if ($Skills.Count -eq 0) { Write-Host 'No matching skills.'; return }
    $i = 0
    foreach ($s in $Skills) {
        $i++
        Write-Host ("{0,4}. [{1,-9}] {2}  ({3})  status: {4}  source: {5}" -f $i, $s.Grade, $s.Name, $s.Category, $s.Status, $s.Source)
        if ($i -ge 100) { Write-Host '... (showing first 100; refine your search/filter)'; break }
    }
}

function Show-SkillDetails {
    param($Skill)
    Write-Host ''
    Write-Host "Name        : $($Skill.Name)"
    Write-Host "Skill ID    : $($Skill.Id)"
    Write-Host "Category    : $($Skill.Category)"
    Write-Host "Grade       : $($Skill.Grade)"
    Write-Host "Status      : $($Skill.Status)"
    Write-Host "Source file : $($Skill.Source)"
    if ($Skill.Description) { Write-Host "Description : $($Skill.Description)" }
    if ($Skill.LocalFolder) { Write-Host "Local folder: $($Skill.LocalFolder)" }
    if ($Skill.Command)     { Write-Host "Install cmd : $($Skill.Command)" }
    Write-Host "Agent       : $Agent"
    Write-Host "Target dir  : $TargetDir"
    Write-Host ''
}

function Install-Skill {
    param($Skill)
    Show-SkillDetails $Skill

    if ($Skill.Grade -eq 'F') {
        Write-Warning 'Grade F = REJECTED. This script will not install it.'
        Write-InstallLog 'install' $Skill.Name 'refused-grade-F' $Skill.Command
        return
    }

    $manifest = @(Get-Manifest)
    $already = @($manifest | Where-Object { $_.name -eq $Skill.Name -and $_.agent -eq $Agent })
    if ($already.Count -gt 0) {
        Write-Host "Already installed by this script for $Agent (see managed-skills.json). Skipping."
        Write-Host 'Use menu option 6 (Update) to re-run its recorded command.'
        return
    }

    if ($Skill.Grade -eq 'D') {
        Write-Warning 'Grade D = DO NOT INSTALL BY DEFAULT. Read the skill source first.'
        $typed = Read-Host "To override, type the exact skill name ($($Skill.Name)), anything else cancels"
        if ($typed -ne $Skill.Name) { Write-Host 'Cancelled.'; return }
    } elseif ($Skill.Grade -eq 'C' -or $Skill.Grade -eq 'NOT RATED') {
        Write-Warning "Grade $($Skill.Grade): not fully reviewed. Read the SKILL.md and any scripts before trusting it."
        if (-not (Confirm-YesNo 'Continue anyway?')) { Write-Host 'Cancelled.'; return }
    }

    $folderName = ConvertTo-SafeFolderName $Skill.Name
    $skillTarget = Join-Path $TargetDir $folderName
    $commandToRecord = $Skill.Command
    $ok = $false

    if ($Skill.Command) {
        Write-Host 'Exact command that will run:'
        Write-Host "  $($Skill.Command)"
        Write-Host 'Note: an external installer (e.g. npx) decides the final folder;'
        Write-Host "expected location: $skillTarget  (verify after install)"
        if (-not (Confirm-YesNo 'Run this command now?')) { Write-Host 'Cancelled.'; return }
        $ok = Invoke-ConfirmedCommand $Skill.Command
    } elseif ($Skill.LocalFolder) {
        $src = $Skill.LocalFolder
        if (-not [System.IO.Path]::IsPathRooted($src)) { $src = Join-Path $LibraryRoot $src }
        if (-not (Test-Path -LiteralPath $src)) {
            Write-Warning "Local folder not found: $src - nothing to install."
            return
        }
        Write-Host "No install command in catalog. Local copy available:"
        Write-Host "  From: $src"
        Write-Host "  To  : $skillTarget"
        $commandToRecord = "Copy-Item '$src' -> '$skillTarget'"
        if (-not (Confirm-YesNo 'Copy this folder now?')) { Write-Host 'Cancelled.'; return }
        if ($script:DryRunMode) {
            Write-Host '[DryRun] Would copy folder.'
            $ok = $true
        } else {
            if (-not (Test-Path -LiteralPath $TargetDir)) {
                New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
            }
            if (Test-Path -LiteralPath $skillTarget) {
                Write-Warning "Target already exists: $skillTarget - not overwriting. Remove it manually or use Update/Uninstall."
                return
            }
            Copy-Item -LiteralPath $src -Destination $skillTarget -Recurse
            $ok = $true
        }
    } else {
        Write-Warning 'No installation command and no local folder in the catalog for this skill. Nothing to run.'
        Write-Host 'Install it manually from its original repository after reading it, or update the catalog row.'
        return
    }

    if (-not $ok) {
        Write-InstallLog 'install' $Skill.Name 'failed' $commandToRecord
        return
    }

    if (-not $script:DryRunMode) {
        $entry = [pscustomobject]@{
            name      = $Skill.Name
            id        = $Skill.Id
            agent     = $Agent
            targetDir = $skillTarget
            date      = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
            command   = $commandToRecord
            grade     = $Skill.Grade
        }
        Save-Manifest @($manifest + $entry)
        if (Test-Path -LiteralPath $skillTarget) {
            Write-Host "Installed. Folder present: $skillTarget"
        } else {
            Write-Warning "Command finished but expected folder not found: $skillTarget"
            Write-Warning 'The external installer may have used a different location/name. Check its output above; manifest records the expected path.'
        }
    } else {
        Write-Host '[DryRun] Nothing was installed; manifest unchanged.'
    }
    Write-InstallLog 'install' $Skill.Name 'ok' $commandToRecord
}

function Select-AndInstall {
    param([object[]]$Skills)
    Show-SkillList $Skills
    if ($Skills.Count -eq 0) { return }
    $pick = Read-Host 'Enter number to inspect/install (blank = back)'
    if (-not $pick) { return }
    $n = 0
    if (-not [int]::TryParse($pick, [ref]$n) -or $n -lt 1 -or $n -gt [Math]::Min($Skills.Count, 100)) {
        Write-Warning 'Invalid selection.'
        return
    }
    Install-Skill $Skills[$n - 1]
}

function Uninstall-Managed {
    $manifest = @(Get-Manifest)
    if ($manifest.Count -eq 0) { Write-Host 'Manifest is empty: nothing this script installed to uninstall.'; return }
    $i = 0
    foreach ($e in $manifest) {
        $i++
        Write-Host ("{0,4}. {1}  agent: {2}  installed: {3}`n      folder: {4}" -f $i, $e.name, $e.agent, $e.date, $e.targetDir)
    }
    $pick = Read-Host 'Enter number to uninstall (blank = back)'
    if (-not $pick) { return }
    $n = 0
    if (-not [int]::TryParse($pick, [ref]$n) -or $n -lt 1 -or $n -gt $manifest.Count) {
        Write-Warning 'Invalid selection.'; return
    }
    $entry = $manifest[$n - 1]
    $path = "$($entry.targetDir)"

    # Hard safety rails: only manifest entries, never owned custom-skills,
    # never a drive root or a very short path.
    if ($path -match 'custom-skills') {
        Write-Warning 'Refusing: path is inside a custom-skills (owned) folder. This script never deletes those.'
        return
    }
    if ($path.Length -lt 10 -or $path -match '^[A-Za-z]:\\?$') {
        Write-Warning "Refusing: suspicious target path '$path'."
        return
    }
    Write-Host "Will remove folder: $path"
    Write-Host "Skill: $($entry.name) (agent: $($entry.agent))"
    $typed = Read-Host "Type the exact skill name ($($entry.name)) to confirm deletion, anything else cancels"
    if ($typed -ne $entry.name) { Write-Host 'Cancelled.'; return }

    if ($script:DryRunMode) {
        Write-Host '[DryRun] Would delete folder and remove manifest entry.'
    } else {
        if (Test-Path -LiteralPath $path) {
            Remove-Item -LiteralPath $path -Recurse -Force
            Write-Host 'Folder removed.'
        } else {
            Write-Warning 'Folder not found on disk; removing manifest entry only.'
        }
        $remaining = @($manifest | Where-Object { -not ($_.name -eq $entry.name -and $_.agent -eq $entry.agent -and $_.targetDir -eq $entry.targetDir) })
        Save-Manifest $remaining
    }
    Write-InstallLog 'uninstall' $entry.name 'ok' $entry.command
}

function Update-Managed {
    $manifest = @(Get-Manifest)
    if ($manifest.Count -eq 0) { Write-Host 'Manifest is empty: nothing to update.'; return }
    $i = 0
    foreach ($e in $manifest) {
        $i++
        Write-Host ("{0,4}. {1}  agent: {2}  installed: {3}" -f $i, $e.name, $e.agent, $e.date)
    }
    $pick = Read-Host 'Enter number to update (blank = back)'
    if (-not $pick) { return }
    $n = 0
    if (-not [int]::TryParse($pick, [ref]$n) -or $n -lt 1 -or $n -gt $manifest.Count) {
        Write-Warning 'Invalid selection.'; return
    }
    $entry = $manifest[$n - 1]
    if (-not $entry.command -or $entry.command -like 'Copy-Item*') {
        Write-Warning 'This entry was a local copy (or has no recorded command). Update it manually from the catalog.'
        return
    }
    Write-Host 'Recorded command that will re-run:'
    Write-Host "  $($entry.command)"
    if (-not (Confirm-YesNo 'Re-run it now to update?')) { Write-Host 'Cancelled.'; return }
    $ok = Invoke-ConfirmedCommand $entry.command
    if ($ok -and -not $script:DryRunMode) {
        $entry.date = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
        Save-Manifest $manifest
    }
    Write-InstallLog 'update' $entry.name $(if ($ok) { 'ok' } else { 'failed' }) $entry.command
}

# ---------- Load catalog ----------
Write-Host '=== My-AI-Skills installer ==='
Write-Host "Library root : $LibraryRoot"
Write-Host "Agent        : $Agent"
Write-Host "Target dir   : $TargetDir"
Write-Host "DryRun       : $($script:DryRunMode)  (confirm-everything is always on)"
Write-Host ''

$skills = @()
$skills += @(Read-CatalogFile $CatalogPath 'SKILLS-CATALOG.csv')
$skills += @(Read-CatalogFile $DiscoveryPath 'DISCOVERY-BATCH-1.csv')

if ($skills.Count -eq 0) {
    Write-Warning 'No skills loaded. Expected SKILLS-CATALOG.csv and/or DISCOVERY-BATCH-1.csv in the library root:'
    Write-Warning "  $LibraryRoot"
    Write-Warning 'Build/copy the catalog first, or pass -CatalogPath / -DiscoveryPath. Exiting.'
    return
}
Write-Host "Total skills available to browse: $($skills.Count)"
Write-Host ''

# ---------- Menu ----------
while ($true) {
    Write-Host '--- Menu ---'
    Write-Host '1. Search by name'
    Write-Host '2. Filter by category / grade / status'
    Write-Host '3. List all (first 100)'
    Write-Host '4. Show installed (manifest)'
    Write-Host '5. Uninstall (manifest-managed only)'
    Write-Host '6. Update installed (re-run recorded command)'
    Write-Host "7. Toggle DryRun (currently: $($script:DryRunMode))"
    Write-Host '0. Exit'
    $choice = Read-Host 'Choose'

    switch ($choice) {
        '1' {
            $q = Read-Host 'Search text (part of the skill name)'
            if ($q) {
                $found = @($skills | Where-Object { $_.Name -like "*$q*" -or $_.Description -like "*$q*" })
                Select-AndInstall $found
            }
        }
        '2' {
            $cat    = Read-Host 'Category contains (blank = any)'
            $grade  = Read-Host 'Grade A/B/C/D/F or NOT RATED (blank = any)'
            $status = Read-Host 'Status contains (blank = any)'
            $found = $skills
            if ($cat)    { $found = @($found | Where-Object { $_.Category -like "*$cat*" }) }
            if ($grade)  { $found = @($found | Where-Object { $_.Grade -eq (Normalize-Grade $grade) }) }
            if ($status) { $found = @($found | Where-Object { $_.Status -like "*$status*" }) }
            Select-AndInstall @($found)
        }
        '3' { Select-AndInstall $skills }
        '4' {
            $manifest = @(Get-Manifest)
            if ($manifest.Count -eq 0) { Write-Host 'Nothing installed by this script yet.' }
            else { $manifest | Format-Table name, agent, date, targetDir -AutoSize | Out-Host }
        }
        '5' { Uninstall-Managed }
        '6' { Update-Managed }
        '7' {
            $script:DryRunMode = -not $script:DryRunMode
            Write-Host "DryRun is now: $($script:DryRunMode)"
        }
        '0' { Write-Host 'Bye.'; return }
        default { Write-Warning 'Unknown choice.' }
    }
    Write-Host ''
}
