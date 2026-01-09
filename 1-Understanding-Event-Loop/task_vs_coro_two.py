import asyncio
"""
Unlike tasks, await-ing a coroutine does not cede control to the event loop! Wrapping a coroutine in a task first, then await-ing that would cede control. The behavior of await coroutine is effectively the same as invoking a regular, synchronous Python function. Consider this program:

The first statement in the coroutine main() creates task_b and schedules it for execution via the event loop (i.e. adds it to the queue of jobs). Then, coro_a is repeatedly created then awaited. Control never cedes to the event loop which is why we see the output of all five coro_a invocations before task_b's output:
"""
async def coro_fn_a():
    print("I am coro_a(). Hi!")
    await asyncio.sleep(1) # Bunu print'ten önceye koyup davranış farkına bakabilirsin.

async def coro_fn_b():
    print("I am coro_b(). I sure hope no one hogs the event loop...")
    await asyncio.sleep(1)

# önce task_b oluşturuldu, Event loop biliyor
# Sonra coro_a await edildiği için kontrol event loop'a geçemedi. coro_a içerisinde await yoksa direkt bam güm çalıştırır. 
# coro_a içerisinde await keyword olsaydı kontrol yine event loop'a geçebilirdi ama olmadığı için çalıştırdı.
async def main():
    task_b = asyncio.create_task(coro_fn_b()) # task_b kuyruğa eklendi.
    num_repeats = 5
    for _ in range(num_repeats):
        coro_a = coro_fn_a() # Bu sadece bir obje, Event Loop'un haberi yok.
        await coro_a # (Task'a sarılmamış ham coroutine), fonksiyonu hemen o satırda çalıştırmaya ("drive" etmeye) başlar.
        
    await task_b

asyncio.run(main())



