# if - elif - else kullanımı
# Birbirine bağlı birden çok koşul var ise

print("Lütfen sınav notlarınız giriniz")
s1 = int(input("1. Sınav Notu = "))

if (s1 >= 0) and (s1 <= 100):
    s2 = int(input("2. sınav Notu = "))
    if (s2 >= 0) and (s2 <= 100):
        ortalama = (s1 + s2) / 2
        print("Ortalama = " + str(ortalama))
        if (ortalama >= 0) and (ortalama < 20):
            print("Başarısız")
        if (ortalama >= 20) and (ortalama < 45):
            print("Zayıf")
        if (ortalama >= 45) and (ortalama < 70):
            print("Orta")
        if (ortalama >= 70) and (ortalama < 85):
            print("İyi")
        if (ortalama >= 85) and (ortalama < 100):
            print("Pekiyi")
    else:
        print("2. Sınav Notu Hatalı Girildi")
else:
    print("1. Sınav Notu Hatalı Girildi")
