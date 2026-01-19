# promise/fetcher.py

import aiohttp
import asyncio

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": (
        "text/html,application/xhtml+xml,"
        "application/xml;q=0.9,image/webp,*/*;q=0.8"
    ),
    "Connection": "close",
}

TIMEOUT = aiohttp.ClientTimeout(total=10)


async def fetch(session, url):
    try:
        async with session.get(
            url,
            headers=HEADERS,
            timeout=TIMEOUT,
            allow_redirects=True
        ) as response:
            text = await response.text(errors="ignore")

            return {
                "status": response.status,
                "text": text,
                "final_url": str(response.url),
                "length": len(text),
                "headers": dict(response.headers)
            }

    except asyncio.TimeoutError:
        return None

    except aiohttp.ClientError:
        return None
