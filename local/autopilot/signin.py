"""One-time YouTube sign-in for the autopilot: opens the browser, and saves the token for later runs.
usage: python signin.py <client_secret.json> <token.json to write>"""
import sys
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.force-ssl",
    "https://www.googleapis.com/auth/yt-analytics.readonly",
]
creds = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES).run_local_server(port=0, prompt="consent")
open(sys.argv[2], "w").write(creds.to_json())
print("signed in; saved", sys.argv[2])
