import numpy as np
import matplotlib.pyplot as plt
import image_treatment as it
import qrcode # type: ignore
import patterns
from PIL import Image
from config import *

# LAMBDA = 0.45  
# INPUT_IMAGE_PATH = "natal.jpg"

# URL_DATA = "https://youtu.be/xdiEwdy2fmA?si=BpOoxayFxD3nyiI4"
# QR_VERSION = 5
# ERROR_LEVEL = qrcode.constants.ERROR_CORRECT_H
# BORDER_SIZE = 4  

# BLACK = 0
# WHITE = 1
# PESO = 0.3

def calculate_visual_difference(pat1, pat2):
    return np.mean(np.abs(pat1 - pat2))

def generate_halftone_qr(qr_grid, halftone_target, pattern_lib, lambda_val):

    grid_size = qr_grid.shape[0]
    final_size = grid_size * 3

    output_image = np.ones((final_size, final_size))
    
    # Loop de iterações ignorando as bordas
    for row in range(it.BORDER_SIZE, grid_size - it.BORDER_SIZE):
        for col in range(it.BORDER_SIZE, grid_size - it.BORDER_SIZE):
            
            module_color = qr_grid[row, col] 
            
            r_start, r_end = row * 3, (row + 1) * 3
            c_start, c_end = col * 3, (col + 1) * 3
            
            # Se for um marcador, mantém a cor original
            if is_function_pattern(row, col, grid_size):
                if module_color == 0: 
                    best_pattern = np.zeros((3, 3))
                else: 
                    best_pattern = np.ones((3, 3))
            else:

                # Se for dado comum, aplica a otimização visual (Halftone)
                target_patch = halftone_target[r_start:r_end, c_start:c_end]
                candidates = pattern_lib[module_color] # Pega candidatos com centro correto
                
                best_pattern = None
                lowest_cost = float('inf')
                
                for cand in candidates:
                    pattern = cand['pattern']
                    reliability = cand['reliability']
                    
                    vis_cost = calculate_visual_difference(pattern, target_patch)
                    rel_cost = 1.0 - reliability
                    
                    # Equação do custo
                    total_cost = vis_cost + (lambda_val * rel_cost)
                    
                    if total_cost < lowest_cost:
                        lowest_cost = total_cost
                        best_pattern = pattern
            
            output_image[r_start:r_end, c_start:c_end] = best_pattern
            
    return output_image



def is_function_pattern(row, col, size, border_size=it.BORDER_SIZE):
    safe_zone = 8 
    
    # Marcador de posição superior esquerdo
    if row < (safe_zone + border_size) and col < (safe_zone + border_size): return True
    
    # Marcador de posição superior direito
    if row < (safe_zone + border_size) and col >= (size - (safe_zone + border_size)): return True
    
    # Marcador de posição inferior esquerdo
    if row >= (size - (safe_zone + border_size)) and col < (safe_zone + border_size): return True
    
    # 4. Padrões de Temporização (linha e coluna 6)
    if row == (6 + border_size) or col == (6 + border_size): return True

    align_start = size - border_size - 9
    align_end = size - border_size - 4

    # 5. Marcador de alinhamento
    if align_start <= row < align_end and align_start <= col < align_end:
        return True
    
    return False


# Gerar o QR code em si 
qr_grid, qr_object = it.get_qr_matrix(it.URL_DATA, it.QR_VERSION, it.ERROR_LEVEL)
grid_size = qr_grid.shape[0]

pattern_lib = patterns.build_pattern_library()

# Gera a imagem em Halftone
halftone_target = it.generate_halftone_target(INPUT_IMAGE_PATH, grid_size, it.BORDER_SIZE)

# Faz o assignment dos padrões gerando o QR Code final
final_img_array = generate_halftone_qr(qr_grid, halftone_target, pattern_lib, LAMBDA)

# Visualização numa figura
# plt.figure(figsize=(10, 10))
# plt.imshow(final_img_array, cmap='gray', vmin=0, vmax=1)
# plt.axis('off')
# plt.show()

# Salva o QR code gerado
final_pil = Image.fromarray((final_img_array * 255).astype(np.uint8))
final_pil.save("halftone_qr_final.png")