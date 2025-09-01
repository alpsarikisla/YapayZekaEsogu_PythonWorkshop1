#Tür Dönüşümleri
print("*-*-*-*-*- Basit Hesap Makinesi -*-*-*-*-*")
str_sayi1 = input("Lütfen 1. sayıyı giriniz = ")
str_sayi2 = input("Lütfen 2. sayıyı giriniz = ")
# hayatına metinsel olarak başlayan str_sayi1 içindeki veriyi matamatiksel işlemlerde kullanabilmek için int(tamsayı) türüne döndürdük
sayi1 = int(str_sayi1)
sayi2 = int(str_sayi2)

toplam = sayi1 + sayi2
# sayısal veri taşıyan toplam değişkeni içindeki sayısal veriyi str(string)(metinsel) türe döndürdük
print("Toplam = " + str(toplam))
