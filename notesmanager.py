# -*- coding: utf-8 -*-

import datetime

notlar = []

# ---------------- DOSYA ----------------
def kaydet():
    with open("notlar.txt", "w", encoding="utf-8") as f:
        for n in notlar:
            f.write(f"{n['tarih']}|{n['kategori']}|{n['icerik']}\n")

def yukle():
    global notlar
    try:
        with open("notlar.txt", "r", encoding="utf-8") as f:
            for line in f:
                tarih, kategori, icerik = line.strip().split("|")
                notlar.append({
                    "tarih": tarih,
                    "kategori": kategori,
                    "icerik": icerik
                })
    except:
        pass

# ---------------- MENU ----------------
def menu():
    print("\n--- NOT SISTEMI ---")
    print("1- Not ekle")
    print("2- Notlari listele")
    print("3- Not sil")
    print("4- Not ara")
    print("5- Not duzenle")
    print("6- Cikis")

# ---------------- FONKSIYONLAR ----------------
def not_ekle():
    icerik = input("Not gir: ")
    kategori = input("Kategori (okul/is/kisisel): ")
    tarih = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    notlar.append({
        "tarih": tarih,
        "kategori": kategori,
        "icerik": icerik
    })

    print("Not eklendi!")

def not_listele():
    if not notlar:
        print("Hic not yok.")
        return

    for i, n in enumerate(notlar, 1):
        print(f"{i}- [{n['tarih']}] ({n['kategori']}) {n['icerik']}")

def not_sil():
    not_listele()
    try:
        index = int(input("Silinecek numara: "))
        if 1 <= index <= len(notlar):
            silinen = notlar.pop(index - 1)
            print("Silindi:", silinen["icerik"])
        else:
            print("Gecersiz numara!")
    except:
        print("Hata!")

def not_ara():
    kelime = input("Aranacak kelime: ")
    bulunan = [n for n in notlar if kelime.lower() in n["icerik"].lower()]

    if bulunan:
        for n in bulunan:
            print(f"[{n['tarih']}] ({n['kategori']}) {n['icerik']}")
    else:
        print("Bulunamadi.")

def not_duzenle():
    not_listele()
    try:
        index = int(input("Duzenlenecek numara: "))
        if 1 <= index <= len(notlar):
            yeni = input("Yeni not: ")
            notlar[index - 1]["icerik"] = yeni
            print("Guncellendi!")
        else:
            print("Gecersiz numara!")
    except:
        print("Hata!")

# ---------------- MAIN ----------------
yukle()

while True:
    menu()
    secim = input("Secimin: ")

    if secim == "1":
        not_ekle()
    elif secim == "2":
        not_listele()
    elif secim == "3":
        not_sil()
    elif secim == "4":
        not_ara()
    elif secim == "5":
        not_duzenle()
    elif secim == "6":
        kaydet()
        print("Kaydedildi, cikiliyor...")
        break
    else:
        print("Gecersiz secim!")