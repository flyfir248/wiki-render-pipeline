# Weird But True autopilot: the laptop's own version of the GitHub Actions "Daily videos" workflow.
# Windows Task Scheduler starts it every 30 minutes (install.ps1 sets that up). No Claude session is needed.
#
# Each run:
#   1. Uploads finished videos from the upload folder as scheduled YouTube videos (upload_queue.py). Light: only
#      network, so it runs even while a render is going.
#   2. Builds: starts the next unfinished line of the build list, but only when nothing else is rendering
#      (one job at a time) and the laptop is below the heat limit. Every build command should be resumable
#      (skip what is already made), so a heat stop, a sleep or a reboot only costs the step in progress.
#   3. Alerts you with a Windows notification and a line in ALERTS.txt when something needs you.
#
# To pause everything: create a file named STOP in the autopilot folder (09_CACHE\autopilot). Delete it to resume.
param([switch]$Check)   # -Check: say what would happen, change nothing
$ErrorActionPreference = "Continue"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
. "$here\autopilot.config.ps1"

New-Item -ItemType Directory -Force $State, $UploadFolder | Out-Null
$log = Join-Path $State "autopilot.log"
$env:TEMP = $State; $env:TMP = $State; $env:PYTHONUTF8 = "1"
function Log($m) { $l = "$(Get-Date -Format s) $m"; Write-Host $l; if (-not $Check) { Add-Content $log $l -Encoding utf8 } }

function Alert($m) {
    Log "ALERT: $m"
    if ($Check) { return }
    Add-Content (Join-Path $State "ALERTS.txt") "$(Get-Date -Format s) $m" -Encoding utf8
    try {
        Add-Type -AssemblyName System.Windows.Forms
        $n = New-Object System.Windows.Forms.NotifyIcon
        $n.Icon = [System.Drawing.SystemIcons]::Warning; $n.Visible = $true
        $n.ShowBalloonTip(15000, "Weird But True autopilot", $m, "Warning")
        Start-Sleep 16; $n.Dispose()
    } catch {}
}

if (Test-Path (Join-Path $State "STOP")) { Log "STOP file present: doing nothing"; exit 0 }

# ---- one autopilot at a time ----
$lock = Join-Path $State "autopilot.lock"
if (Test-Path $lock) {
    $old = (Get-Content $lock -Raw).Trim()
    if ($old -and (Get-Process -Id $old -ErrorAction SilentlyContinue)) { exit 0 }   # still running
}
if (-not $Check) { Set-Content $lock $PID }

try {
    # ---- 1. uploads ----
    if (-not (Test-Path $Python)) {
        Alert "Python not found at $Python. Run install.ps1 again."
    } elseif (-not (Test-Path $YouTubeToken)) {
        Alert "No YouTube sign-in at $YouTubeToken. Run install.ps1 again."
    } else {
        $pyArgs = @("-I", "$here\upload_queue.py", "--folder", $UploadFolder, "--token", $YouTubeToken,
                  "--channel", $ChannelTitle, "--max", "$UploadsPerRun", "--hour", "$DefaultPublishHourUtc")
        if ($Check) { $pyArgs += "--dry-run" }
        $out = & $Python @pyArgs 2>&1 | ForEach-Object { "$_" }
        $code = $LASTEXITCODE
        $out | ForEach-Object { Log "upload: $_" }
        if ($code -ne 0) {
            # once a day is enough for the same warning
            $stamp = Join-Path $State "last_upload_alert.txt"
            $msg = ($out | Where-Object { $_ -match "dry|passed|failed|not '|needs" } | Select-Object -First 2) -join " "
            if (-not $msg) { $msg = "the upload step needs a look (see autopilot.log)" }
            if (-not (Test-Path $stamp) -or (Get-Item $stamp).LastWriteTime -lt (Get-Date).AddHours(-20)) {
                if (-not $Check) { Set-Content $stamp (Get-Date -Format s) }
                Alert "Uploads: $msg"
            }
        }
    }

    # ---- 2. build ----
    $h = (Get-Date).Hour
    $inWindow = if ($BuildFromHour -le $BuildUntilHour) { $h -ge $BuildFromHour -and $h -lt $BuildUntilHour } else { $h -ge $BuildFromHour -or $h -lt $BuildUntilHour }
    if (-not $inWindow) { Log "build: outside the build hours (${BuildFromHour}:00-${BuildUntilHour}:00)"; exit 0 }

    $busy = Get-Process -Name $BusyProcesses -ErrorAction SilentlyContinue
    if ($busy) { Log "build: $($busy[0].ProcessName) is already running, so this run starts nothing (one job at a time)"; exit 0 }
    foreach ($f in $BusyLockFiles) { if (Test-Path $f) { Log "build: $f is held, waiting"; exit 0 } }

    if (-not (Test-Path $BuildList)) { Log "build: no build list at $BuildList"; exit 0 }
    $next = $null
    foreach ($line in Get-Content $BuildList) {
        $line = $line.Trim()
        if (-not $line -or $line.StartsWith("#")) { continue }
        $p = $line.Split("|") | ForEach-Object { $_.Trim() }
        if ($p.Count -lt 4) { Log "build: skipped a line that isn't name | folder | command | finished file: $line"; continue }
        if (Test-Path $p[3]) { continue }
        $fails = Join-Path $State ("fails_" + ($p[0] -replace '[^\w-]', '_') + ".txt")
        if ((Test-Path $fails) -and ([int](Get-Content $fails -Raw) -ge $MaxTries)) { continue }
        $next = $p; break
    }
    if (-not $next) { Log "build: nothing left to build"; exit 0 }
    $name, $dir, $cmd, $doneFile = $next

    $t = $null
    try { $t = ((Get-Counter '\Thermal Zone Information(*)\Temperature' -ErrorAction Stop).CounterSamples | ForEach-Object { $_.CookedValue - 273.15 } | Measure-Object -Maximum).Maximum } catch {}
    if ($t -and $t -ge $CoolBelowC) { Log ("build: {0:N0} C, over the {1} C start limit; {2} waits for a cooler run" -f $t, $CoolBelowC, $name); exit 0 }

    if ($Check) { Log "build: would start $name in $dir : $cmd"; exit 0 }
    Log ("build: starting $name at {0}" -f $(if ($t) { "{0:N0} C" -f $t } else { "unknown temperature" }))
    $started = Get-Date
    $jobLog = Join-Path $State ("build_" + ($name -replace '[^\w-]', '_') + ".log")
    $proc = Start-Process -FilePath "cmd.exe" -ArgumentList "/c $cmd >> `"$jobLog`" 2>&1" -WorkingDirectory $dir -WindowStyle Hidden -PassThru
    try { $proc.PriorityClass = "BelowNormal" } catch {}
    $proc.WaitForExit()
    $mins = [int]((Get-Date) - $started).TotalMinutes
    if (Test-Path $doneFile) {
        Log "build: $name finished after $mins min"
        Remove-Item (Join-Path $State ("fails_" + ($name -replace '[^\w-]', '_') + ".txt")) -ErrorAction SilentlyContinue
    } else {
        $fails = Join-Path $State ("fails_" + ($name -replace '[^\w-]', '_') + ".txt")
        $n = 1 + $(if (Test-Path $fails) { [int](Get-Content $fails -Raw) } else { 0 })
        Set-Content $fails $n
        Log "build: $name stopped after $mins min (exit $($proc.ExitCode)) without $doneFile; try $n of $MaxTries"
        if ($n -ge $MaxTries) { Alert "$name failed $MaxTries times and is skipped now. Its log: $jobLog" }
    }
    Start-Sleep -Seconds $RestAfterJobS   # cool-down before the next run may start another job
} finally {
    if (-not $Check) { Remove-Item $lock -ErrorAction SilentlyContinue }
}
