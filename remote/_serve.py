import os
from time import sleep
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

CHIP = "/sys/class/pwm/pwmchip0"
PWM = CHIP + "/pwm0"

MIN_US = 500
MAX_US = 2500
TRAVEL = 180

def write(path, value):
    with open(path, "w") as f:
        f.write(str(value))

def set_angle(angle):
    angle = max(0, min(TRAVEL, angle))
    us = MIN_US + (angle / TRAVEL) * (MAX_US - MIN_US)
    write(PWM + "/duty_cycle", int(us * 1000))

if not os.path.exists(PWM):
    write(CHIP + "/export", 0)
    sleep(0.2)

write(PWM + "/period", 20_000_000)
write(PWM + "/duty_cycle", 1_500_000)
write(PWM + "/enable", 1)

App = FastAPI()

App.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@App.get("/root")
async def root(request: Request):
    HEADER = request.headers
    set_angle(int(HEADER.get("angle")))
    print(f"ANGLE SET TO: {HEADER.get("angle")}")
    pass

uvicorn.run(App, host="192.168.2.3", port=8080)