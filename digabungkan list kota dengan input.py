list_kota = [
    'jakarta','palembang','pangkal','pinang',
    'solo','depok','semarang'
]

kotayangdicari = input('ketik nama kota yang kamu cari: ')

for i, kota in enumerate (list_kota):
    #kata yang kita cari diubah ke lowercase agar menjadi case intensive
    if kota.lower() == kotayangdicari.lower():
        print('kota yang anda cari berada di indeks', i)
        continue
else:
        print('maaf kota yang anda cari tidak ada')