import time
import requests
from django.conf import settings

SPOTIFY_TOKEN_URL = "https://accounts.spotify.com/api/token"


def get_access_token(session):
    """Refresh token if needed"""

    if "access_token" not in session:
        return None

    if time.time() < session["expires_at"]:
        return session["access_token"]

    # Refresh access token
    resp = requests.post(
        SPOTIFY_TOKEN_URL,
        data={
            "grant_type": "refresh_token",
            "refresh_token": session["refresh_token"],
            "client_id": settings.SPOTIFY_CLIENT_ID,
            "client_secret": settings.SPOTIFY_CLIENT_SECRET,
        },
    )

    data = resp.json()
    session["access_token"] = data["access_token"]
    session["expires_at"] = int(time.time()) + data.get("expires_in", 3600)

    return session["access_token"]
