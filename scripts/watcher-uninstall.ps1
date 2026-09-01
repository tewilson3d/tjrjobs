<#
    watcher-uninstall.ps1

    Removes the JobHunterWatcher scheduled task.

        powershell -ExecutionPolicy Bypass -File scripts\watcher-uninstall.ps1

    To stop the watcher without removing the task, set "watcher: off" in
    Career\Watcher.md instead. That works from your phone and is the usual answer.
#>

param(
    [string]$TaskName = "JobHunterWatcher"
)

$ErrorActionPreference = "Stop"

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Removed scheduled task '$TaskName'." -ForegroundColor Green
} else {
    Write-Host "No scheduled task named '$TaskName' - nothing to remove."
}

$lock = "e:\Apps\job-hunter\scratch\watcher\tick.lock"
if (Test-Path $lock) {
    Remove-Item $lock -Force
    Write-Host "Cleared a stale lock file."
}
