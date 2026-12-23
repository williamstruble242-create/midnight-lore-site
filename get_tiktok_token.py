#!/usr/bin/env python3
"""One-time helper: get a TikTok refresh token for the Midnight Lore poster app.

Run on YOUR computer:
    python get_tiktok_token.py CLIENT_KEY CLIENT_SECRET

1. It prints a link. Open it, log in to TikTok as midn.ightlore13, and approve.
2. TikTok sends you to the Midnight Lore callback page. Copy the WHOLE address
   from the address bar and paste it into this window.
3. Copy the printed values into GitHub secrets. Don't paste them in chat.
"""
import json
import secrets
import sys
import urllib.parse
import urllib.request

REDIRECT = 'https://williamstruble242-create.github.io/midnight-lore-site/callback.html'
SCOPES = 'user.info.basic,video.upload,video.publish'

if len(sys.argv) != 3:
    sys.exit('usage: python get_tiktok_token.py CLIENT_KEY CLIENT_SECRET')
key, secret = sys.argv[1], sys.argv[2]
state = secrets.token_urlsafe(16)
url = 'https://www.tiktok.com/v2/auth/authorize/?' + urllib.parse.urlencode(
    {'client_key': key, 'scope': SCOPES, 'response_type': 'code', 'redirect_uri': REDIRECT, 'state': state})
print('\n1) Open this link and approve as midn.ightlore13:\n\n' + url + '\n')
back = input('2) Paste the full address of the page TikTok sent you to:\n> ').strip()
q = urllib.parse.parse_qs(urllib.parse.urlparse(back).query)
if q.get('state', [''])[0] != state:
    sys.exit('That address does not match this login attempt. Run the script again.')
code = q['code'][0]
data = urllib.parse.urlencode({'client_key': key, 'client_secret': secret, 'code': code,
                               'grant_type': 'authorization_code', 'redirect_uri': REDIRECT}).encode()
req = urllib.request.Request('https://open.tiktokapis.com/v2/oauth/token/', data=data,
                             headers={'Content-Type': 'application/x-www-form-urlencoded'})
resp = json.load(urllib.request.urlopen(req))
if 'refresh_token' not in resp:
    sys.exit('TikTok did not return a token: ' + json.dumps(resp))
print('\nAdd these as GitHub secrets (Settings > Secrets and variables > Actions):\n')
print('TIKTOK_CLIENT_KEY     =', key)
print('TIKTOK_CLIENT_SECRET  =', secret)
print('TIKTOK_REFRESH_TOKEN  =', resp['refresh_token'])
print('\nGranted scopes:', resp.get('scope'))
