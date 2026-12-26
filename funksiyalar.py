def salomlash(ism):
    return f"Assalomu alaykum {ism}"


def qosh(a,b):
    print(a+b)

def chegirma_hisobla(narx, foiz):
    """Narxdan foiz bo‘yicha chegirmani ayirib, yangi narxni qaytaradi."""
    chegirma = narx * foiz / 100
    return narx - chegirma


print(salomlash("Saidakbarxon"))
print(salomlash("Yusufxo'ja"))

# narx = int(input("Mahsulot narxini kiriting: "))
# foiz = int(input("Mahsulot chegirma foizini kiriting: "))
# print(chegirma_hisobla(narx,foiz))

def ortacha(a, b, c):
    jami = a + b + c
    return jami / 3

print(ortacha(5, 4, 3))

def salomlash(ism, til="uz"):
    if til == "en":
        return f"Hello, {ism}!"
    return f"Salom, {ism}!"

print(salomlash("Aziz"))          # Salom, Aziz!
print(salomlash("Aziz", "en"))    # Hello, Aziz!
