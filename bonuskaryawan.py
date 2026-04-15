masakerja=int(input("Masukan masa karyawan: "))
performa=input("Masukan performa kerja anda (baik/kurang): ")
if masakerja >= 5 and performa == "baik":
    print("Selamat mendapatkan bonus besar")
elif masakerja <= 5 and performa == "baik":
    print("Selamat anda mendapatkan bonus kecil")
elif masakerja <= 5 and performa == "kurang":
    print("tidak dapat bonus satu pun")
    