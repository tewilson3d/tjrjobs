<#
    watcher-install.ps1

    Registers the JobHunterWatcher scheduled task: runs scripts\watcher-tick.cmd
    every 10 minutes, forever, whether or not Te is logged on.

    Run once, from an ELEVATED PowerShell:
        powershell -ExecutionPolicy Bypass -File scripts\watcher-install.ps1

    The task firing is not the same as the watcher working. The tick script exits
    immediately unless Career\Watcher.md says "watcher: on", so the on/off switch
    stays on Te's phone. Removing the task entirely: watcher-uninstall.ps1
#>

param(
    [int]$IntervalMinutes = 10,
    [string]$TaskName = "JobHunterWatcher",
    [string]$Repo = "e:\Apps\job-hunter"
)

$ErrorActionPreference = "Stop"

$tick = Join-Path $Repo "scripts\watcher-tick.cmd"
if (-not (Test-Path $tick)) {
    throw "Cannot find $tick. Fix -Repo or run this from the right machine."
}

# Fail early and clearly rather than half-registering a task that cannot work.
$isAdmin = ([Security.Principal.WindowsPrincipal] `
    [Security.Principal.WindowsIdentity]::GetCurrent()
).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    throw "Run this from an elevated PowerShell. Registering a task that runs when logged off needs admin."
}

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Write-Host "Task '$TaskName' already exists. Replacing it."
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
}

$action = New-ScheduledTaskAction -Execute $tick -WorkingDirectory $Repo

# Repeat forever: a start trigger plus an indefinite repetition interval.
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) `
    -RepetitionInterval (New-TimeSpan -Minutes $IntervalMinutes)

$settings = New-ScheduledTaskSettingsSet `
    -StartWhenAvailable `
    -DontStopOnIdleEnd `
    -MultipleInstances IgnoreNew `
    -ExecutionTimeLimit (New-TimeSpan -Hours 2)

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType S4U -RunLevel Limited

Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger `
    -Settings $settings -Principal $principal `
    -Description "Job-hunter watcher: polls the Obsidian vault for new material and phone commands. Gated by Career\Watcher.md." | Out-Null

Write-Host ""
Write-Host "Registered '$TaskName', every $IntervalMinutes minutes." -ForegroundColor Green
Write-Host ""
Write-Host "  Switch it on:   set 'watcher: on'  in Career\Watcher.md (works from your phone)"
Write-Host "  Check it:       schtasks /query /tn $TaskName"
Write-Host "  Run one now:    schtasks /run /tn $TaskName"
Write-Host "  Watch the log:  Get-Content '$Repo\scratch\watcher\watcher.log' -Wait -Tail 20"
Write-Host "  Remove it:      scripts\watcher-uninstall.ps1"
Write-Host ""
