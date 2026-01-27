import base64
import time
import requests
from django.conf import settings
from django.shortcuts import redirect

# -------------------------
# SPOTIFY LOGIN
# -------------------------
def spotify_login(request):
    scopes = "user-read-playback-state user-modify-playback-state user-read-currently-playing playlist-read-private"

    auth_url = (
        "https://accounts.spotify.com/authorize"
        f"?client_id={settings.SPOTIFY_CLIENT_ID}"
        f"&response_type=code"
        f"&redirect_uri={settings.SPOTIFY_REDIRECT_URI}"
        f"&scope={scopes}"
    )
    return redirect(auth_url)


# -------------------------
# SPOTIFY CALLBACK
# -------------------------
def spotify_callback(request):
    code = request.GET.get("code")
    token_url = "https://accounts.spotify.com/api/token"

    encoded = base64.b64encode(
        f"{settings.SPOTIFY_CLIENT_ID}:{settings.SPOTIFY_CLIENT_SECRET}".encode()
    ).decode("utf-8")

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": settings.SPOTIFY_REDIRECT_URI,
    }

    headers = {"Authorization": f"Basic {encoded}"}
    response = requests.post(token_url, data=data, headers=headers).json()

    # Save tokens
    request.session["access_token"] = response["access_token"]
    request.session["refresh_token"] = response.get("refresh_token")
    request.session["token_expires"] = time.time() + response["expires_in"]

    return redirect("/")  # back to homepage


# -------------------------
# REFRESH TOKEN
# -------------------------
def get_valid_token(request):
    access = request.session.get("access_token")
    refresh = request.session.get("refresh_token")
    expires = request.session.get("token_expires", 0)

    if time.time() < expires:
        return access

    # Refresh
    token_url = "https://accounts.spotify.com/api/token"
    encoded = base64.b64encode(
        f"{settings.SPOTIFY_CLIENT_ID}:{settings.SPOTIFY_CLIENT_SECRET}".encode()
    ).decode("utf-8")

    data = {
        "grant_type": "refresh_token",
        "refresh_token": refresh,
    }

    headers = {"Authorization": f"Basic {encoded}"}
    response = requests.post(token_url, data=data, headers=headers).json()

    request.session["access_token"] = response["access_token"]
    request.session["token_expires"] = time.time() + response["expires_in"]

    return response["access_token"]
