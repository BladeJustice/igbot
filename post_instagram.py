from dotenv import load_dotenv
load_dotenv()

import os
import time
import requests

TOKEN = os.environ["IG_ACCESS_TOKEN"]
IG_ID = os.environ["IG_USER_ID"]
BASE = "https://graph.facebook.com/v21.0"

def _check(response):
    """Raise a readable error that includes Instagram's explanation."""
    if not response.ok:
        raise RuntimeError(f"Instagram API error {response.status_code}: {response.text}")
    return response.json()

def post_image(image_url, caption):
    # Step 1: create the media container
    r = requests.post(
        f"{BASE}/{IG_ID}/media",
        data={"image_url": image_url, "caption": caption, "access_token": TOKEN},
        timeout=30,
    )
    creation_id = _check(r)["id"]

    # Step 1.5: wait until Instagram says the container is ready
    for _ in range(10):
        s = requests.get(
            f"{BASE}/{creation_id}",
            params={"fields": "status_code", "access_token": TOKEN},
            timeout=30,
        )
        status = _check(s).get("status_code")
        if status == "FINISHED":
            break
        if status == "ERROR":
            raise RuntimeError("Instagram failed to process the image")
        time.sleep(3)

    # Step 2: publish it
    p = requests.post(
        f"{BASE}/{IG_ID}/media_publish",
        data={"creation_id": creation_id, "access_token": TOKEN},
        timeout=30,
    )
    return _check(p)["id"]   # the new post's ID
