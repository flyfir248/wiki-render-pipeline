# Autopilot: the channel on the laptop, with no Claude session

The laptop's version of the GitHub Actions **Daily videos** workflow. Task Scheduler runs `autopilot.ps1` every
30 minutes. Each run uploads what is ready, starts the next build job if the laptop is free and cool enough, and
pops up a Windows notification when something needs you.

## Setup (once)

1. Copy this folder to `D:\BlenderWorkspace\04_PIPELINES\autopilot` (already done on the laptop).
2. Right-click `install.ps1` > **Run with PowerShell**. It reuses the Python and YouTube sign-in the channel
   already has on the laptop, and opens a browser to sign in only if there is none. Then it adds the scheduled
   task and does a dry run.

Settings (paths, heat limit, build hours, uploads per run) are in `autopilot.config.ps1`.

## Using it

| To | Do this |
|---|---|
| Upload a video | Put `2026-12-20.mp4` and `2026-12-20.txt` in `D:\BlenderWorkspace\08_EXPORTS\upload_queue`. The .txt has `Title:`, `Publish:` (UTC, e.g. `2026-12-20T14:00:00Z`), `Description:` and `Tags:` lines. A `2026-12-20.jpg` next to them becomes the thumbnail. |
| Build something | Add a line to `09_CACHE\autopilot\build_list.txt`: `name | folder | command | file that exists when done`. |
| See what it did | `09_CACHE\autopilot\autopilot.log`; problems also go to `ALERTS.txt` there. |
| Pause it | Create an empty file named `STOP` in `09_CACHE\autopilot`. Delete it to resume. |
| Remove it | `install.ps1 -Uninstall` |

## What it guarantees

- **Uploads ahead of time.** Each video goes up as a private video with a publish time, so YouTube publishes it
  on time even if the laptop is off then. Every upload is recorded in `upload_queue\uploaded.tsv`, and a title
  already on the channel is never uploaded again. Nothing goes up if the sign-in is for another channel.
- **One job at a time.** No build starts while Blender or Krita runs, while `09_CACHE\render.lock` exists, or
  while the previous autopilot run is still going.
- **Heat gate.** A build starts only below `$CoolBelowC` (87 C), runs below normal priority, and is followed by a
  2 minute rest. Too hot means it waits for the next run, 30 minutes later.
- **Alerts.** You get a notification when a video missed its publish time, the queue has less than two days
  left, an upload fails, or a build job fails three times.
