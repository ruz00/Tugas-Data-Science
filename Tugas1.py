import numpy as np
import pandas as pd

dct = pd.read_csv("calon_tni.csv")

print("\n=== Data Calon TNI ===")
print(dct)

print("\n=== Statistik Tinggi Badan ===")
print(dct['tinggi'].describe())

RataRata = dct['tinggi'].mean()
Tertinggi = dct['tinggi'].max()
Terendah = dct['tinggi'].min()
Median = dct['tinggi'].median()
print("Tinggi rata-rata:", RataRata)
print("Tertinggi:", Tertinggi)
print("Terendah:", Terendah)
print("Median:", Median)

rata_rata = dct["tinggi"].mean()
print("\n=== Calon di atas rata-rata tinggi ===")
print(dct[dct["tinggi"] > rata_rata][["nama", "alamat", "tinggi"]])

print("\n=== Urutan dari Tertinggi ke Terendah ===")
urut = dct.sort_values(by="tinggi", ascending=False)
print(urut[["nama", "alamat", "tinggi"]])

def KategoriTinggi(x):
    if x < 170:
        return "Pendek"
    elif 170 <= x <= 178:
        return "Sedang"
    else:
        return "Tinggi"
dct["kategori"] = dct["tinggi"].apply(KategoriTinggi)

print("\n=== Data dengan Kategori ===")
print(dct)

print("\n=== Jumlah Calon per Kategori ===")
print(dct["kategori"].value_counts())

std_dev = dct["tinggi"].std()
varian = dct["tinggi"].var()

print("\n=== Statistik Lanjutan ===")
print(f"Standar Deviasi : {std_dev:}")
print(f"Variansi        : {varian:}")

tertinggi = dct.loc[dct["tinggi"].idxmax()]
print("\n=== Calon dengan Tinggi Badan Tertinggi ===")
print(f"Nama   : {tertinggi['nama']}")
print(f"Alamat : {tertinggi['alamat']}")
print(f"Tinggi : {tertinggi['tinggi']} cm")