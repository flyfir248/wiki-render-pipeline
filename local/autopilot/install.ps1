# One-time setup of the Weird But True autopilot on this laptop. Right-click > Run with PowerShell
# (or: powershell -ExecutionPolicy Bypass -File install.ps1). Safe to run again: it only adds what is missing.
#   1. Python with the YouTube libraries   2. the channel's YouTube sign-in (browser, only if there is none yet)
#   3. the folders   4. a Task Scheduler task that runs autopilot.ps1 every 30 minutes   5. a dry run
# Remove it again with: install.ps1 -Uninstall
param([switch]$Uninstall)
$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
. "$here\autopilot.config.ps1"
$taskName = "WeirdButTrue Autopilot"

if ($Uninstall) {
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "Removed the scheduled task. Your videos, logs and sign-in are untouched."
    exit 0
}

Write-Host "1/5 Python"
if (-not (Test-Path $Python)) {
    $sys = Get-Command py, python -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $sys) { throw "Install Python 3.11 from python.org first (tick 'Add to PATH'), then run this again." }
    & $sys.Source -m venv (Split-Path (Split-Path $Python))
}
$ErrorActionPreference = "Continue"
& $Python -c "import googleapiclient, google_auth_oauthlib" *> $null
if ($LASTEXITCODE -ne 0) { & $Python -m pip install --quiet google-api-python-client google-auth-oauthlib google-auth-httplib2 }

Write-Host "2/5 YouTube sign-in"
if (-not (Test-Path $YouTubeToken)) {
    $secret = @("$Root\token\client_secret.json", (Join-Path (Split-Path $YouTubeToken) "client_secret.json")) | Where-Object { Test-Path $_ } | Select-Object -First 1
    if (-not $secret) { throw "No client_secret.json found (looked in $Root\token). See 'Uploading to YouTube' in the README." }
    New-Item -ItemType Directory -Force (Split-Path $YouTubeToken) | Out-Null
    Write-Host "   A browser opens: sign in with the channel's Google account ($ChannelTitle)."
    & $Python -I "$here\signin.py" $secret $YouTubeToken
} else { Write-Host "   already signed in" }

Write-Host "3/5 Folders"
New-Item -ItemType Directory -Force $State, $UploadFolder | Out-Null
if (-not (Test-Path $BuildList)) { Copy-Item "$here\build_list.example.txt" $BuildList }
Write-Host "   upload folder: $UploadFolder"
Write-Host "   build list:    $BuildList"

Write-Host "4/5 Task Scheduler (every 30 minutes, while you are signed in to Windows)"
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$here\autopilot.ps1`""
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes 30)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 12) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Description "Uploads queued Weird But True videos and builds the next job, one at a time, under the heat limit." -Force | Out-Null

Write-Host "5/5 Dry run (changes nothing)"
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$here\autopilot.ps1" -Check
Write-Host ""
Write-Host "Done. The autopilot runs every 30 minutes. Log: $State\autopilot.log   Pause: create a file named STOP in $State"
