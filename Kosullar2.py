# Birden çok koşul var ise

# konsoldan alınan sayı 0 - 100 arasında ise sayı 1. aralıkta yazılacak
# konsoldan alınan bu aralık dışında ise sayı aralık dışıdır yazalım
sayi = int(input("Lütfen sayı giriniz = "))

# and Kullanımı                     or Kullanımı
# True and True     =   True        True or True    =   True
# True and False    =   False       True or False   =   True
# False and True    =   False       False or True   =   True
# False and False   =   False       False or False  =   False

if (sayi > 0) and (sayi <= 100):
    print("Sayı 1. aralıkta")
else:
    print("Sayı aralık dışındadır")