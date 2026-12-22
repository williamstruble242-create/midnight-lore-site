#!/usr/bin/env python3
"""One-time helper: get a YouTube refresh token for the Midnight Lore uploader.

Run on YOUR computer (it opens a browser for Google sign-in):
    pip install google-auth-oauthlib
    python get_youtube_token.py path/to/client_secret.json

Sign in as sillyaiemailaddress@gmail.com and pick the midnightlore13 channel.
If Google says the app isn't verified, click Advanced -> continue (it's your own app).
Then copy the three printed values into GitHub secrets. Don't paste them in chat.
"""
import json
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

if len(sys.argv) != 2:
    sys.exit("usage: python get_youtube_token.py client_secret.json")

flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
info = json.load(open(sys.argv[1]))
client = info.get("installed") or info.get("web")
print("\nAdd these as GitHub secrets (Settings > Secrets and variables > Actions):\n")
print("YT_CLIENT_ID      =", client["client_id"])
print("YT_CLIENT_SECRET  =", client["client_secret"])
print("YT_REFRESH_TOKEN  =", creds.refresh_token)
