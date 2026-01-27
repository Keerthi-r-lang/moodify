import base64
import io
import time
import requests
from PIL import Image
from transformers import pipeline
from django.shortcuts import render, redirect
from django.conf import settings

# Load model once
emotion_model = pipeline("image-classification", model="trpakov/vit-face-expression")

# Your custom playlists
MOOD_PLAYLISTS = {
    "happy": "2FB07YHZQYIDGww4d3yv1i",
    "sad": "6BeIaEjvEbt9AO7KOV1Mvr",
    "angry": "3JJI5oCuTcjJAU0fEWhkdP",
    "neutral": "04CmNqOKYQSRjgnrzOJkFC",
    "surprised": "1IUFlzska4FgfXtmd7aRsw",
    "disgusted": "6vQbkUBhgLRJ2hgBAlj6dy",
    "fearful": "5PM1GfMKAhYTCCHEPNpkUo",
    "fear": "5PM1GfMKAhYTCCHEPNpkUo",   # fix
}

# =====================================================
#  SPOTIFY AUTH
# =====================================================

def spotify_login(request):
    scopes = (
        "user-read-playback-state "
        "user-modify-playback-state "
        "user-read-currently-playing "
        "playlist-read-private"
    )

    auth_url = (
        "https://accounts.spotify.com/authorize"
        f"?client_id={settings.SPOTIFY_CLIENT_ID}"
        f"&response_type=code"
        f"&redirect_uri={settings.SPOTIFY_REDIRECT_URI}"
        f"&scope={scopes}"
    )

    return redirect(auth_url)


def spotify_callback(request):
    code = request.GET.get("code")

    token_url = "https://accounts.spotify.com/api/token"
    creds = f"{settings.SPOTIFY_CLIENT_ID}:{settings.SPOTIFY_CLIENT_SECRET}"
    encoded = base64.b64encode(creds.encode()).decode()

    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": settings.SPOTIFY_REDIRECT_URI,
    }

    headers = {"Authorization": f"Basic {encoded}"}
    response = requests.post(token_url, data=data, headers=headers).json()

    request.session["access_token"] = response["access_token"]
    request.session["refresh_token"] = response["refresh_token"]
    request.session["token_expires"] = time.time() + response["expires_in"]

    return redirect("detect_mood")


def get_valid_token(request):
    access = request.session.get("access_token")
    refresh = request.session.get("refresh_token")
    expires = request.session.get("token_expires", 0)

    if time.time() < expires:
        return access

    token_url = "https://accounts.spotify.com/api/token"
    creds = f"{settings.SPOTIFY_CLIENT_ID}:{settings.SPOTIFY_CLIENT_SECRET}"
    encoded = base64.b64encode(creds.encode()).decode()

    data = {
        "grant_type": "refresh_token",
        "refresh_token": refresh,
    }

    headers = {"Authorization": f"Basic {encoded}"}
    response = requests.post(token_url, data=data, headers=headers).json()

    request.session["access_token"] = response["access_token"]
    request.session["token_expires"] = time.time() + response["expires_in"]

    return response["access_token"]


# =====================================================
#  PLAYBACK CONTROL
# =====================================================

def start_playback(request, playlist_id):
    token = get_valid_token(request)
    if not token:
        return

    url = "https://api.spotify.com/v1/me/player/play"
    headers = {"Authorization": f"Bearer {token}"}
    body = {"context_uri": f"spotify:playlist:{playlist_id}"}

    requests.put(url, json=body, headers=headers)


# =====================================================
#  MOOD DETECTION
# =====================================================

def detect_mood(request):
    if request.method == "POST":
        try:
            if "access_token" not in request.session:
                return redirect("spotify_login")

            image_data = request.POST.get("image")
            header, encoded = image_data.split(",", 1)
            image_bytes = base64.b64decode(encoded)

            image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            result = emotion_model(image)

            top_emotion = max(result, key=lambda x: x["score"])
            mood = top_emotion["label"].lower()
            confidence = round(top_emotion["score"] * 100, 2)

            playlist_id = MOOD_PLAYLISTS.get(mood, MOOD_PLAYLISTS["neutral"])

            start_playback(request, playlist_id)

            return render(
                request,
                "index.html",
                {
                    "mood": mood,
                    "confidence": confidence,
                    "image_data": encoded,
                    "playlist_id": playlist_id,
                    "playlist_url": f"https://open.spotify.com/playlist/{playlist_id}",
                    "playlist_name": mood.capitalize(),
                },
            )

        except Exception as e:
            return render(request, "index.html", {"error": str(e)})

    return render(request, "index.html")