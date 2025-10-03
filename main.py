#1.Foydalanuvchidan ikkita son olib, ularning musbat yoki manfiy ekanligini tekshirish va natijani chiqarish. 

son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))

if son1 > 0:
    print("Birinchi son musbat.")
elif son1 < 0:
    print("Birinchi son manfiy.")
else:
    print("Birinchi son nol.")

if son2 > 0:
    print("Ikkinchi son musbat.")
elif son2 < 0:
    print("Ikkinchi son manfiy.")
else:
    print("Ikkinchi son nol.")

#2.Foydalanuvchidan yoshini so‘rab, agar u 18 yoshdan kichik bo‘lsa, "Yoshingiz yetarli emas", aks holda "Xush kelibsiz!" degan xabar chiqarish.
yosh = int(input("Yoshingizni kiriting: "))
if yosh < 18:
    print("Yoshingiz yetarli emas.")
else:
    print("Xush kelibsiz!")

#3.Foydalanuvchidan ikkita son olib, ularning musbatligini va kattaligini tekshirish (and, or operatorlari bilan).
son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))

if son1 > 0 and son2 > 0:
    print("Ikkala son ham musbat.")
elif son1 < 0 and son2 < 0:
    print("Ikkala son ham manfiy.")
elif son1 > 0 and son2 < 0:
    print("Birinchi son musbat, ikkinchi son manfiy.")
elif son1 < 0 and son2 > 0:
    print("Birinchi son manfiy, ikkinchi son musbat.")
else:
    print("Kamida bitta son nol.")

5.Foydalanuvchidan login va parol sorab, agar ularni togri kiritgan bolsa, "Tizimga xush kelibsiz!", aks holda "Xato login yoki parol" degan xabar chiqarish
