# For minimalism, I combined api and state here. 
import reflex as rx
import redis 
from reflex.style import resolved_color_mode

class Status(rx.State):
    style = "grid"
    status = {
        "status": "RED",
        "light": "#22C55E",
        "desc": "Outage: FlexDash V8",
        "desc1": "The main version of FlexDash is down. Developer are resolving problem.",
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
        