shoping=int(input("Masukkan jumlah belanjaan: "))
if shoping >= 500000 :
    diskon =shoping * 0.20
    totalbayar = shoping - diskon
    print(f"Selamat anda mendapatkan diskon 20% total bayar belanjaan anda: Rp {totalbayar:,.0f}".replace(",", "."))
elif shoping >= 300000 :
    diskon =shoping * 0.10
    totalbayar = shoping - diskon
    print(f"Selamat anda mendapatkan diskon 15% total bayar belanjaan anda: Rp {totalbayar:,.0f}".replace(",", "."))
elif shoping >= 100000 :
    diskon =shoping * 0.5
    totalbayar = shoping - diskon
    print(f"Selamat anda mendapatkan diskon 10% total bayar belanjaan anda: Rp {totalbayar:,.0f}".replace(",", "."))
else:
    print(f"anda tidak mendapatkan diskon total bayar belanjaan anda: Rp {shoping:,.0f}".replace(",", "."))