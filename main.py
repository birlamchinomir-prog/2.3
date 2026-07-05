ombor = {}


def menu_korsat():
    print()
    print("=== DO'KON OMBORI ===")
    print("1. Mahsulot qo'shish")
    print("2. Barcha mahsulotlarni ko'rish")
    print("3. Mahsulot sotish")
    print("4. Mahsulot narxini o'zgartirish")
    print("5. Mahsulot qidirish")
    print("6. Kam qolgan mahsulotlarni ko'rish")
    print("7. Umumiy ombor qiymatini hisoblash")
    print("8. Eng qimmat mahsulotni topish")
    print("9. Mahsulotni o'chirish")
    print("10. Chiqish")
    print()


def mahsulot_qoshish():
    nomi = input("Mahsulot nomini kiriting: ")
    if nomi in ombor:
        print(f"{nomi} allaqachon omborda mavjud")
        return
    narx = float(input("Narxini kiriting: "))
    miqdor = int(input("Miqdorini kiriting: "))
    ombor[nomi] = {
        "narx": narx,
        "miqdor": miqdor
    }
    print(f"{nomi} omborga qo'shildi")


def barcha_mahsulotlar():
    if len(ombor) == 0:
        print("Ombor bo'sh")
        return
    print("=== Ombordagi mahsulotlar ===")
    for nomi in ombor:
        malumot = ombor[nomi]
        print(f"{nomi}: narxi - {malumot['narx']} so'm, qoldiq - {malumot['miqdor']} dona")


def mahsulot_sotish():
    nomi = input("Sotiladigan mahsulot nomini kiriting: ")
    if nomi not in ombor:
        print(f"{nomi} omborda topilmadi")
        return
    sotiladigan_miqdor = int(input("Nechta dona sotiladi: "))
    joriy_miqdor = ombor[nomi]["miqdor"]

    if sotiladigan_miqdor > joriy_miqdor:
        print("Omborda yetarli miqdor yo'q")
        return

    ombor[nomi]["miqdor"] -= sotiladigan_miqdor
    narx = ombor[nomi]["narx"]
    umumiy_summa = narx * sotiladigan_miqdor
    print(f"{sotiladigan_miqdor} dona {nomi} sotildi")
    print(f"Umumiy summa: {umumiy_summa} so'm")
    print(f"Qolgan miqdor: {ombor[nomi]['miqdor']} dona")


def narx_ozgartirish():
    nomi = input("Narxini o'zgartirmoqchi bo'lgan mahsulot nomini kiriting: ")
    if nomi not in ombor:
        print(f"{nomi} omborda topilmadi")
        return
    yangi_narx = float(input("Yangi narxni kiriting: "))
    ombor[nomi]["narx"] = yangi_narx
    print(f"{nomi} ning narxi {yangi_narx} so'mga o'zgartirildi")


def mahsulot_qidirish():
    nomi = input("Qidirilayotgan mahsulot nomini kiriting: ")
    if nomi in ombor:
        malumot = ombor[nomi]
        print(f"Nomi: {nomi}")
        print(f"Narxi: {malumot['narx']} so'm")
        print(f"Qoldiq: {malumot['miqdor']} dona")
    else:
        print(f"{nomi} omborda topilmadi")


def kam_qolgan_mahsulotlar():
    chegara = int(input("Chegara miqdorini kiriting (masalan 10): "))
    topildi = False
    print(f"=== {chegara} donadan kam qolgan mahsulotlar ===")
    for nomi in ombor:
        if ombor[nomi]["miqdor"] < chegara:
            print(f"{nomi}: {ombor[nomi]['miqdor']} dona qoldi")
            topildi = True
    if not topildi:
        print("Kam qolgan mahsulot yo'q")


def umumiy_qiymat():
    if len(ombor) == 0:
        print("Ombor bo'sh")
        return
    jami = 0
    for nomi in ombor:
        narx = ombor[nomi]["narx"]
        miqdor = ombor[nomi]["miqdor"]
        jami += narx * miqdor
    print(f"Umumiy ombor qiymati: {jami} so'm")


def eng_qimmat_mahsulot():
    if len(ombor) == 0:
        print("Ombor bo'sh")
        return
    eng_qimmat_nomi = None
    eng_yuqori_narx = -1
    for nomi in ombor:
        narx = ombor[nomi]["narx"]
        if narx > eng_yuqori_narx:
            eng_yuqori_narx = narx
            eng_qimmat_nomi = nomi
    print(f"Eng qimmat mahsulot: {eng_qimmat_nomi} ({eng_yuqori_narx} so'm)")


def mahsulot_ochirish():
    nomi = input("O'chirmoqchi bo'lgan mahsulot nomini kiriting: ")
    if nomi in ombor:
        del ombor[nomi]
        print(f"{nomi} ombordan o'chirildi")
    else:
        print(f"{nomi} omborda topilmadi")


def dastlabki_malumot_yuklash():
    ombor["Non"] = {"narx": 3000, "miqdor": 50}
    ombor["Sut"] = {"narx": 8000, "miqdor": 30}
    ombor["Tuxum"] = {"narx": 1200, "miqdor": 5}
    ombor["Yog'"] = {"narx": 25000, "miqdor": 15}


def dastur_haqida():
    print()
    print("Bu dastur do'kon ombori mahsulotlarini boshqarish uchun yaratilgan.")
    print("Mahsulot qo'shish, sotish, narxini o'zgartirish va qidirish mumkin.")
    print()


def asosiy_dastur():
    dastlabki_malumot_yuklash()
    dastur_haqida()

    while True:
        menu_korsat()
        tanlov = input("Amalni tanlang (1-10): ")

        if tanlov == "1":
            mahsulot_qoshish()
        elif tanlov == "2":
            barcha_mahsulotlar()
        elif tanlov == "3":
            mahsulot_sotish()
        elif tanlov == "4":
            narx_ozgartirish()
        elif tanlov == "5":
            mahsulot_qidirish()
        elif tanlov == "6":
            kam_qolgan_mahsulotlar()
        elif tanlov == "7":
            umumiy_qiymat()
        elif tanlov == "8":
            eng_qimmat_mahsulot()
        elif tanlov == "9":
            mahsulot_ochirish()
        elif tanlov == "10":
            print("Dastur yakunlandi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov, 1 dan 10 gacha son kiriting")


asosiy_dastur()