# 24100011025 Simay Pense
# Üniversite Kulüp Üyelik ve Etkinlik Takip Otomasyonu

uyeler = []

def dosya_oku():
    try:
        f = open("24100011025.txt", "r")
        satirlar = f.readlines()
        for satir in satirlar:
            parcala = satir.strip().split(",")
            ogrenci_no = parcala[0]
            ad = parcala[1]
            bolum = parcala[2]
            kulup = parcala[3]
            etkinlik_str = parcala[4]
            etkinlik_listesi = []
            etkinlik = ""
            for karakter in etkinlik_str:
                if karakter == "|":
                    if etkinlik not in etkinlik_listesi:
                        etkinlik_listesi.append(etkinlik)
                    etkinlik = ""
                else:
                    etkinlik += karakter
            if etkinlik != "" and etkinlik not in etkinlik_listesi:
                etkinlik_listesi.append(etkinlik)

            uyeler.append([ogrenci_no, ad, bolum, kulup, etkinlik_listesi])
        f.close()
    except:
        print("Dosya okuma hatası.")


def dosya_yaz():
    try:
        f = open("24100011025.txt", "w")
        for u in uyeler:
            satir = u[0] + "," + u[1] + "," + u[2] + "," + u[3] + ","
            for i in range(len(u[4])):
                satir += u[4][i]
                if i != len(u[4]) - 1:
                    satir += "|"
            f.write(satir + "\n")
        f.close()
    except:
        print("Dosya yazma hatası.")


def uye_ekle():
    no = input("Öğrenci numarası: ")
    for u in uyeler:
        if u[0] == no:
            print("Bu numarayla kayıtlı üye var.")
            return
    ad = input("Ad Soyad: ")
    bolum = input("Bölüm: ")
    kulup = input("Kulüp: ")
    uyeler.append([no, ad, bolum, kulup, []])
    dosya_yaz()
    print("Üye eklendi.")


def uye_sil():
    no = input("Silinecek öğrenci numarası: ")
    for i in range(len(uyeler)):
        if uyeler[i][0] == no:
            del uyeler[i]
            dosya_yaz()
            print("Üye silindi.")
            return
    print("Üye bulunamadı.")


def uye_guncelle():
    no = input("Güncellenecek öğrenci numarası: ")
    for u in uyeler:
        if u[0] == no:
            u[1] = input("Yeni Ad Soyad: ")
            u[2] = input("Yeni Bölüm: ")
            u[3] = input("Yeni Kulüp: ")
            dosya_yaz()
            print("Güncelleme tamamlandı.")
            return
    print("Üye bulunamadı.")


def uye_ara():
    ad = input("Aranacak ad (tam girin): ")
    bulundu = False
    for u in uyeler:
        if u[1] == ad:
            print("Numara:", u[0], "| Bölüm:", u[2], "| Kulüp:", u[3])
            bulundu = True
    if not bulundu:
        print("Üye bulunamadı.")


def etkinlik_ekle():
    no = input("Etkinlik eklenecek öğrenci no: ")
    for u in uyeler:
        if u[0] == no:
            yeni = input("Etkinlik adı: ")
            tekrar = False
            for etkinlik in u[4]:
                if etkinlik == yeni:
                    tekrar = True
                    break
            if tekrar:
                print("Etkinlik zaten eklenmiş.")
                return
            u[4].append(yeni)
            dosya_yaz()
            print("Etkinlik eklendi.")
            return
    print("Üye bulunamadı.")


def etkinlik_raporu():
    kulup_adi = input("Rapor alınacak kulüp: ")
    def raporla():
        for u in uyeler:
            if u[3] == kulup_adi:
                print(u[1], "→", len(u[4]), "etkinlik")
    raporla()


def aktif_uyeler():
    print("Aktif üyeler (3+ etkinlik):")
    for u in uyeler:
        sayac = 0
        for _ in u[4]:
            sayac += 1
        if sayac >= 3:
            print(u[1], "-", u[0])

def menu():
    dosya_oku()
    while True:
        print("""
==== KULÜP OTOMASYONU ====
1. Üye Ekle
2. Üye Sil
3. Üye Güncelle
4. Üye Ara
5. Etkinlik Ekle
6. Etkinlik Katılım Raporu
7. Aktif Üyeleri Listele
8. Çıkış
""")
        secim = input("Seçiminiz: ")
        if secim == "1":
            uye_ekle()
        elif secim == "2":
            uye_sil()
        elif secim == "3":
            uye_guncelle()
        elif secim == "4":
            uye_ara()
        elif secim == "5":
            etkinlik_ekle()
        elif secim == "6":
            etkinlik_raporu()
        elif secim == "7":
            aktif_uyeler()
        elif secim == "8":
            print("Çıkılıyor...")
            break
        else:
            print("Geçersiz giriş.")
menu()