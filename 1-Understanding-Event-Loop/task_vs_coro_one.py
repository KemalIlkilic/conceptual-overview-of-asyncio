import asyncio

async def coro_fn_a():
    print("I am coro_a(). Hi!")
    await asyncio.sleep(1)

async def coro_fn_b():
    print("I am coro_b(). I sure hope no one hogs the event loop...")
    await asyncio.sleep(1)

# önce task_b oluşturuldu, sonrasında task_a oluşturuldu await devreye girdiğinde kontrol event loop'a geçti.
# event loop baktı ilk olarak task_b oluşturulmuş. İlk onu çalıştırdı
# Task objesi ile kontrol event loop'ta sağlam ellerde.
async def main():
    task_b = asyncio.create_task(coro_fn_b())
    num_repeats = 5
    for _ in range(num_repeats):
        task_a = asyncio.create_task(coro_fn_a())
        await task_a
        
    await task_b

asyncio.run(main())



