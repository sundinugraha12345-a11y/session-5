kwh=int(input("Masukkan jumlah kWh yang digunakan: "))  
total_bayar=0

if kwh <= 100:
    total_bayar = kwh * 500

elif kwh <= 300:
    total_bayar= (100 * 500) + ((kwh - 100)* 000 )

else :
    total_bayar= (100 * 500) + (200 *1000) + ((kwh - 300) * 2000)
print("Total biaya listrik yang harus dibayar: Rp.", total_bayar)