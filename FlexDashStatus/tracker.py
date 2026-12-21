# This python code is intended to run non-stop, or it will break the Status page data

import asyncio
import time
import httpx
import ntplib
import redis 
import json

from pathlib import Path

STATUS_PATH = Path("FlexDashStatus/status.json")
# target name format : Name_Link
to_track = {
    "FlexDash Dev": "http://localhost:3000",
    "FlexDash V0": "http://localhost:60000",  
    "FlexDash V1": "http://localhost:60001",  
    "FlexDash V2": "http://localhost:60002",  
    "FlexDash V3": "http://localhost:60003",  
    "FlexDash V4": "http://localhost:60004",  
    "FlexDash V5": "http://localhost:60005",  
    "FlexDash V6": "http://localhost:60006",  
    "FlexDash V7": "http://localhost:60007",  
    "FlexDash V8": "http://localhost:60008",  
    "Dragonfly DB": "http://localhost:60015",  
    "NTP": "http://localhost:60016",
    "Typesense": "http://localhost:60017/health", 
}

async def check_reachable(client: httpx.AsyncClient, name: str, url: str) -> dict:
    start = time.perf_counter()
    ms = 5000
    up = False
    if name != "NTP": # NTP is a UDP, requires manual handling.
        try:
            response = await client.get(url)
            ms = round((time.perf_counter() - start) * 1000, 2)
            up = response.status_code < 400
        except Exception as e:
            print(e)
    else:
        try:
            ntpClient = ntplib.NTPClient()
            response = ntpClient.request(
                host = 'localhost',
                port = str(url.split(":")[2]),
                version=3
            )
            ms = round((time.perf_counter() - start) * 1000, 2)
            up = True
        except Exception as e:
            print(e)

    return {
        "name" : name,
        "link" : url,
        "up" : up,
        "ms" : ms
    }

async def track_all_links(links: dict[str, str], timeout: float = 5.0) -> list[dict]:
    async with httpx.AsyncClient(timeout=timeout, follow_redirects=True) as client:
        tasks = []
        for Name, Link in links.items():
            task = check_reachable(client, Name, Link)
            tasks.append(task)
        results = await asyncio.gather(*tasks)

    return list(results)


r = redis.Redis(
    host = '127.0.0.1',
    port = 60010,
    decode_responses=True,
    db= 0 
)

p = r.pipeline()

async def mainloop():
    while True:
        try:
            results = await track_all_links(to_track, timeout=5.0)
        
            for result in results:
                if result["up"]:
                    p.rpush(f"{result["name"]}_{result["link"]}", f"{result["ms"]}_UP")
                else:
                    p.rpush(f"{result["name"]}_{result["link"]}", f"{result["ms"]}_DOWN")
                p.ltrim(f"{result["name"]}_{result["link"]}", -100, -1)
            p.execute()
            print(f"{time.ctime()} Status Check: Completed")
        except Exception as e:
            print(f"{time.ctime()} Status Check: Error {e}")

        await asyncio.sleep(10)

r.flushdb()
if __name__ == "__main__":
    asyncio.run(mainloop())