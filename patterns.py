import numpy as np
import matplotlib.pyplot as plt
from config import BLACK, WHITE, PESO


def generate_all_patterns():

    patterns = []
    for i in range(512):
        binary_string = format(i, '09b')
        
        array_1d = np.array([int(c) for c in binary_string])
        
        pattern_3x3 = array_1d.reshape((3, 3))
        patterns.append(pattern_3x3)
    return patterns

def calculate_complexity(pattern):
    
    edges = 0
    # arestas Horizontais
    edges += np.sum(np.abs(np.diff(pattern, axis=1)))
    # arestas Verticais
    edges += np.sum(np.abs(np.diff(pattern, axis=0)))
    
    # Máximo de arestas em 3x3 é 12. Normalizar para 0.0 a 1.0.
    return edges / 12.0

def calculate_reliability_heuristic(pattern, target_color):
    
    # Métrica de Similaridade (SIM)
    matching_pixels = np.sum(pattern == target_color)
    sim_score = matching_pixels / 9.0 
    
    # Métrica de Complexidade (COMP)
    comp_score = calculate_complexity(pattern)
    
    # Combinação (
    reliability = sim_score - (PESO * comp_score)
    
    return max(0.01, min(1.0, reliability))

def build_pattern_library():
    
    all_patterns = generate_all_patterns()
    
    library = {
        BLACK: [], 
        WHITE: []  
    }
    
    for idx, pat in enumerate(all_patterns):
        center_pixel = pat[1, 1] 
        
        
        r_i = calculate_reliability_heuristic(pat, center_pixel)
        
        entry = {
            'id': idx,
            'pattern': pat,
            'reliability': r_i
        }
        
        library[center_pixel].append(entry)
        
    return library
