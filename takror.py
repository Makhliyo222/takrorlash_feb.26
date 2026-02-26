matn = "Men yangi 📱 oldim"
print(matn)
ism = 'Makhliyo'
print("Mening ismim " + ism)
ism = 'Makhliyo'
familya = 'Atanazarova'
print(ism  + ' ' + familya)  # bosh joy ochadi
# f string
ism = "Makhliyo"
familya = 'Atanazarova'
ism_sharif = f"{ism} {familya}"
print(ism_sharif)
# uzun matn 
ism = "Anna"
familya = 'Helen'
print(f"Salom, mening ismim {ism}. {familya} {ism}")
# boshliq qoshish uchn \t  
# yangi qator boshlash uchn \n
print('Hello World!')
print('Hello \tWorld!')
print('Hello \nWorld!')
# upper() hamma harfni katta qiladi
ism = 'Mahliyo'
familya = 'Atanazarova✨'
ism_sharif = f"{ism} {familya}"
print(ism_sharif.upper())
# lower() hammasini kichi atadi
ism = 'Mahliyo'
familya = 'Atanazarova✨'
ism_sharif = f"{ism} {familya}"
print(ism_sharif.lower())
# title metodi sozni birinchi harfini ulloytiradi
ism_sharif = 'james bond'
print(ism_sharif.title())
# capitalize() esa faqatgina eng birinchi so'zning
#  birinchi harfini katta bilan yozadi.
ism_sharif = 'james bond'
print(ism_sharif.capitalize())
# lstrip() — matn boshidagi bo'shliqni,
# rstrip() – matn oxiridagi bo'shliqni,
# strip() — matn boshi va oxiridagi bo'shliqlarni olib tashlaydi
meva = "     olma     "
print("Men " + meva.lstrip() + " yaxshi ko'raman")
print("Men " + meva.rstrip() + " yaxshi ko'raman")
print("Men " + meva.strip() + " yaxshi ko'raman")
print("Men " + meva + " yaxshi ko'raman")
# ism = input("Ismingiz nima?")
# print("Assalom alaykum, " + ism)
# INTEGERS — BUTUN SONLAR
a = 20 
b = -30 
c = a + b
print(c)
# FLOATS — O'NLIK SONLAR
pi = 3.14159
radius = 10  
diametr = 2*radius
print("Aylana uzunligi ", pi*diametr, " ga teng.")
ism = 'Mahliyo'
yosh = 14
xabar = ism + ' ' + str(yosh) + ' yoshda'
print(xabar)
# t_yil = int(input("Tug'ilgan yilingizni kiriting: "))
# yosh = 2026 - t_yil
# print("Siz " + str(yosh) + " yoshda ekansiz")
# sort metodi royxatni tartiblaydi
cars = ['bmw','mercedes benz', 'volvo', 'general motors', 'tesla', 'audi']
cars.sort(reverse=True)
print(cars)
# reverse royxatni aylantiradi
fruits = ['pear','banana','apple','watermelon','lemon']
fruits.reverse()
print(fruits)
# tuples o'zgarmas ro'yxat tuzish
# for sikli
# mehmonlar = ['Ali','Vali','Hasan', 'Husan','Olim']
# for mehmon in mehmonlar:
#     print(f"Hurmatli {mehmon}, sizni 20 Dekabr kuni nahorga oshga taklif qilamiz")
#     print("Hurmat bilan, Palonchiyevlar oilasi")
# 9-darsni amaliyoti
ismlar = ['Ali', 'Vali', 'olim']
for ism in ismlar:
    print(f"Assalomu alaykum, {ism}. sahifamizga xush kelibsiz!")
print(f"Kod {len(ismlar)} marta takrorlandi")
# kinolar = []
# print("5 ta sevimli kinoingiz qaysilar?")
# for k in range(5):
#     kinolar.append(input(f"{k+1}-kino:"))
# print(kinolar)    
# n_people = int(input("Bugun necha kishi bn suhbat qildingiz?>>>"))
# ismlar = []
# for n in range(n_people):
#     ismlar.append(input(f"{n+1}-suhbat qilgan odamingiz kim edi: "))
# print(ismlar)
# qiymatlarni teng emasligini tekshirish
ism = input('Ismingiz nima?\n>>>') # Foydalanuvchi ismini so'raymiz
if ism.lower() != 'ali': # Agar ism Aliga teng bo'lmasa ...
    print(f"Uzr, {ism.title()} biz Alini kutayapmiz.") # quyidagi xabar chiqadi
else:
    print("Salom, Ali")

javob = float(input("12x6 nechiga teng?>>>"))
if javob!=72:
    print("Javob xato!")