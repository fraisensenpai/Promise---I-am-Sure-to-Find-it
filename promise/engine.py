import aiohttp
from promise.fetcher import fetch
from promise.platforms import PLATFORMS


class PromiseEngine:
    def __init__(self, username):
        self.username = username

    async def run(self):
        async with aiohttp.ClientSession() as session:
            for platform in PLATFORMS:
                yield await self._check_platform(session, platform)

    async def _check_platform(self, session, platform):
        url = platform["url"].format(username=self.username)
        data = await fetch(session, url)

        if not data or not data.get("text"):
            return self._result(platform, False, reason="No response")

        html = data["text"].lower()

        # SADECE NEGATIVE SENTENCE KONTROLÜ
        for sentence in platform.get("negative_keywords", []):
            if sentence.lower() in html:
                return self._result(platform, False)

        # NEGATİF YOKSA VAR SAY
        return self._result(platform, True, data.get("final_url"))

    def _result(self, platform, found, url=None, reason=None):
        return {
            "platform": platform["name"],
            "found": found,
            "url": url,
            "reason": reason
        }
