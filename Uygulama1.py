

# Kullanıcıdan alınan isim soyisim ve doğum yılı verilerinden isim soy isim ve yaş bilgisini yazdıralım

print("*-*-*-*-*- Etkinlik Kayıt Formu -*-*-*-*-*-*-*")
print("Bilgileri eksiksiz doldurunuz")
isim = input("İsim = ")
soyisim = input("Soyisim = ")
str_dogumYil = input("Dogum yılı = ")
dogumYili = int(str_dogumYil)

yas = 2025 - dogumYili
print("Merhaba " + isim + " " + soyisim)
print("Yaş = " + str(yas))
yasuygunmu = yas >= 18
print("Yaş Uygunluğu = " + str(yasuygunmu))


