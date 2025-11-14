import asyncio
import time

from ques1 import print_numbers
from ques2 import print_letters


async def main():
    start = time.perf_counter()
    await asyncio.gather(
        print_numbers(),
        print_letters(),
    )
    total = time.perf_counter() - start
    print(f"Total time: {total:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
