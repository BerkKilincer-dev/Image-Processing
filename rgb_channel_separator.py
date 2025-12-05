import cv2
import numpy as np

# Resmi oku
image = cv2.imread('colorPhoto.jpg')

if image is None:
    print("Hata: Resim yüklenemedi!")
    exit()

# BGR kanallarını ayır (OpenCV BGR formatında çalışır)
b, g, r = cv2.split(image)

# RGB kanallarını ayrı ayrı görselleştirmek için renkli gösterim oluştur
# Kırmızı kanal - sadece kırmızı renkte göster
red_channel = np.zeros_like(image)
red_channel[:, :, 2] = r  # BGR formatında R son indekste

# Yeşil kanal - sadece yeşil renkte göster
green_channel = np.zeros_like(image)
green_channel[:, :, 1] = g

# Mavi kanal - sadece mavi renkte göster
blue_channel = np.zeros_like(image)
blue_channel[:, :, 0] = b

# Gri tonlamalı gösterim (her kanalın yoğunluğunu görmek için)
red_gray = cv2.merge([r, r, r])
green_gray = cv2.merge([g, g, g])
blue_gray = cv2.merge([b, b, b])

# Orijinal resmi göster
cv2.imshow('Orijinal Resim', image)

# Her kanalı renkli göster
cv2.imshow('Kirmizi Kanal (Renkli)', red_channel)
cv2.imshow('Yesil Kanal (Renkli)', green_channel)
cv2.imshow('Mavi Kanal (Renkli)', blue_channel)

# Her kanalı gri tonlamalı göster
cv2.imshow('Kirmizi Kanal (Gri)', red_gray)
cv2.imshow('Yesil Kanal (Gri)', green_gray)
cv2.imshow('Mavi Kanal (Gri)', blue_gray)

print("\n=== RGB Kanal Bilgileri ===")
print(f"Resim boyutu: {image.shape}")
print(f"\nKirmizi kanal - Min: {r.min()}, Max: {r.max()}, Ortalama: {r.mean():.2f}")
print(f"Yesil kanal - Min: {g.min()}, Max: {g.max()}, Ortalama: {g.mean():.2f}")
print(f"Mavi kanal - Min: {b.min()}, Max: {b.max()}, Ortalama: {b.mean():.2f}")
print("\nPencereleri kapatmak için herhangi bir tuşa basın...")

# Bir tuşa basılana kadar bekle
cv2.waitKey(0)
cv2.destroyAllWindows()


