import os
import asyncio
from dotenv import load_dotenv
from groq import AsyncGroq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL")

if not API_KEY or not MODEL:
    raise RuntimeError("Missing Groq configuration")

client = AsyncGroq(
    api_key=API_KEY,
    timeout=30.0
)

async def get_response(prompt : str) -> str:

    response = await client.chat.completions.create(
        model = MODEL,
        messages=[
            {
                "role" : "system",
                "content" : "You are StreamAI, a helpful AI assistant."
            },
            {
                "role" : "user",
                "content" : prompt
            }
        ],
        temperature = 0.65,
        max_completion_tokens = 512
    )

    return response.choices[0].message.content or ""

async def stream_response(prompt : str):

    response = await client.chat.completions.create(
        model = MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are StreamAI, a helpful AI assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.65,
        max_completion_tokens=512,
        stream=True
    )

    async for chunk in response:
        if not chunk.choices:
            continue

        content = chunk.choices[0].delta.content

        if content:
            yield content

async def main():

    async for chunk in stream_response(
        "Explain machine learning in two sentences."
    ):
        print(chunk, end="", flush=True)

    print()


if __name__ == "__main__":
    asyncio.run(main())