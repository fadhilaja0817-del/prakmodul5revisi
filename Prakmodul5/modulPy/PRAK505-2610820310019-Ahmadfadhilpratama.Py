def Biodata(tahunLahir, A, B):
    tahun_sekarang = 2020
    umur = tahun_sekarang - tahunLahir
    print(f"Perkenalkan Nama Saya : {A}")
    print(f"Umur Saya : {umur}")
    print(f"Saya Adalah Angkatan : {tahun_sekarang}")
    print(f"Asal Saya dari : {B}")

tahunLahir = int(input())
A = input().strip()
B = input().strip()
Biodata(tahunLahir, A, B)
