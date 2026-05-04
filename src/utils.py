from os import system
from time import sleep

from gpiozero import TrafficLights
from PIL import Image

try:
    leftLights = TrafficLights(26, 19, 13)
    rightLights = TrafficLights(14, 15, 18)
except Exception as e:
    print(f"Failed to initialize lights: {e}")


def captureImage(path: str = "captures/capture.jpg") -> Image.Image:
    try:
        print("Capturing image...")
        system(f"rpicam-jpeg -o {path} -t 2000 --width 1024 --height 768")
        print(f"Image captured and saved to {path}")
        return Image.open(path)
    except Exception as e:
        print(f"Failed to capture image: {e}")
        return None

def turnOnRightLights(color: str) -> None:
    print(f"Turning on {color} lights")
    pauseDuration = 5
    try:
        match color:
            case "red":
                rightLights.red.on()
                sleep(pauseDuration)
            case "yellow":
                rightLights.amber.on()
                sleep(pauseDuration)
            case "green":
                rightLights.green.on()
                sleep(pauseDuration)
            case _:
                print(f"Unknown color: {color}")
    except Exception as e:
        print(f"Failed to turn on lights: {e}")
    except KeyboardInterrupt:
        print("Keyboard interrupt: lights turned off")
        rightLights.close()
    finally:
        print("Lights turned off")
        rightLights.close()

def turnOnLeftLights(color: str) -> None:
    print(f"Turning on {color} lights")
    pauseDuration = 5
    try:
        match color:
            case "red":
                leftLights.red.on()
                sleep(pauseDuration)
            case "yellow":
                leftLights.amber.on()
                sleep(pauseDuration)
            case "green":
                leftLights.green.on()
                sleep(pauseDuration)
            case _:
                print(f"Unknown color: {color}")
    except Exception as e:
        print(f"Failed to turn on lights: {e}")
    except KeyboardInterrupt:
        print("Keyboard interrupt: lights turned off")
        leftLights.close()
    finally:
        print("Lights turned off")
        leftLights.close()
