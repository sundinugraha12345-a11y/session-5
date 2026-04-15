nilai = "100 50 300 "
nilai = nilai.split()
nilai1 = int(nilai[0])
nilai2 = int(nilai[1])  
nilai3 = int(nilai[2])
nilaiterbesar = nilai1
if nilai2 > nilaiterbesar :
    nilaiterbesar = nilai2
if nilai3 > nilaiterbesar :
    nilaiterbesar = nilai3
print("Nilai terbesar adalah: ", nilaiterbesar)