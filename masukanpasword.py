limit = 4
percobaan = 0
while percobaan < limit:
    masukanpasword = input("Masukan password: ")
    if masukanpasword == "admin123":
        print("Selamat datang di sisttem ")
        break
    else:
        print("password yang anda masukan salah")
        percobaan += 1