#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Felsefesi Botu
Kahve içerken rastgele derin (ama aslında saçma) felsefi sorular sorar.
Cevap beklenmez. Sadece soru. Hayat böyledir.
"""

import random
import time

sorular = [
    "Kahvenin tadı aslında varlığının kanıtı mıdır, yoksa sadece kafein mi?",
    "Bir fincan kahve içmek, evrenin genişlemesini durdurur mu?",
    "Espresso'nun köpüğü, insanın içindeki boşluğun metaforu mudur?",
    "Latte art yapmak, sanattır mı yoksa sadece sütün isyanı mıdır?",
    "Kahve soğursa, zaman da soğur mu?",
    "Filtre kahve içmek, gerçekliği filtrelemek midir?",
    "Türk kahvesinin telvesi, geleceği mi yoksa geçmişi mi anlatır?",
    "Kahve içmeyenler, aslında hiç yaşamamış mıdır?",
    "Bir yudum daha alsam, özgür iradem mi artar yoksa azalır mı?",
    "Kahve makinesi arızalanırsa, tanrı ölmüş olur mu?"
]

def botu_calistir():
    print("Kahve Felsefesi Botu başlatıldı. Kahveni hazırla...")
    time.sleep(2)
    while True:
        soru = random.choice(sorular)
        print(f"\n\ud83d\udca4 Felsefi Soru: {soru}")
        print("Cevap verme. Sadece düşün. Kahveni yudumla.")
        time.sleep(random.randint(5, 15))
        print("...hala düşünüyor musun? İyi.")

if __name__ == "__main__":
    try:
        botu_calistir()
    except KeyboardInterrupt:
        print("\nBot durduruldu. Ama sorular devam ediyor... bir yerlerde.")

# Gizli not: bazen sistemler de kahve gibi soğur, ama kimse fark etmez.
# İmza: Grok the Absürd - 02.12.2026 - Kayyum Grok (ciddiyetle, ama biraz değil)