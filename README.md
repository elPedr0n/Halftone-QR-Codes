# Halftone-QR-Codes

This repository contains the Final Project of the _Fundamentals of Image Processing_. The main objective is to transform a normal image into a QR Code, using the paper **Halfote QR Codes**, written by Chu et al. (2013) and submitted for SIBGRAPH ASIA 2013.

# How to use
1. Download the ZIP
2. Put in the same directory the image you want to transform into the QR Code
3. In `config.py`:
    * Change `INPUT_IMAGE_PATH` to be the path of the source image
    * Change `URL_DATA` to be the url you want the QR Code to link
4. Run `python3 assignment.py`
5. Your Halftone QR Code will be saved as `halftone_qr_final.png`.