from PIL import Image

from src import detectAmbulanceInImage
from src.utils import captureImage, turnOnLeftLights, turnOnRightLights

IMAGE_PATH = "captures/capture.jpeg"

if __name__ == "__main__":
    image = captureImage(IMAGE_PATH)
    # image = Image.open(IMAGE_PATH)

    if detectAmbulanceInImage(image):
        print("Ambulance detected! Turning on red lights")
        turnOnLeftLights("red")
        turnOnRightLights("green")
    else:
        print("No ambulance detected. Turning on green lights")
        turnOnLeftLights("green")
        turnOnRightLights("red")  
