import numpy as np
import matplotlib.pyplot as plt
import qrcode #type: ignore
from PIL import Image

LAMBDA = 0.45  
INPUT_IMAGE_PATH = "natal.jpg"

URL_DATA = "https://youtu.be/xdiEwdy2fmA?si=BpOoxayFxD3nyiI4"
QR_VERSION = 5
BORDER_SIZE = 4  

BLACK = 0
WHITE = 1
PESO = 0.3