shoping=int(input("Masukkan jumlah belanjaan: "))
if shoping >= 100000 :
    diskon =shoping * 0.10
    totalbayar = shoping - diskon
print(f"Selamat anda mendapatkan diskon 10% total bayar belanjaan anda: Rp {totalbayar:,.0f}".replace(",", "."))
if shoping < 100000 :
    print(f"anda tidak mendapatkan diskon total bayar belanjaan anda: Rp {totalbayar:,.0f}".replace(",", "."))
