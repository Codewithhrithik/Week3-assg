import asyncio

async def print_letters():
    for code_point in range(ord('A'), ord('E') + 1):
        print(chr(code_point))
        await asyncio.sleep(1.5)

if __name__ == "__main__":
    asyncio.run(print_letters())
