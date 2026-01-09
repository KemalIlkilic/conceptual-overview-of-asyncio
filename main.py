import asyncio
import time


async def wait_n_seconds(n: int):
    print(f"Waiting {n} seconds")
    await asyncio.sleep(n)
    print(f"Waiting {n} seconds finished")


async def main():
    start_time = time.perf_counter()

    print("Hello from i-am-learning-asyncio!")
    tasks = [wait_n_seconds(2),wait_n_seconds(3)]
    await asyncio.gather(*tasks, return_exceptions=True)

    end_time = time.perf_counter()
    elapsed = end_time - start_time

    print(f"Main function took {elapsed:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
    print("SELAM")