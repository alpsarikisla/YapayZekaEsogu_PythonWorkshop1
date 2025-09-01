from datetime import datetime

print("Sistem Zamanı = ")
print(datetime.now())
print("Sistem Zamanı = " + str(datetime.now()))

suan = datetime.now()
print("Bu yıl = " + datetime.strftime(suan, "%Y"))
print("Bu Ay = " + datetime.strftime(suan, "%B"))
print("Bu Gün = " + datetime.strftime(suan, "%A"))
print("Bu Gün = " + datetime.strftime(suan, "%a"))
print("Tarih = " + datetime.strftime(suan, "%A/%B/%Y"))

print("Yıl = " + str(suan.year))
print("Ay = " + str(suan.month))
print("Gün = " + str(suan.day))

tamamlandimi = suan.day > 15

print("Ayın yarısı tamamlandı mı = " + str(tamamlandimi))

islemzamani = suan.hour
print("İşlem zamanı = " + str(islemzamani))
tamamlanmazamani = suan.hour + 3
print("tamamlanma zamanı = " + str(tamamlanmazamani))

# 18 August 2025 Monday
simdi = datetime.now()
print(str(simdi.day) + " " + datetime.strftime(simdi, "%B") + " " + str(simdi.year) + " " + datetime.strftime(simdi, "%A"))
