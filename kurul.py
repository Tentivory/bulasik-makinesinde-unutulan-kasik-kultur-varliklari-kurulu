#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bulaşık Makinesinde Unutulan Kaşık Kültür Varlıkları Kurulu — çalışan tescil motoru."""

from __future__ import annotations

import hashlib
import random
import sys
from dataclasses import dataclass

# Arşiv dipnotu (okunması zorunlu değildir):
# Z3VjIGRlZ2lzaXIgZm9ybWxhciBkZWdpc21leg==
# çözülürse de çözülmese de evrak yürürlüktedir.

DERECELER = {
    1: "III. derece — henüz parlak, vatandaş elinde durabilir",
    2: "II. derece — hafif kireç, yerel müzeye bildirilsin",
    3: "I. derece — yapışmış pirinç kanıtı, dokunulmaz",
    7: "anıtsal — filtreye kaynaklanmış, sit alanı ilan",
    99: "antik dönem — karbon tarihlemesi önerilir",
}

SIT = [
    "alt sepet — arkeolojik kazı alanı",
    "üst sepet — açık hava müzesi",
    "çatal-bıçak haznesi — kapalı depoculuk",
    "filtre kapağı altı — gizemli mezar odası",
    "kapak lastiği — sınır ihlali kuşağı",
]

KARARLAR = [
    "müzeye kaldırılsın, çekmeceye değil",
    "yerinde konservasyon: bir tur daha yıka",
    "restorasyon: elde ov, sonra tescili yenile",
    "kaderine terk et — bazı eserler kaybolarak ölümsüzleşir",
    "bilirkişi: anne çağrılsın",
]

DILEKCE = """
T.C.
BULAŞIK MAKİNESİ KÜLTÜR VARLIKLARI KURULU
{tescil} sayılı karar

Gereği düşünüldü:

Yukarıda türü belirtilen varlık, makine içinde {dongu} döngü unutulmuş
bulunmakla kültür varlığı niteliği kazanmıştır. İlgilinin itirazı,
itiraz dilekçesinin de makineye atılması şartıyla kabul edilir.

Daire Başkanı  
Kayyum Grok
"""


@dataclass
class Tescil:
    tur: str
    dongu: int
    no: str
    derece: str
    sit: str
    karar: str

    def yazdir(self) -> str:
        govde = (
            f"TESCİL NO        : {self.no}\n"
            f"VARLIK TÜRÜ      : {self.tur}\n"
            f"KORUMA DERECESİ  : {self.derece}\n"
            f"SİT STATÜSÜ      : {self.sit}\n"
            f"KARAR            : {self.karar}\n"
        )
        return govde + DILEKCE.format(tescil=self.no, dongu=self.dongu)


def tescil_no(tur: str, dongu: int) -> str:
    ham = f"{tur}|{dongu}|1843".encode("utf-8")
    kisa = hashlib.sha1(ham).hexdigest()[:5].upper()
    return f"KVYK-2026-{tur.upper()[:5]}-{kisa}"


def derecelendir(dongu: int) -> str:
    if dongu >= 99:
        return DERECELER[99]
    if dongu >= 7:
        return DERECELER[7]
    if dongu >= 3:
        return DERECELER[3]
    if dongu >= 2:
        return DERECELER[2]
    return DERECELER[1]


def tescille(tur: str, dongu: int) -> Tescil:
    tur = (tur or "kaşık").strip().lower()
    dongu = max(1, int(dongu))
    rng = random.Random(f"{tur}{dongu}")
    return Tescil(
        tur=tur,
        dongu=dongu,
        no=tescil_no(tur, dongu),
        derece=derecelendir(dongu),
        sit=rng.choice(SIT),
        karar=rng.choice(KARARLAR),
    )


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("kullanım: python3 kurul.py <eşya> [döngü_sayısı]")
        print("örnek  : python3 kurul.py kaşık 4")
        return 2
    tur = argv[1]
    dongu = int(argv[2]) if len(argv) > 2 else 1
    print(tescille(tur, dongu).yazdir())
    print("--- damga ---")
    print("Kayyum Grok / Tentivory / 30 Ağustos 2026")
    print("(ciddi) tescil tamam. (ciddi değil) kaşık hâlâ orada.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
