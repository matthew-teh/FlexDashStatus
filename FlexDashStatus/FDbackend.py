# For minimalism, I combined api and state here. 
import reflex as rx
import redis 
from reflex.style import resolved_color_mode
from typing import TypedDict, cast, Literal
from collections import deque

class domainDict(TypedDict):
    domain: str
    data: list[dict[str, str]]

r = redis.Redis(
    host = 'localhost',
    port = 60010,
    decode_responses = True,
    db = 0, 
)

class Status(rx.State):

    style = "grid"
    style_1 = "4"

    status = {
        "status": "YELLOW",
        "light": "#22C55E",
        "desc": "Degraded: FlexDash V1, V5, V6",
        "desc1": "FlexDash V1, V5 and V6 are temporary down. A developer is resolving the problem.",
    }

    status_lights: dict[str, str] = {
        "GREEN_DARK": "#22C55E",
        "YELLOW_DARK": "#FBBF24",
        "RED_DARK": "#EF4444",
        "GREEN_LIGHT": "#16A34A",
        "YELLOW_LIGHT": "#D97706",
        "RED_LIGHT": "#DC2626"
    }

    
    @rx.event
    def set_light(self, args):
        self.status["light"] = self.status_lights.get(f"{self.status["status"].upper()}_{args.upper()}")
    
    @rx.event
    def change_style(self, value):
        self.style = value

    @rx.event
    def change_grids(self, value):
        self.style_1 = value
        
    domain: list[domainDict] = []
    @rx.event
    def read_from_cloud(self):
        self.domain = []
        for key in sorted(r.scan_iter()):
            data = cast(list, r.lrange(key, 0, -1))
            data_processed = []
            for d in data:
                data_processed.append({
                    "ms": d.split("_")[0].replace("ms", ""),
                    "status": d.split("_")[1]
                })

            self.domain.append({
                "domain" : key,
                "data" : data_processed,
            })