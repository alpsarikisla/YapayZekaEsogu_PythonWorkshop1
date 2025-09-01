# kullanıcıdan alınan Vize Ve Final Not Ortalaması 70 üstü ise geçtiniz
# değilse Kaldınız yazan uygulamayı geliştiriniz
vizeNotu = float(input("Lütfen Vize notunuzu giriniz = "))
finalNotu = float(input("Lütfen Final Notunuzu Giriniz = "))

ortalama = (vizeNotu * 0.4 ) + (finalNotu * 0.6)
print("Ortalamanız = " + str(ortalama))

if ortalama >= 70:
    print("Geçtiniz")
else:
    print("Kaldınız")