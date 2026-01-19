import qrcode # type: ignore
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

URL_DATA = "https://youtu.be/xdiEwdy2fmA?si=BpOoxayFxD3nyiI4"
QR_VERSION = 5
ERROR_LEVEL = qrcode.constants.ERROR_CORRECT_H
BORDER_SIZE = 4  

def get_qr_matrix(data, version, error_level):
    qr = qrcode.QRCode(
        version=version,
        error_correction=error_level,
        box_size=1,
        border=BORDER_SIZE,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    matrix = np.array(qr.get_matrix(), dtype=bool)
    qr_grid = np.where(matrix, 0, 1)
    
    return qr_grid, qr

def generate_halftone_target(image_path, full_grid_size, border_size):
    
    # Calcular o tamanho da área interna (onde a imagem vai ficar)
    inner_grid_size = full_grid_size - (2 * border_size)
    inner_pixel_size = inner_grid_size * 3
    
    try:
        img = Image.open(image_path).convert('L') # já carrega e deixa em tons de cinza a imagem
    except FileNotFoundError:
        print(f"ERRO: Imagem '{image_path}' não encontrada.")
        return None

    # Redimensionar imagem apenas para o tamanho INTERNO
    img_resized = img.resize((inner_pixel_size, inner_pixel_size), Image.LANCZOS)

    # Realizar o Dithering sobre a imagem em tons de cinza
    img_halftone = img_resized.convert('1')

    img_array_inner = np.array(img_halftone, dtype=int)
    img_array_inner = img_array_inner // 255 if img_array_inner.max() > 1 else img_array_inner

    # Criar um canvas BRANCO do tamanho TOTAL
    full_pixel_size = full_grid_size * 3
    final_image = np.ones((full_pixel_size, full_pixel_size), dtype=int) 

    offset = border_size * 3
    final_image[offset:offset+inner_pixel_size, offset:offset+inner_pixel_size] = img_array_inner
    
    return final_image
