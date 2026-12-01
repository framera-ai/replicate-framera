# Framera AI: text to video and image to video on Replicate

**[Run it on Replicate: framera/text-to-video](https://replicate.com/framera/text-to-video)**

**Finished AI films from one prompt.** This model makes a complete film with the [Framera AI](https://developer.framera.ai) API: it writes the scenes, keeps the characters consistent, adds dialogue, sound and music, and cuts it together, up to a minute long in 480p, 720p or 1080p.

Highest quality, lowest price.

## Use it

1. Create a Framera API key at [developer.framera.ai](https://developer.framera.ai/console/keys) and add credits to your balance.
2. Open [framera/text-to-video](https://replicate.com/framera/text-to-video), paste your key into **api_key**, write a prompt and press **Run**.
3. The finished MP4 appears in the player when the film is done.

Inputs:

- **prompt**: the story, the people, the place and the mood
- **duration_seconds**: 5 to 60 seconds
- **resolution**: 480p, 720p or 1080p
- **aspect_ratio**: 16:9, 9:16, 1:1, 21:9, 4:3 or 3:4
- **sound**: dialogue, sound and music, or a silent film
- **image**: an optional opening picture (the film starts on it)

The film is paid from your Framera balance at the normal [Framera API price](https://developer.framera.ai/pricing), and a film that fails is never charged. Replicate adds only a small CPU time charge while the model waits for the film.

## Prefer to call Framera directly?

- Node: `npm install @framera/sdk`
- Python: `pip install framera`
- [Docs](https://developer.framera.ai/docs), [OpenAPI](https://github.com/framera-ai/framera-openapi) and [Run in Postman](https://www.postman.com/framera-ai-8225569/framera-ai/collection/60662239-1d27c93f-f556-44f2-b090-8126cdaba95e)

## How this model works

It runs on CPU. `predict.py` sends your request with the [Framera Python SDK](https://pypi.org/project/framera/), waits for the film, and returns the MP4. Your key is a Replicate secret input: it is redacted after use and never stored by this model.

MIT licensed.
