Daftar_Barang = []
print("=== PROGRAM PENCATAT BARANG ===")
Jumlah = int(input("Berapa Barang Yang Ingin Kamu Catat: "))
for i in range(Jumlah):
    Nama_Barang = input(f"Masukkan nama barang ke-{i + 1} : ")
    Daftar_Barang.append(Nama_Barang)
print("\nDaftar Barang:")
for i, barang in enumerate(Daftar_Barang, start=1):
    print(f"{i}. {barang}")
for barang in Daftar_Barang:
    if len(barang) >= 5:
        print(f"- {barang} (barang dengan jumlah huruf lebih dari atau sama dengan 5)")
    else:
        print(f"- {barang} (barang dengan jumlah huruf kurang dari 5)")
print(f"total: {len(Daftar_Barang)} barang.")
