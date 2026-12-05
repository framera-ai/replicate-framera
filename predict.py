"""Odyssey 1 Ultra by Framera: text to video and image to video, up to 60 seconds with dialogue, sound and music.

The video is made by the Framera API (https://developer.framera.ai) and billed to the caller's own
Framera balance through their API key. This model runs on CPU: it sends the request, waits and
returns the finished MP4, so Replicate can show it in its player.
"""

import tempfile
import time

import requests
from cog import BasePredictor, Input, Path, Secret
from framera import Framera, FrameraError

LENGTHS = [5, 10, 15, 20, 30, 45, 60]
RATIOS = ["16:9", "9:16", "1:1", "21:9", "4:3", "3:4"]
# Replicate stops a prediction after 30 minutes; a one-minute video finishes well inside that.
WAIT_SECONDS = 28 * 60


class Predictor(BasePredictor):
    def predict(
        self,
        prompt: str = Input(
            description="Describe the video: who is in it, where it happens, what they say, the mood and the camera. "
            "Example: \"A candlelit tea room at sunset, soft piano\"."
        ),
        api_key: Secret = Input(
            description="Your Framera API key (fr_live_...). Create one at https://developer.framera.ai/console/keys. "
            "The video is paid from your Framera balance.",
        ),
        duration_seconds: int = Input(description="Video length in seconds.", default=10, choices=LENGTHS),
        resolution: str = Input(description="Video resolution.", default="720p", choices=["480p", "720p", "1080p"]),
        aspect_ratio: str = Input(description="Frame shape.", default="16:9", choices=RATIOS),
        sound: bool = Input(description="Dialogue, sound and music. Off makes a silent video.", default=True),
        image: Path = Input(description="Optional opening picture: the video starts on it (image to video).", default=None),
    ) -> Path:
        client = Framera(api_key=api_key.get_secret_value())
        try:
            start = client.uploads.upload(str(image))["id"] if image else None
            job = client.videos.create(
                prompt=prompt,
                duration_seconds=duration_seconds,
                resolution=resolution,
                aspect_ratio=aspect_ratio,
                sound=sound,
                image=start,
                metadata={"source": "replicate"},
            )
            print(f"Framera job {job['id']} started ({duration_seconds} s, {resolution}, {aspect_ratio})")
            started = time.monotonic()
            last = {"status": None}

            def report(update):
                if update.get("status") != last["status"]:
                    last["status"] = update.get("status")
                    print(f"{int(time.monotonic() - started)} s: {last['status']}")

            done = client.jobs.wait(job["id"], interval=10, timeout=WAIT_SECONDS, on_update=report)
        except FrameraError as err:
            raise RuntimeError(f"Framera: {err}") from err

        if done.get("status") != "succeeded":
            error = done.get("error") or {}
            raise RuntimeError(f"Framera: the video {done.get('status')}: {error.get('message', 'no details')}")

        url = (done.get("outputs") or [{}])[0].get("url")
        if not url:
            raise RuntimeError("Framera: the video finished without a file")
        price = done.get("price") or {}
        print(f"Finished. Charged to your Framera balance: {price.get('amount')} {price.get('currency', '')}".strip())

        out = Path(tempfile.mkdtemp()) / "framera-video.mp4"
        with requests.get(url, stream=True, timeout=120) as response:
            response.raise_for_status()
            with open(out, "wb") as handle:
                for chunk in response.iter_content(chunk_size=1 << 20):
                    handle.write(chunk)
        return out
