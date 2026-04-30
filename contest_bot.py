import asyncio
import logging

from auto_contest import contest_loop

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
log = logging.getLogger("contests")

SESSIONS = [f"session{i}" for i in range(1, 25)]


async def main():
    tasks = []
    for sess in SESSIONS:
        task = asyncio.create_task(contest_loop(f"{sess}.session"))
        tasks.append(task)
        await asyncio.sleep(3)

    log.info(f"All {len(SESSIONS)} workers started")
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
