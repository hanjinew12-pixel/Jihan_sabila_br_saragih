def linear_search(daftar_data, target):
    panjang_data = len(daftar_data)
    langka = 0

    for index in range(panjang_data):
        langka += 1
        if daftar_data[index] == target:
            return index, langka
    return -1, langka


antrian = [101, 102, 103, 104, 105, 107, 108, 109]
angka = int(input("Masukkan Target:"))
cari, langka = linear_search(antrian, angka)
print("Posisi Index Ke :", cari)
print("Jumlah Langkah :", langka)
