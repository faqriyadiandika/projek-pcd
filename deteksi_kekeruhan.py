import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca gambar
air_bersih = cv2.imread("air_bersih.png")
air_kotor = cv2.imread("air_kotor.png")

if air_bersih is None or air_kotor is None:
    print("Gambar tidak ditemukan!")
else:

    # Mengubah gambar menjadi RGB
    bersih_rgb = cv2.cvtColor(air_bersih, cv2.COLOR_BGR2RGB)
    kotor_rgb = cv2.cvtColor(air_kotor, cv2.COLOR_BGR2RGB)

    # Mengubah gambar menjadi grayscale
    gray_bersih = cv2.cvtColor(air_bersih, cv2.COLOR_BGR2GRAY)
    gray_kotor = cv2.cvtColor(air_kotor, cv2.COLOR_BGR2GRAY)

    # Menghitung rata-rata intensitas
    intensitas_bersih = np.mean(gray_bersih)
    intensitas_kotor = np.mean(gray_kotor)

    # Menghitung histogram
    hist_bersih = cv2.calcHist(
        [gray_bersih], [0], None, [256], [0, 256]
    )

    hist_kotor = cv2.calcHist(
        [gray_kotor], [0], None, [256], [0, 256]
    )

    # Menampilkan hasil analisis
    print("====================================")
    print(" DETEKSI KEKERUHAN AIR AKUARIUM")
    print("====================================")
    print("Air Bersih :", round(intensitas_bersih, 2))
    print("Air Kotor  :", round(intensitas_kotor, 2))

    print("------------------------------------")
    if intensitas_bersih > intensitas_kotor:
        print("Air bersih memiliki intensitas lebih tinggi.")
    elif intensitas_kotor > intensitas_bersih:
        print("Air kotor memiliki intensitas lebih tinggi.")
    else:
        print("Intensitas kedua gambar sama.")
    print("====================================")

    # Menampilkan gambar dan histogram
    plt.figure(figsize=(14, 9))

    plt.subplot(2, 2, 1)
    plt.imshow(bersih_rgb)
    plt.title("Gambar Air Bersih")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(kotor_rgb)
    plt.title("Gambar Air Kotor")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.plot(hist_bersih, color="blue")
    plt.title("Histogram Air Bersih")
    plt.xlabel("Intensitas Piksel")
    plt.ylabel("Jumlah Piksel")

    plt.subplot(2, 2, 4)
    plt.plot(hist_kotor, color="red")
    plt.title("Histogram Air Kotor")
    plt.xlabel("Intensitas Piksel")
    plt.ylabel("Jumlah Piksel")

    plt.tight_layout()
    plt.show()
