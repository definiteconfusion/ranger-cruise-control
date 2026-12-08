import os
from time import sleep

CHIP = "/sys/class/pwm/pwmchip0"
PWM = CHIP + "/pwm0"

MIN_US = 500     # pulse at 0 degrees
MAX_US = 2500    # pulse at 180 degrees
TRAVEL = 180     # change this if the servo's real travel differs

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
write(PWM + "/duty_cycle", 1_500_000)  # start at center
write(PWM + "/enable", 1)

try:
    sleep(1)
    for a in (90, 45, 90, 135, 90):
        set_angle(a)
        print("angle", a)
        sleep(1.5)
finally:
    write(PWM + "/enable", 0)
    write(CHIP + "/unexport", 0)
