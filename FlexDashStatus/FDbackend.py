# For minimalism, I combined api and state here. 
import reflex as rx
import redis, os, json
from reflex.style import resolved_color_mode
from typing import TypedDict, cast, Literal
from collections import deque
from pathlib import Path
from dotenv import load_dotenv

class domainDict(TypedDict):
    domain: str
    data: list[dict[str, str]]

class settingDict(TypedDict):
    type : str
    cards_per_row : str
    data_showing_grid: list[int]
    data_showing_rows: list[int]

r = redis.Redis(
    host = 'localhost',
    port = 60010,
    decode_responses = True,
    db = 0, 
)

def load_json():
    with open("FlexDashStatus/status.json", 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data
    
class Status(rx.State):
    max_data_points = 100
    settings: settingDict = {
        "type" : "grid",
        "cards_per_row": "4",
        "data_showing_grid" : [0, 40],
        "data_showing_rows" : [0, 100],
    }
    status: dict = {}

    status_lights: dict[str, str] = {
        "GREEN_DARK": "#22C55E",
        "YELLOW_DARK": "#FBBF24",
        "RED_DARK": "#EF4444",
        "GREEN_LIGHT": "#16A34A",
        "YELLOW_LIGHT": "#D97706",
        "RED_LIGHT": "#DC2626"
    }

    domain: list[domainDict] = []
    domain1: list[domainDict] = []

    @rx.event
    def load_status(self):
        self.status = load_json()

    @rx.event
    def set_light(self, args):
        self.status["light"] = cast(str, self.status_lights.get(f"{self.status["status"].upper()}_{args.upper()}")) # Fixed pylint error
    
    @rx.event
    def change_type(self, value):
        self.settings["type"] = value

    @rx.event
    def change_grids(self, value):
        self.settings["cards_per_row"] = value

    @rx.event
    def set_dp_grid(self, value: list):
        self.settings["data_showing_grid"] = value

    @rx.event
    def set_dp_rows(self, value: list):
        self.settings["data_showing_rows"] = value

    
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
        d = deque(self.domain)
        d.rotate(-1)
        self.domain: list[domainDict] = list(d) 
        self.domain1 = self.domain[10:]
        self.domain = self.domain[:10]



class Admin(rx.State):
    authenticated = False
    status = load_json()

    pswd = ""
    desc0, desc1 = "", ""

    def pswd_change(self, value):     
        self.pswd = value   

    def pswd_verify(self):
        load_dotenv()

        if self.pswd == os.getenv("PASS"):
            self.authenticated = True
            self.pswd = ""
            yield rx.toast.success("Welcome", position="top-center")
        else:
            yield rx.toast.warning("Wrong password", position="top-center")

    def change_mode(self, value):
        self.status["mode"] = value

    def change_status(self, value):
        self.status["status"] = value

    def save(self):
        with open('FlexDashStatus/status.json', 'w', encoding="utf-8") as f:
            json.dump(self.status, f, indent = 4)
        self.authenticated = False
        self.pswd = ""

    def cdesc0(self, value):
        self.status["desc"] = value

    def cdesc1(self, value):
        self.status["desc1"] = value