<#
.SYNOPSIS
    EXAMPLE: register a weekly Windows Scheduled Task that runs the
    report-only update checker (tools\update_check.py).

.DESCRIPTION
    This only writes UPDATE-REPORT-<date>.md. It never installs anything.
    Nothing is registered until you confirm with Y at the prompt.
    NOT yet tested on Windows.

    Manual equivalent (Task Scheduler GUI):
      Create Basic Task -> Weekly -> Start a program:
        Program:   python.exe
        Arguments: "<library>\tools\update_check.py" --limit 100
        Start in:  <library>

    Remove later:
      Unregister-ScheduledTask -TaskName 'My-AI-Skills Update Check' -Confirm:$false

.PARAMETER PythonPath
    Path to python.exe (default: python.exe from PATH)
.PARAMETER LibraryRoot
    Library folder (default: two levels above this script)
.PARAMETER DayOfWeek
    Weekly day (default Monday)
.PARAMETER At
    Time of day, HH:mm (default 09:00)
#>
[CmdletBinding()]
param(
    [string]$PythonPath = 'python.exe',
    [string]$LibraryRoot,
    [ValidateSet('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')]
    [string]$DayOfWeek = 'Monday',
    [string]$At = '09:00'
)

$ErrorActionPreference = 'Stop'
if (-not $LibraryRoot) {
    $LibraryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
}
$scriptPath = Join-Path $LibraryRoot 'tools\update_check.py'
if (-not (Test-Path -LiteralPath $scriptPath)) {
    Write-Error "update_check.py not found: $scriptPath"
    return
}

$taskName = 'My-AI-Skills Update Check'
Write-Host "Task name : $taskName"
Write-Host "Schedule  : weekly, $DayOfWeek at $At"
Write-Host "Program   : $PythonPath"
Write-Host "Arguments : `"$scriptPath`" --limit 100"
Write-Host "Start in  : $LibraryRoot"
Write-Host 'This writes a report only. It never installs or changes skills.'
$answer = Read-Host 'Register this scheduled task now? [y/N]'
if ($answer -notmatch '^(y|yes)$') {
    Write-Host 'Cancelled. Nothing registered.'
    return
}

$action  = New-ScheduledTaskAction -Execute $PythonPath `
    -Argument "`"$scriptPath`" --limit 100" -WorkingDirectory $LibraryRoot
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek $DayOfWeek -At $At
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger `
    -Description 'My-AI-Skills: weekly report-only registry update check (never installs).' `
    -Force | Out-Null
Write-Host "Registered '$taskName'. Review UPDATE-REPORT-*.md in $LibraryRoot after it runs."
