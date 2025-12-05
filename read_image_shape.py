import cv2
import numpy as np

# Görüntüyü oku
img = cv2.imread('greyphoto.jpg')

# Görüntünün shape bilgisini al
print("Görüntünün shape'i:", img.shape)
print("Yükseklik (Height):", img.shape[0])
print("Genişlik (Width):", img.shape[1])
print("Kanal sayısı (Channels):", img.shape[2])

# Gri tonlamalı olarak da oku
img_gray = cv2.imread('greyphoto.jpg', cv2.IMREAD_GRAYSCALE)
print("\nGri tonlamalı görüntünün shape'i:", img_gray.shape)
print("Yükseklik (Height):", img_gray.shape[0])
print("Genişlik (Width):", img_gray.shape[1])

# Görüntüyü göster
cv2.imshow('Orijinal Goruntu', img)
cv2.imshow('Gri Goruntu', img_gray)
print("\nGörüntüyü kapatmak için herhangi bir tuşa basın...")
cv2.waitKey(0)
cv2.destroyAllWindows()

