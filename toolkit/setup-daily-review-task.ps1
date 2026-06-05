# Setup Windows Task Scheduler for Daily Review Automation
# Run this script once to register the scheduled task

param(
    [string]$Time = "23:00"  # Default to 11 PM
)

$ErrorActionPreference = "Stop"

# Get ehoy root directory
$ehoyRoot = Split-Path -Parent $PSScriptRoot

# Task configuration
$taskName = "Claude Daily Review"
$scriptPath = Join-Path $ehoyRoot "toolkit\claude-scheduled-daily-review.ps1"
$workingDir = $ehoyRoot

Write-Host "=== Setting up Daily Review Task ===" -ForegroundColor Cyan
Write-Host "Task Name: $taskName"
Write-Host "Script: $scriptPath"
Write-Host "Schedule: Daily at $Time"
Write-Host "Working Directory: $workingDir"
Write-Host ""

# Check if task already exists
$existingTask = Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue
if ($existingTask) {
    Write-Host "Task already exists" -ForegroundColor Yellow
    $response = Read-Host "Overwrite? (y/n)"
    if ($response -ne 'y') {
        Write-Host "Cancelled" -ForegroundColor Red
        exit 1
    }
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false
    Write-Host "Removed existing task" -ForegroundColor Green
}

# Create task action
$action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-ExecutionPolicy Bypass -File `"$scriptPath`"" `
    -WorkingDirectory $workingDir

# Create task trigger (daily at specified time)
$trigger = New-ScheduledTaskTrigger -Daily -At $Time

# Task settings
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -RunOnlyIfNetworkAvailable:$false

# Get current user
$principal = New-ScheduledTaskPrincipal `
    -UserId "$env:USERDOMAIN\$env:USERNAME" `
    -LogonType Interactive `
    -RunLevel Highest

# Register the task
Register-ScheduledTask `
    -TaskName $taskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Principal $principal `
    -Description "Automated daily review using Claude Code headless mode. Scans diary, tasks, and generates review summary. Output: ehoy-data/processed/claude/daily-reviews/" | Out-Null

Write-Host ""
Write-Host "Task registered successfully" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Open Task Scheduler (taskschd.msc) to verify"
Write-Host "2. Test run: Right-click task and Run"
Write-Host "3. Check output: .claude\scratchpad\daily-review-YYYY-MM-DD.json"
Write-Host ""
Write-Host "To change schedule time run with -Time parameter"
