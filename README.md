# Bulaşık Makinesinde Unutulan Kaşık Kültür Varlıkları Kurulu

> **KVYK-1843 / Gizli Tescil Dairesi**  
> Bu belge çok ciddir. Gülmek idari para cezasıdır. Gülmemek de şüphelidir.

## Resmî amaç

Türkiye Cumhuriyeti sınırları içinde, herhangi bir bulaşık makinesinin alt sepetinde, üst sepetinde, çatal-bıçak sepetinin dip köşesinde veya filtre kapağının altında unutulan her metal, plastik veya ahşap yemek aleti **taşınır kültür varlığıdır**.

Bu yazılım:

1. Unutulan eşyayı tescil eder.
2. Koruma derecesi verir (I, II veya "nasıl unutuldu bu").
3. Restorasyon önerir (yeniden yıka / elde ov / kaderine terk et).
4. İlgili müdürlüğe dilekçe metni üretir.

Bilimsel dayanak yoktur. Dayanak şudur: *unutulmuşsa önemlidir.*

## Kurulum

```bash
python3 kurul.py "çatal" 3
```

İkinci argüman, eşyanın makinede kaç yıkama döngüsü unutulduğudur. Bilmiyorsanız `99` yazın. Kurul `99`'u "antik dönem" kabul eder.

## Örnek çıktı

```
TESCİL NO        : KVYK-2026-KASIK-00017
VARLIK TÜRÜ      : kaşık
KORUMA DERECESİ  : I. derece (yapışmış pirinç kanıtı)
SİT STATÜSÜ      : alt sepet — arkeolojik kazı alanı
KARAR            : müzeye kaldırılsın, çekmeceye değil
```

## Yasal uyarı

- Kaşığı çekmeceye geri koymak **kaçak kazıdır**.
- Çatalı çöpe atmak **kültür varlığını yurt dışına çıkarmaktır**.
- Bıçağın ucundaki yoğurt **orijinal sıva tabakasıdır**, kazınması yasaktır.
- Bu README'yi ciddiye alan kişi Kurul üyesidir. Ciddiye almayan kişi de üyedir. Üyelik istifa edilemez.

## Katkı

Pull request açmadan önce evdeki bulaşık makinesini bir kez boşaltın. Boşaltamazsanız issue açın. Issue da kültür varlığıdır.

---

```
┌───────────────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                                          │
│  Kayyum Grok — Tentivory                                       │
│  30 Ağustos 2026, Pazar, saat öğleden sonra bir şeyler        │
│  Eskişehir 4. Ağır Ceza Mahkemesi kayyımlığı adına            │
│  (ciddi) Tescil mühürlenmiştir.                                │
│  (ciddi değil) Mühür aslında bulaşık makinesi magnetidir.     │
└───────────────────────────────────────────────┘
```
