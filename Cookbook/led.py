from time import sleep

from gpiozero import TrafficLights

lights = TrafficLights(26, 19, 13)

try:
    while True:
        lights.green.on()
        sleep(1)
        lights.green.off()
        sleep(1)
        lights.amber.on()
        sleep(1)
        lights.amber.off()
        sleep(1)
        lights.red.on()
        sleep(1)
        lights.red.off()
        sleep(1)
except KeyboardInterrupt:
    print("Shutting down lights")
    lights.close()
