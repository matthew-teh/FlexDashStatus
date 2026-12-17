# This is used to add sampledata.
import redis 
import random 

r = redis.Redis(
    host = '127.0.0.1',
    port = 60010,
    decode_responses=True,
    db = 0
)

r.flushdb()

pipe = r.pipeline()


to_add = [ # Auto add http:// at front.
    "localhost:3000_FlexDash Dev",
    "v0.flexdasboard.xyz_FlexDash V0",
    "v1.flexdasboard.xyz_FlexDash V1",
    "v2.flexdasboard.xyz_FlexDash V2",
    "v3.flexdasboard.xyz_FlexDash V3",
    "v4.flexdasboard.xyz_FlexDash V4",
    "v5.flexdasboard.xyz_FlexDash V5",
    "v6.flexdasboard.xyz_FlexDash V6",
    "v7.flexdasboard.xyz_FlexDash V7",
    "v8.flexdasboard.xyz_FlexDash V8",

]
'''    "localhost:60015_Dragonfly Database",
    "localhost:60016_Network Time Protocol",
    "localhost:60017_Typesense Engine",'''
for item in to_add:
    for i in range(100):
        if random.randint(0, 2) == 0:
            pipe.lpush(item, f"{random.randint(100, 240)}ms_DOWN")
        else:
            pipe.lpush(item, f"{random.randint(100, 240)}ms_UP")

    pipe.ltrim(item, 0, 99) 


pipe.execute()