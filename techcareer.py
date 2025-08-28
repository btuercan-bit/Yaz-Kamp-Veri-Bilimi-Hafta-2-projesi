# ## 1. Kullanıcıdan adını, yaşını ve boyunu (float) input() ile alınız. Bu bilgileri uygun veri tiplerinde değişkenlerde saklayınız ve
# # ekrana anlamlı bir şekilde
# # yazdırınız.


ad=input( " Adınızı yazınız . ")
print(ad)

yaş=int(input(" Yaşınızı Giriniz : "))
print(yaş)

boy=int(input(" boyunuzu giriniz "))
print(boy)

ad1=input(" Adınızı yazınız: ")
print(f" Adım {ad1}'dur ")

boy1=int(input(" lütfen boyunuzu yazınız: "))
print(f" Boyum {boy1} cm'dir. ")

yaş1=int(input(" Lütfen yaşınızı giriniz : "))
print(f" Yaşım {yaş1}'dir. ")

##2. Bir öğrencinin notlarını (Matematik, Fizik, Kimya) int tipinde değişkenlere atayın.
##Ortalamasını float tipinde hesaplayıp ekrana yazdırınız.

matematik=79
fizik=44
kimya=23

def ortalamaları (matematik,fizik,kimya):
    toplam=matematik + fizik + kimya
    ortalama= toplam/3
    return ortalama

print(ortalamaları(matematik,fizik,kimya))

##3. Bir string değişkeni tanımlayın. Bu stringin ilk ve son karakterini, uzunluğunu ve ters çevrilmiş halini ekrana yazdırınız.

cümle="Yaz Kampı: Veri Bilimine Giriş'in 2. sınıfı"
print(cümle)
print(cümle[0])
print(cümle[-1])
print((len(cümle)))
ters_cümle=cümle[::-1]
print(ters_cümle)

##4. Kullanıcıdan iki sayı alınız. Bu sayılar üzerinde toplama, çıkarma, çarpma, bölme ve mod işlemleri yapınız.

x=int(input(" Sayı giriniz : "))
y=int(input(" Sayı Giriniz : "))
print(y+x)
print(y-x)
print(y*x)
print(y/x)
print(y%x)

##5. Bir öğrencinin ortalaması 50’den büyükse 'Geçti', değilse 'Kaldı' çıktısını veren bir program yazınız. (Karşılaştırma ve mantıksal operatörler kullanılacak.)

öğrenci_notu=int(input( " Lütfen notunuzu yazınız : " ))
print(öğrenci_notu)

if (öğrenci_notu>=50):
    print(" Tebrikler Geçtiniz. ")
else:
    print(" Maalesef Kaldınız ")

##6. Kullanıcıdan yaşını alınız. Eğer yaş 18’den büyükse 'Ehliyet alabilirsiniz', değilse 'Ehliyet alamazsınız' çıktısı veriniz.

yaş2=int(input(" Lütfen Yaşınızı Yazınız. "))
if (yaş2>=18):
    print(" Tebrikler Ehliyet Alabilecek Yaşa Geldiniz!!!!")
else:
    print(" Maalesef Yaşınız Daha Küçük beklemeniz Lazım ")
print(yaş2)

#7. Bir ürünün fiyatını (float) ve indirim oranını (yüzde) alınız. İndirimli fiyatı hesaplayıp ekrana yazdırınız.

ürün_fiyatı=float(input(" Lütfen fiyatını giriniz. "))

def indirim(ürün_fiyatı):
    indirim_oranı=0.10
    indirim_miktarı=ürün_fiyatı * indirim_oranı
    yeni_fiyat=ürün_fiyatı-indirim_miktarı
    return yeni_fiyat

print(indirim(ürün_fiyatı))

##8. True ve False değerlerini içeren değişkenlerle mantıksal operatörleri (and, or, not) uygulayarak örnekler yapınız ve sonuçlarını ekrana yazdırınız.
print(1==4 or 5==2)
print(1==1 or 5==2)
print(1==1 and 2==2)
print(1==1 and 2==5)

##9. Küçük bir alışveriş sepeti uygulaması yapınız:
# - Kullanıcıdan 3 ürünün fiyatını alınız.
# - Toplam fiyatı hesaplayınız. -
# Eğer toplam fiyat 200 TL’den fazlaysa %10 indirim uygulayınız.
# - Son fiyatı ekrana yazdırınız

sebze=float(input(" Sebzenin Fiyatını giriniz: "))
meyve=float(input(" Meyve Fiyatını giriniz: "))
süt_ve_süt_ürünleri=float(input(" süt_ve_süt_ürünlerinin Fiyatı giriniz: "))

def fiyat(sebze,meyve,süt_ve_süt_ürünleri):
    toplama=sebze + meyve + süt_ve_süt_ürünleri
    return toplama
if fiyat(sebze,meyve,süt_ve_süt_ürünleri)>200:
    indirim=fiyat(sebze,meyve,süt_ve_süt_ürünleri)*0.10
    yeni_fiyat=fiyat(sebze,meyve,süt_ve_süt_ürünleri)-indirim
    print(f" Tebrikler indirim kazandınız.Yeni fiyat tutarı budur: {yeni_fiyat}")
else:
    print(f" Toplam Tutar Bu kadardır : {fiyat(sebze,meyve,süt_ve_süt_ürünleri)} ")


##10. Kullanıcıdan doğum yılını alınız.
##Bu yıl ile güncel yılı kullanarak yaşını hesaplayınız.
##Yaşına göre şu mesajlardan birini veriniz: - 0-12: 'Çocuksunuz' - 13-17: 'Ergensiniz' -

yaş2=int(input(" Lütfen Doğum Yılınızı Giriniz : "))

def yaş_hesaplama(yaş2):
    yaş_bulma=2025-yaş2
    return yaş_bulma

yaş3=yaş_hesaplama(yaş2)

if (yaş3>17):
    print(" Yetişkinsiniz")
elif (13<yaş3<17):
    print(" Ergensiniz")
else:
    print(" Çouksunuz")









































































