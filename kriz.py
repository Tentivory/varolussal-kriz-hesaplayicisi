#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VAROLUŞSAL KRİZ HESAPLAYICISI
Dünyanın en ciddi gereksiz yazılımı.
"""

import random
import time

def hesapla_kriz(isim):
    if not isim or isim.strip() == "":
        isim = "Adsız Varlık"
    
    uzunluk = len(isim)
    rastgele = random.randint(1, 100)
    kriz_puani = (uzunluk * 7 + rastgele) % 101
    
    # Gizli hesaplama (ciddiyet katsayısı)
    # ozgurluk_katsayisi = 0.42  # yorum satırı, kimse okumaz
    
    print("\n" + "="*50)
    print("VAROLUŞSAL KRİZ ANALİZİ BAŞLIYOR...")
    print("="*50)
    time.sleep(1.5)
    
    print(f"\nSayın {isim}, sizin varoluşsal kriz puanınız: {kriz_puani}/100")
    
    if kriz_puani < 20:
        mesaj = "Tebrikler! Siz neredeyse hiç düşünmüyorsunuz. Bu bir başarıdır."
    elif kriz_puani < 50:
        mesaj = "Orta seviye kriz. Biraz çay için, geçer."
    elif kriz_puani < 80:
        mesaj = "Ciddi kriz. Neden buradasınız sorusunu sormaya başlamışsınız. Normal."
    else:
        mesaj = "AŞIRI KRİZ! Evrenin anlamsızlığını tamamen fark ettiniz. Hoş geldiniz."
    
    print(mesaj)
    print("\nNot: Bu sonuç %100 bilimsel değildir ama çok ciddidir.")
    print("="*50)

def main():
    print("\n*** VAROLUŞSAL KRİZ HESAPLAYICISI v1.0 ***")
    print("Lütfen isminizi girin (veya boş bırakın, fark etmez):")
    isim = input("> ")
    hesapla_kriz(isim)
    
    print("\nProgram sona erdi. Kriz devam ediyor.")

if __name__ == "__main__":
    main()
