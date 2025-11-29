import psutil, asyncio

async def monitor():
    while True:
        cpu = psutil.cpu_percent()
        mem = psutil.virtual_memory().percent
        proc = len(psutil.pids())
        print(f"CPU: {cpu}% | RAM: {mem}% | Procs: {proc}")
        await asyncio.sleep(1)  

asyncio.run(monitor())