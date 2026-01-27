import numpy as np
import matplotlib.pyplot as plt
import qrcode #type: ignore
from PIL import Image

INPUT_IMAGE_PATH = "your_path.jpg"
URL_DATA = "https://google.com"

LAMBDA = 0.45  
QR_VERSION = 5
BORDER_SIZE = 4  

BLACK = 0
WHITE = 1
PESO = 0.3