import dotenv
import os
import httpx
import base64, json, io
import asyncio

dotenv.load_dotenv()

URL = "https://ai.hackclub.com/proxy/v1/chat/completions"
MODEL = "openai/gpt-5.4-nano"
PROMPT = (
    "Identify the main animal in this photo. Return only JSON: "
    '{"common_name":"","scientific_name":"","family":"","confidence":0.0}. '
    "confidence is 0 to 1. If no animal is visible, use confidence 0."
)


class IdentifyError(Exception):
    pass

async def identify_animal(photo:bytes):
    b64 = base64.b64encode(photo).decode()
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(
                url=URL,
                headers={"Authorization": f"Bearer {os.getenv("HACKCLUB-API")}"},
                json={
                    "model": MODEL,
                    "response_format": {"type": "json_object"},
                    "messages": [{"role": "user",
                        "content": [
                            {"type": "text", "text": PROMPT},
                            {"type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                        ]
                    }]
                }
            )
    except httpx.TimeoutException:
        raise IdentifyError("Request Timeout")
    except httpx.HTTPError as e:
        raise IdentifyError(f"Network error: {e}")

    if r.status_code == 402:
        raise IdentifyError("Daily AI limit reached. try again tomorrow")
    if r.status_code == 429:
        raise IdentifyError("Too many requst. wait a sec")
    if r.status_code >= 400:
        print(r.status_code, r.text)
    r.raise_for_status()

    try:
        sp = json.loads(r.json()["choices"][0]["message"]["content"])
    except (KeyError, json.JSONDecodeError):
        raise IdentifyError("could not fetch ai messages")

    # if sp.get("kingdom") == "none":
        # return None
    sp["accepted"] = float(sp.get("confidence", 0))
    print(sp)


# async def main():
#     with open("./wild_image/650.jpg", "rb") as f:
#         await identify_animal(f.read())

# asyncio.run(main())