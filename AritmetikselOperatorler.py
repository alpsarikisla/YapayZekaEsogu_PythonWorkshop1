# Operatörler
# + operatörü sayısal değişkenlerde toplama metinsel değişkenlerde ekleme amacıyla kullanılır
# - operatörü çıkarma işlemi için kullanılır
# * operatörü çarpma işlemi için kullanılır
# / operatörü bölme işlemi için kullanılır

isim = "Alp"
soyisim = "Sarıkışla"
print(isim + soyisim)


sayi1 = 11
sayi2 = 3

toplam = sayi1 + sayi2
print("Toplam = ")
print(toplam)

fark = sayi1 - sayi2
print("Fark = ")
print(fark)

carpim = sayi1 * sayi2
print("Çarpım = ")
print(carpim)

bolum = sayi1 / sayi2
print("Bolum = ")
print(bolum)

mod = sayi1 % sayi2
print("Bölümünden kalan = ")
print(mod)

# yeni bir değişkene atama yapmadan değişkenin içindeki veriye ekleme yapmak
#sayi1 = sayi1 + 3
sayi1 += 3
print(sayi1)

sayi1 -= 3
print(sayi1)

sayi1 *= 3
print(sayi1)

sayi1 /= 3
print(sayi1)
