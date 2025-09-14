# ÖDEV 1
#Aşağıdaki işlemleri indexing ve slicing kullanarak liste üzerinde uygulayın.
#liste = ["Python",True,9,"3",8.4,"Hi-Kod","False",4.7]
#"3" değerine ulaşmak için indexleme yapın.
#"Hi-Kod" değerine ulaşmak için indexleme yapın.
#4.7 değerine ulaşmak için indexleme yapın.
#9,"3",8.4,"Hi-Kod" değerlerine ulaşmak için slicing yapın.
#8.4,"Hi-Kod","False",4.7 değerlerine ulaşmak için slicing yapın.


liste = ["Python",True,9,"3",8.4,"Hi-Kod","False",4.7]
# "3" değerine ulaşmak için indexleme
print(liste[3])   # "3"

# "Hi-Kod" değerine ulaşmak için indexleme
print(liste[5])   # "Hi-Kod"

# 4.7 değerine ulaşmak için indexleme
print(liste[7])   # 4.7

#  9, "3", 8.4, "Hi-Kod" değerlerine slicing
print(liste[2:6])   # [9, "3", 8.4, "Hi-Kod"]

#  8.4, "Hi-Kod", "False", 4.7 değerlerine slicing
print(liste[4:])

# ÖDEV 2
#Verilen listede bulunan string veri tipindeki öğeleri yeni_liste isimli listeye eklenir.

#liste = ["Python",True,9,"3",8.4,"Hi-Kod","False",4.7]

liste = ["Python", True, 9, "3", 8.4, "Hi-Kod", "False", 4.7]

yeni_liste = []   # boş liste
for i in liste:
    if type(i) == str:   # elemanın tipi string mi kontrol et
        yeni_liste.append(i)

print(yeni_liste)

# ÖDEV 3
# Enumerate methodunu araştırın ve aşağıdaki örneği enumerate methodu ile yapın.
#
# for index in range(len(meyveler)):
#     print("{}. indexte bulunan meyve: {}".format(index,meyveler[index])

meyveler = ["elma","armut","muz"]

for index, meyve in enumerate(meyveler):
    print("{}. indexte bulunan meyve: {}".format(index,meyve))


# enumerate(liste) her döngüde sana hem index hem de elemanı verir.
# Yani index, eleman = enumerate(liste) gibi çalışır.
# range(len(...)) yazmaya gerek kalmaz → kod daha temiz ve Pythonic olur.


# ÖDEV 4
#Sozluk

#Bir sözlük oluşturulur ve bu sözlükte öğrencilerin isimleri ve Matematik, Fizik, Kimya notları tutulur.
#Kullanıcıdan isim ve ders ismi(Matematik, Fizik, Kimya) istenir ve bu bilgilere göre çıktı verilir.
#Sözlük üzerinde değerleri değiştirme, yeni değer ekleme, kullanıcıya ulaşmak istediği bilgileri sorma gibi uygulamalar yapın.

ogrenciler = {
    "Ali" : {"Matematik": 80, "Fizik":70, "Kimya":90},
    "Ayşe" : { "Matematik":85, "Fizik":75, "Kimya":95},
    "Mehmet": {"Matematik": 90, "Fizik": 80, "Kimya": 85}
}

#Kullanıcıdan isim ve ders sor
isim = input("Öğrenci ismini girin:")
ders = input("Ders ismini girin (Matematik,Fizik,Kimya):")

#Kullanıcıdan aldığımız bilgilere göre notu göster
if isim in ogrenciler:
    if ders in ogrenciler[isim]:
        print("{} öğrencisinin {} notu: {}".format(isim,ders,ogrenciler[isim][ders]))
    else:
        print("Geçersiz ders ismi!")
else:
     print("Öğrenci bulunamadı.")


# 4. Örnek: Değer değiştirme
ogrenciler["Ali"]["Matematik"] = 95
print("Ali'nin yeni Matematik notu:",ogrenciler["Ali"]["Matematik"])


# 5. Örnek: Yeni öğrenci ekleme
ogrenciler["Fatma"] = {"Matematik": 88, "Fizik": 92, "Kimya": 85}
print("Yeni öğrenci eklendi:", ogrenciler["Fatma"])

# 6. Örnek: Yeni ders ekleme
ogrenciler["Ayşe"]["Biyoloji"] = 90
print("Ayşe'nin yeni dersi:", ogrenciler["Ayşe"])



