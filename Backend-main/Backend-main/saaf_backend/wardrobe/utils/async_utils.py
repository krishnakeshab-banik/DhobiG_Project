import asyncio
from concurrent.futures import ThreadPoolExecutor

executor = ThreadPoolExecutor(max_workers=10)

def run_parallel(tasks):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    async def run():
        futures = [
            loop.run_in_executor(executor, task[0], *task[1])
            for task in tasks
        ]
        return await asyncio.gather(*futures)

    return loop.run_until_complete(run())