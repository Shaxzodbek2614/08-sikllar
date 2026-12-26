import random

print("Son topish o'yiniga xush kelibsiz!")

oyin_davom_etadi = True

while oyin_davom_etadi:
    # Kompyuter 1 dan 100 gacha tasodifiy son tanlaydi
    yashirin_son = random.randint(1, 50)
    urinishlar = 0

    print("\nMen 1 dan 100 gacha bir son o'yladim. Uni topishga harakat qiling!")

    while True:
        kiritma = input("Taxminingizni kiriting: ").strip()

        # Kiritilgan qiymat butun son ekanligini tekshiramiz
        try:
            taxmin = int(kiritma)
        except ValueError:
            print("Iltimos, faqat butun son kiriting!")
            continue

        # Son 1 dan 100 gacha oraliqda ekanligini tekshiramiz
        if taxmin < 1 or taxmin > 100:
            print("Iltimos, 1 dan 100 gacha bo'lgan son kiriting!")
            continue

        urinishlar += 1

        # Taxminni yashirin son bilan solishtiramiz
        if taxmin < yashirin_son:
            print("Kattaroq")
        elif taxmin > yashirin_son:
            print("Kichikroq")
        else:
            print(f"Tabriklayman! Siz {yashirin_son} sonini {urinishlar} ta urinishda topdingiz.")
            break

    # O'yinchi yana o'ynashni xohlashini so'raymiz
    while True:
        javob = input("Yana o‘ynaysizmi? (ha/yo‘q): ").strip().lower()
        if javob in ("ha", "h"):
            break
        elif javob in ("yo‘q", "yo'q", "yoq", "y"):
            print("O'yin uchun rahmat! Xayr!")
            oyin_davom_etadi = False
            break
        else:
            print("Iltimos, 'ha' yoki 'yo‘q' deb javob bering.")
