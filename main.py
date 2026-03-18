import cv2
import numpy as np
import os

# Nama file gambar
image_path = 'gambar.png'

# Cek apakah file ada
if not os.path.exists(image_path):
    print(f"File '{image_path}' tidak ditemukan.")
else:
    try:
        # Membaca gambar
        img_color = cv2.imread(image_path)
        img_gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        # Validasi hasil pembacaan gambar
        if img_color is None or img_gray is None:
            print("Gambar gagal dibaca. Pastikan file gambar valid.")
        else:
            # 1. Histogram Equalization
            equalized = cv2.equalizeHist(img_gray)

            # 2. Spatial Smoothing
            smoothing = cv2.blur(img_color, (3, 3))

            # 3. Spatial Sharpening
            kernel = np.array([
                [0, -1, 0],
                [-1, 5, -1],
                [0, -1, 0]
            ], dtype=np.float32)

            sharpen = cv2.filter2D(img_color, -1, kernel)

            # Menampilkan hasil
            cv2.imshow('Citra Asli Gray', img_gray)
            cv2.imshow('Histogram Equalization', equalized)
            cv2.imshow('Citra Asli Color', img_color)
            cv2.imshow('Spatial Smoothing', smoothing)
            cv2.imshow('Spatial Sharpening', sharpen)

            print("Tekan tombol 's' untuk menyimpan hasil.")
            print("Tekan tombol lain untuk keluar tanpa menyimpan.")

            key = cv2.waitKey(0) & 0xFF

            # Simpan hanya jika user menekan tombol 's'
            if key == ord('s'):
                cv2.imwrite('hasil_equalization.jpg', equalized)
                cv2.imwrite('hasil_smoothing.jpg', smoothing)
                cv2.imwrite('hasil_sharpening.jpg', sharpen)
                print("Gambar berhasil disimpan.")
            else:
                print("Gambar tidak disimpan.")

            cv2.destroyAllWindows()

    except cv2.error as e:
        print("Terjadi error pada OpenCV:")
        print(e)