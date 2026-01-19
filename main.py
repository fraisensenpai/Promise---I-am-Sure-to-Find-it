# main.py

import asyncio

from promise.ui import (
    banner,
    choose_mode,
    show_result,
    checking,
    summary
)

from promise.engine import PromiseEngine
from promise.platforms import PLATFORMS


def main():
    banner()

    username = input("Username > ").strip()
    if not username:
        print("Username cannot be empty.")
        return

    # Mode sadece UI için (engine kullanmıyor)
    choose_mode()

    engine = PromiseEngine(username=username)

    found_count = 0
    total_platforms = len(PLATFORMS)

    async def runner():
        nonlocal found_count

        async for result in engine.run():
            checking(result["platform"])
            show_result(result)

            if result["found"]:
                found_count += 1

    asyncio.run(runner())
    summary(found_count, total_platforms)


if __name__ == "__main__":
    main()
