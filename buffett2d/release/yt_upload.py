"""Upload the Buffett documentary privately, scheduled to go public at PUBLISH_AT (UTC).

Run on the laptop from D:\\BlenderWorkspace\\09_CACHE\\channel_run with the yt_venv Python:
  python yt_upload.py <video.mp4> <metadata.json>
Uses channel_run/secrets/token.json (refresh token). Prints the video id.
"""
import json, sys
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

video, meta = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
creds = Credentials.from_authorized_user_file('secrets/token.json')
if not creds.valid: creds.refresh(Request())
yt = build('youtube', 'v3', credentials=creds)
body = {'snippet': {'title': meta['title'], 'description': meta['description'], 'tags': meta['tags'], 'categoryId': '27', 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
        'status': {'privacyStatus': 'private', 'publishAt': meta['publish_at'], 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': False, 'embeddable': True}}
req = yt.videos().insert(part='snippet,status', body=body, media_body=MediaFileUpload(video, chunksize=16 * 1024 * 1024, resumable=True))
resp = None
while resp is None:
    st, resp = req.next_chunk()
    if st: print(f'{int(st.progress() * 100)}%', flush=True)
vid = resp['id']; print('uploaded', vid)
if meta.get('thumbnail'):
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(meta['thumbnail'])).execute(); print('thumbnail set')
got = yt.videos().list(part='status', id=vid).execute()['items'][0]['status']
print('status', got.get('privacyStatus'), 'publishAt', got.get('publishAt'))
