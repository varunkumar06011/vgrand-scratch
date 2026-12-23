"""V Grand "Scan - Scratch - Win". The campaign itself is in vgrand_scratch.py.

Environment:
    SECRET_KEY            long random text; signs the phone and staff cookies
    SUPABASE_URL          the Supabase project that has schema.sql run in it
    SUPABASE_SERVICE_KEY  service-role key (server only)
    VG_STAFF_PIN          staff page password, 8+ characters
    VG_CAMPAIGN_DATE      optional, default 2026-12-25 (India time)
"""
import os
from datetime import datetime, timedelta, timezone

from flask import Flask, redirect, request
from supabase import create_client

import vgrand_scratch

IST = timezone(timedelta(hours=5, minutes=30))
DEV = os.environ.get('DEV_MODE') == '1'

app = Flask(__name__, static_folder='public', static_url_path='')
app.secret_key = os.environ.get('SECRET_KEY') or ('dev-only-key' if DEV else None)
if not app.secret_key:
    raise RuntimeError('SECRET_KEY environment variable is not set')
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE='Lax',
                  SESSION_COOKIE_SECURE=not DEV, MAX_CONTENT_LENGTH=16 * 1024)

_url, _key = os.environ.get('SUPABASE_URL'), os.environ.get('SUPABASE_SERVICE_KEY')


def now_ist():
    return datetime.now(IST)


def get_client_ip():
    return request.headers.get('X-Forwarded-For', request.remote_addr or 'unknown').split(',')[0].strip()


core = {'supabase': create_client(_url, _key) if _url and _key else None,
        'now_ist': now_ist, 'get_client_ip': get_client_ip}
vgrand_scratch.register(app, core)


@app.route('/')
def home():
    return redirect('/scratch')


if __name__ == '__main__':
    app.run(port=5000)
