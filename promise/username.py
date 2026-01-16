import asyncio
import aiohttp
from .platforms import PLATFORMS
from .utils import fetch

SEM = asyncio.Semaphore(10)  # rate-limit koruması

async def check_platform(session, platform, username):
    async with SEM:
        url = platform["url"].format(username=username)
        response = await fetch(session, url)

        if response is None:
            return platform["name"], False, url

        print(
            f"[DEBUG] {platform['name']} | "
            f"{response['status']} | "
            f"{response['length']} | "
            f"{response['final_url']}"
        )

        # 1. Error keyword varsa → YOK
        for keyword in platform["error_keywords"]:
            if keyword.lower() in response["text"].lower():
                return platform["name"], False, response["final_url"]

        # 2. URL kullanıcıyı içeriyorsa → VAR
        if username.lower() in response["final_url"].lower():
            return platform["name"], True, response["final_url"]

        # 3. 403 ama URL doğruysa → VAR
        if response["status"] == 403 and username.lower() in response["final_url"].lower():
            return platform["name"], True, response["final_url"]

        # 4. Sayfa çok küçükse → YOK
        if response["length"] < 500:
            return platform["name"], False, response["final_url"]

        # 5. Fallback → VAR
        return platform["name"], True, response["final_url"]


async def search_username(username):
    connector = aiohttp.TCPConnector(limit=20, ssl=False)
    async with aiohttp.ClientSession(connector=connector) as session:
        tasks = [
            check_platform(session, platform, username)
            for platform in PLATFORMS
        ]
        return await asyncio.gather(*tasks)
