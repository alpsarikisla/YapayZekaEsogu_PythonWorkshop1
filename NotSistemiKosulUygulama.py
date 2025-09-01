print("Lütfen sınav notlarınız giriniz")
s1 = int(input("1. Sınav Notu = "))
s2 = int(input("2. sınav Notu = "))

ortalama = (s1 + s2) / 2
print("Ortalama = " + str(ortalama))

if ortalama < 20:
    print("Başarısız")
elif ortalama < 45:
    print("Zayıf")
elif ortalama < 70:
    print("Orta")
elif ortalama < 85:
    print("İyi")
else:
    print("Pekiyi")