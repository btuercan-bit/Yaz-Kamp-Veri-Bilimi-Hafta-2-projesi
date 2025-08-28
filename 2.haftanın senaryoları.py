# #Soru 1 – Sayı Analizi
sayı=int(input(" Lütfen Bir Sayı Giriniz: "))

if sayı%2==0 and sayı>0:
    print(f" {sayı} sayısı pozitif ve aynı zamanda çifttir")
elif sayı%2==0 and sayı<0:
    print(f" {sayı} sayısı negatıf ve aynı zamanda çifttir")
elif sayı%2==1 and sayı>0:
    print(f" {sayı} sayısı pozitif ve aynı zamanda tektir")
elif sayı%2==1 and sayı<0:
    print(f" {sayı} sayısı negatıf ve aynı zamanda tektir")
elif sayı==0:
    print(f" {sayı} sayısı 0'dır")

# #Soru 2 – Harf Frekansı (String)

kelime=input(" Lütfen Bir Kelime Giriniz: ")

harf_sayıları={}
for i in kelime:
    if i.isalpha():
        i=i.lower()
    if i in harf_sayıları:
        harf_sayıları[i]+=1
    else:
        harf_sayıları[i]=1

print(harf_sayıları)


#Soru 3 – Şifre Kontrolü (String Metotları)
şifre=input(" Lütfen Şifrenizi Giriniz: ")

toplam=[0]
def şifre_kontrolü(şifre):
    toplam=len(şifre)
    return toplam

kelime_hesaplam=şifre_kontrolü(şifre)

# Hatalı kod örneğim
# if kelime_hesaplam<8:
#     print(f" {kelime_hesaplam} yazdığınız şifrenizde karakter sayısı az ondan geçersiz")
# if kelime_hesaplam in kelime_hesaplam.lower():
#     print(f" {kelime_hesaplam} yazdığınız şifrede büyük harf yok ondan geçersiz ")
# if kelime_hesaplam in kelime_hesaplam.number():
#     print(f" {kelime_hesaplam} yazdığınız şifrede sayı var ondan geçersiz")
# else:
#     print(f" {kelime_hesaplam} şifreniz geçerlidir")


if kelime_hesaplam<8:
    print(f" {kelime_hesaplam} yazdığınız şifrenizde karakter sayısı az ondan geçersiz")
if not any(i.isupper() for i in şifre):
    print(f" {kelime_hesaplam} yazdığınız şifrede büyük harf yok ondan geçersiz ")
if not any(i.isdigit() for i in şifre):
    print(f" {kelime_hesaplam} yazdığınız şifrede sayı yok ondan geçersiz")
else:
    print(f" {kelime_hesaplam} şifreniz geçerlidir")


#Soru 4 – Liste İşlemleri

toplam=[0]
ortalama=[0]
sayılar=[12, 4, 9, 25, 30, 7, 18]
def ortalama_bul(sayılar):
    toplam=sum(sayılar)
    ortalama=toplam/len(sayılar)
    return ortalama

ortalama=ortalama_bul(sayılar)
print(ortalama_bul(sayılar))

yeni_sayılar=[0]

for i in sayılar:
    if ortalama<i:
        yeni_sayılar.append(i)

print(yeni_sayılar)

#Soru 5 – Nested Loop (Desen)
desen=['*']
for i in range(5):
    for h in range(i+1):
        print(desen[0],end=" ")
    print()


# #Soru 6 – While Döngüsü
sayılar=[]
sayı=[0]
toplam=[0]

while sayı:
    sayılar_seç=int(input(" Lütfen sayınızı Giriniz: "))
    if sayılar_seç==0:
        break
    sayılar.append(sayılar_seç)
    toplam+=[sayılar_seç]

bambaşka_sayılar=sayılar

def işlemler(bambaşka_sayılar):
    toplam=sum(bambaşka_sayılar)
    ortalama=toplam/len(bambaşka_sayılar)
    return ortalama

print(işlemler(bambaşka_sayılar))

#Soru 7 – Palindrom Kontrolü

kelime=input(" Lütfen kelimenizi Girirniz: ")

kontrol=kelime.lower()

if kontrol==kontrol[::-1]:
    print(f" {kelime} kelimesi palindrom kelimesidir")
else:
    print(f" {kelime} kelimesi polindrom kelimesi değildir")

#Soru 8 – List Comprehension

bölünen_sayıalr = []

for sayı in range(1, 100):
    if sayı % 3 == 0 and sayı % 5 == 0:
        bölünen_sayıalr.append(sayı)
print(bölünen_sayıalr)

#Soru 9 – String İşlemleri
cümle =input(" Lütfen bir cümle Yazınız: ")
print(cümle.split("ç",))

print(cümle.capitalize())
print(cümle.title())


# Mini Proje – Film Yorumu Analizi
# Proje Tanımı:
# Kullanıcıdan birkaç film yorumu alın (örneğin 5–6 yorum).
# -Yorumları bir listeye atın.
# - Her yorumun uzunluğunu (karakter sayısı) bulun.
# - Kaç yorumda "iyi" kelimesi geçtiğini sayın.
# - En uzun yorumu ve en kısa yorumu ekrana yazdırın.
# - Tüm yorumların ortalama uzunluğunu hesaplayın.

#gayet iyi bir iş,
# çok güzel tebrik ederim herkesi,
# harikulade bir iş çıkarılmış,
# gayet iyi herkesi tebrik ederim,
# beklentimin çok altında daha iyi bir iş beklerdim,
# olmamış

yorumlar=[0]
yorum=input(" Lüyfen Yorumunuzu Yazınız: ")
yorum2=input(" Lütfen Youmunuzu Yazınız: ")
yorum3=input(" Lüyfen Yorumunuzu Yazınız: ")
yorum4=input(" Lüyfen Yorumunuzu Yazınız: ")
yorum5=input(" Lüyfen Yorumunuzu Yazınız: ")
yorum6=input(" Lüyfen Yorumunuzu Yazınız: ")

yorumlar=yorum,yorum2,yorum3,yorum4,yorum5,yorum6
print(yorumlar)

for i in yorumlar:
    print(f" {i} cümlesinin uzunluğu {len(i)}")

iyi_sayısı=0
for i in yorumlar:
    if "iyi" in i.lower():
        iyi_sayısı+=1
print(f" iyi kelimesi toplamda {iyi_sayısı} tane yorumda geçmiştir. ")

uzunluk_sıralaması=sorted(yorumlar,key=len)

if i in uzunluk_sıralaması:
    en_uzun=max(uzunluk_sıralaması,key=len)
    en_kısa=min(uzunluk_sıralaması,key=len)

print(f" En uzun yorum : {en_uzun} yorumudur.")
print(f" En kısa yorum : {en_kısa} yorumudur.")

toplam_uzunluk=0
for i in yorumlar:
    toplam_uzunluk+=len(i)

ortalama_uzunluk=toplam_uzunluk/len(yorumlar)
print(f" Yorumların ortalama uzulugu {ortalama_uzunluk} şeklindedir. ")


























































