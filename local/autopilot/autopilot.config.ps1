# Settings for autopilot.ps1. Change a value here; the next run (within 30 minutes) uses it.
$Root = "D:\BlenderWorkspace"
$State = "$Root\09_CACHE\autopilot"                    # log, ALERTS.txt, STOP file, lock
$UploadFolder = "$Root\08_EXPORTS\upload_queue"         # drop 2026-12-20.mp4 + 2026-12-20.txt here to have it uploaded
$BuildList = "$Root\09_CACHE\autopilot\build_list.txt" # one build job per line (see build_list.example.txt)

$Python = "$Root\09_CACHE\channel_venv\Scripts\python.exe"
$YouTubeToken = "$Root\09_CACHE\channel_run\secrets\token.json"   # the channel's sign-in, made once by `python -m fyt auth`
$ChannelTitle = "Weird But True"                       # uploads stop if the sign-in is for any other channel
$UploadsPerRun = 3                                     # YouTube allows about 6 uploads a day
$DefaultPublishHourUtc = 14                            # for a .txt without a Publish line

# Heat and one-job-at-a-time
$CoolBelowC = 87          # start a build only below this (this laptop idles around 85 C)
$RestAfterJobS = 120      # cool-down after each build job
$BuildFromHour = 0        # build hours, local time (0 and 24 = any time; 21 and 7 = nights only)
$BuildUntilHour = 24
$MaxTries = 3             # a job that fails this often is skipped and you get an alert
$BusyProcesses = @("blender", "krita")                          # a build never starts while one of these runs
$BusyLockFiles = @("$Root\09_CACHE\render.lock")               # nor while one of these files exists
