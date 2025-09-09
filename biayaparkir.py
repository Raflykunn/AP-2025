# durasi_parkir = int(input("Masukkan durasi parkir "))


# if (durasi_parkir > 1):
#     durasi_parkir -= 1
#     jumlah_biaya_pertama = 5000
#     jumlah_biaya_selanjut = durasi_parkir * 3000
#     total_biaya = jumlah_biaya_pertama + jumlah_biaya_selanjut
#     print('biayanya', total_biaya)
# elif (durasi_parkir == 1):
#     jumlah_biaya = durasi_parkir * 5000
#     print('biayanya', jumlah_biaya)
# else:
#     print('perhatikan inputannya')

tiket_dewasa = int(input('Masukkan jumlah tiket dewasa : '))
tiket_anak = int(input('Masukkan jumlah tiket anak : '))

tiket_dewasa *= 50000
tiket_anak *= 30000

total_biaya = tiket_dewasa + tiket_anak
total_biaya_dipajak = total_biaya + (total_biaya * 5 // 100)

print ('Total biaya tiket bioskop', total_biaya)
print ('Total biaya setelah pajak (5%)', total_biaya_dipajak)