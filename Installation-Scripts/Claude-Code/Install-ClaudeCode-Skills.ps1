<#
.SYNOPSIS
    Claude-Code wrapper: runs the main My-AI-Skills installer with -Agent claude-code.
    Confirm-everything safety rules of the main installer apply unchanged.
    NOT yet tested on Windows - first run with -DryRun.
.EXAMPLE
    .\Install-ClaudeCode-Skills.ps1 -DryRun
#>
[CmdletBinding()]
param(
    [string]$CatalogPath,
    [string]$DiscoveryPath,
    [string]$TargetDir,
    [switch]$DryRun
)
$main = Join-Path $PSScriptRoot '..\Windows\Install-Skills.ps1'
if (-not (Test-Path -LiteralPath $main)) {
    Write-Error "Main installer not found: $main"
    return
}
$params = @{ Agent = 'claude-code' }
if ($CatalogPath)   { $params['CatalogPath'] = $CatalogPath }
if ($DiscoveryPath) { $params['DiscoveryPath'] = $DiscoveryPath }
if ($TargetDir)     { $params['TargetDir'] = $TargetDir }
if ($DryRun)        { $params['DryRun'] = $true }
& $main @params
