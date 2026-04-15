score=int(input("Masukkan nilai akhir: "))
absen=int(input("Masukkan jumlah kehadiran: "))
indeks="Tidak Lulus"
if score >= 70 and absen >= 50 :
    indeks="Lulus"
elif score >= 70 and absen < 50 :
    indeks="perbaikan nilai"
elif score < 70 and absen >= 50 :
    indeks="perbaikan nilai"
print("Status kelulusan: ", indeks)


