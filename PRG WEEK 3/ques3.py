import asyncio
from ques1 import print_numbers
from ques2 import print_letters

async def main():
    await asyncio.gather(
        print_numbers(),
        print_letters(),
    )

if __name__ == "__main__":
    asyncio.run(main())
