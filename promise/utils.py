import aiohttp

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

async def fetch(session, url):
    try:
        async with session.get(
            url,
            headers=HEADERS,
            timeout=aiohttp.ClientTimeout(total=12),
            allow_redirects=True
        ) as response:
            text = await response.text(errors="ignore")
            return {
                "status": response.status,
                "text": text,
                "length": len(text),
                "final_url": str(response.url)
            }
    except Exception:
        return None
