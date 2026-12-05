# Odyssey 1 Ultra by Framera: text to video and image to video

[![Odyssey 1 Ultra by Framera](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/hero.webp)](https://developer.framera.ai)

**Up to 60 seconds of video in a single generation.** Multi-shot sequences with consistent characters, native dialogue, sound effects and music, up to 1080p in six aspect ratios. Highest quality, lowest price.

**[Run it on Replicate](https://replicate.com/framera/text-to-video)** · **[Get an API key](https://developer.framera.ai/console/keys)** · **[API docs](https://developer.framera.ai/docs)**

## Why Odyssey

| | |
|---|---|
| **A full minute, one request** | Up to 60 seconds of multi-shot video from one prompt. No stitching short clips together. |
| **Consistent characters** | The same faces, wardrobe and places from the first shot to the last. |
| **Native audio** | Dialogue with lip sync, sound effects and music, generated with the picture. |
| **Up to 1080p, six formats** | 16:9, 9:16, 1:1, 21:9, 4:3 and 3:4, in 480p, 720p or 1080p. |
| **Text or picture** | Start from a prompt, or give an opening picture and the video starts on it. |
| **Never billed for failures** | A video that fails costs nothing. |
| **Lowest price** | Studio quality at the lowest price per second. |

## Made with Odyssey

### Drama, action and dialogue

| | | |
|:---:|:---:|:---:|
| [![Battle scenes](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/knights.webp)](https://developer.framera.ai) | [![Korean drama](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/kdrama.webp)](https://developer.framera.ai) | [![Boardroom drama](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/boardroom.webp)](https://developer.framera.ai) |
| **Battle scenes** | **Korean drama** | **Boardroom drama** |
| [![Thriller](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/gala.webp)](https://developer.framera.ai) | [![Chase scenes](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/chase.webp)](https://developer.framera.ai) | [![Survival](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/survivor.webp)](https://developer.framera.ai) |
| **Thriller** | **Chase scenes** | **Survival** |
| [![Armies and epics](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/knights-army.webp)](https://developer.framera.ai) | [![Storm and suspense](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/lighthouse.webp)](https://developer.framera.ai) | [![Quiet moments](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/quiet.webp)](https://developer.framera.ai) |
| **Armies and epics** | **Storm and suspense** | **Quiet moments** |

### Every style

| | | |
|:---:|:---:|:---:|
| [![Cinematic](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/forest.webp)](https://developer.framera.ai) | [![Landscapes](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/village.webp)](https://developer.framera.ai) | [![Anime](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/anime-train.webp)](https://developer.framera.ai) |
| **Cinematic** | **Landscapes** | **Anime** |
| [![Music videos](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/stage.webp)](https://developer.framera.ai) | [![Beauty and product ads](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/beauty.webp)](https://developer.framera.ai) | [![Travel](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/desert.webp)](https://developer.framera.ai) |
| **Music videos** | **Beauty and product ads** | **Travel** |
| [![Street scenes](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/street.webp)](https://developer.framera.ai) | [![Animation](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/kittens.webp)](https://developer.framera.ai) | [![Fantasy](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/leaf.webp)](https://developer.framera.ai) |
| **Street scenes** | **Animation** | **Fantasy** |
| [![Aerial and real estate](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/city.webp)](https://developer.framera.ai) | [![Interiors](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/rain-room.webp)](https://developer.framera.ai) | [![Painted styles](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/starry.webp)](https://developer.framera.ai) |
| **Aerial and real estate** | **Interiors** | **Painted styles** |

### Vertical for Reels, Shorts and TikTok

| | | | |
|:---:|:---:|:---:|:---:|
| ![9:16](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/v-horse.webp) | ![9:16](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/v-castle.webp) | ![9:16](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/v-deer.webp) | ![9:16](https://raw.githubusercontent.com/framera-ai/replicate-framera/main/media/v-party.webp) |

## Run it

1. Create a Framera API key at [developer.framera.ai](https://developer.framera.ai/console/keys).
2. Paste the key into **api_key**, write a prompt and press **Run**.
3. The finished MP4 plays right here when it is ready.

Or call it from code:

```python
import replicate

video = replicate.run(
    "framera/text-to-video",
    input={
        "api_key": "fr_live_...",
        "prompt": "A lighthouse keeper climbs the spiral stairs at dusk as a storm rolls in. "
                  "Close-ups of his weathered hands on the rail, waves crashing below, "
                  "the lamp sweeping across the dark sea. He says quietly: 'Not tonight.'",
        "duration_seconds": 30,
        "resolution": "1080p",
        "aspect_ratio": "16:9",
    },
)
print(video)
```

## Inputs

| Input | What it does |
|---|---|
| `prompt` | The scene: who is in it, where it happens, what they say, the mood and the camera. |
| `api_key` | Your Framera API key. Kept secret by Replicate and never stored by this model. |
| `duration_seconds` | 5, 10, 15, 20, 30, 45 or 60 seconds. |
| `resolution` | 480p, 720p or 1080p. |
| `aspect_ratio` | 16:9, 9:16, 1:1, 21:9, 4:3 or 3:4. |
| `sound` | Dialogue, sound effects and music. Turn it off for silent video. |
| `image` | Optional opening picture: the video starts on it (image to video). |

## Prompt ideas

- **Product ad:** *A bottle of amber perfume on wet black stone, slow push-in, droplets catching gold light, a woman's hand lifts it into soft focus. Elegant piano.*
- **Dialogue scene:** *Two old friends meet in a rainy Paris café. She says: "You came back." He smiles: "I never really left." Warm window light, gentle jazz.*
- **Travel:** *Drone shot over Santorini at sunrise, white houses and blue domes, then a couple walking a narrow lane, then the sea at golden hour.*
- **Animation:** *A fluffy orange kitten DJ wears tiny headphones and spins records at a pastel rooftop party, friends dancing, playful music.*

## Pricing

Each video is paid from your Framera balance at the [Framera API price](https://developer.framera.ai/pricing), and a video that fails is never charged. Replicate adds only a small CPU charge while the model waits for the video.

## Prefer to call Framera directly?

- Node: `npm install @framera/sdk`
- Python: `pip install framera`
- [Docs](https://developer.framera.ai/docs), [OpenAPI](https://github.com/framera-ai/framera-openapi) and [Run in Postman](https://www.postman.com/framera-ai-8225569/framera-ai/collection/60662239-1d27c93f-f556-44f2-b090-8126cdaba95e)

## How this model works

It runs on CPU. `predict.py` sends your request with the [Framera Python SDK](https://pypi.org/project/framera/), waits for the video and returns the MP4. Source: [github.com/framera-ai/replicate-framera](https://github.com/framera-ai/replicate-framera). MIT licensed.
