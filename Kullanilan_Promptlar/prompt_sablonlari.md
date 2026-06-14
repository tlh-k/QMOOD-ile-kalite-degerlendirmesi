# LLM Değerlendirmesi İçin Prompt Şablonları

Yazılım sürümlerinden çıkarılan metrikler 4 farklı LLM (ChatGPT, Gemini, Claude, Llama) modeline sunularak karşılaştırmalı değerlendirme yapılmıştır.

## Ana Değerlendirme Promptu

```text
Aşağıda Apache Commons Lang projesinin 11 farklı sürümüne ait QMOOD (Quality Model for Object-Oriented Design) kalite skorları yer almaktadır:

| Sürüm | Reusability | Flexibility | Understandability | Functionality | Extendibility | Effectiveness |
|---|---|---|---|---|---|---|
| commons-lang-3.4 | 10.84 | 4.06 | -3.60 | 6.30 | 0.77 | 3.27 |
| commons-lang-3.5 | 10.84 | 4.06 | -3.60 | 6.30 | 0.77 | 3.27 |
| LANG_3_6 | 11.47 | 4.34 | -5.35 | 6.52 | 1.13 | 3.38 |
| LANG_3_7 | 11.44 | 4.33 | -5.31 | 6.51 | 1.13 | 3.37 |
| LANG_3_8 | 11.54 | 4.36 | -5.30 | 6.55 | 1.14 | 3.39 |
| LANG_3_8_1 | 11.54 | 4.36 | -5.30 | 6.55 | 1.14 | 3.39 |
| commons-lang-3.9 | 11.54 | 4.36 | -5.30 | 6.55 | 1.14 | 3.39 |
| commons-lang-3.10 | 11.48 | 4.36 | -4.98 | 6.53 | 1.09 | 3.39 |
| commons-lang-3.11 | 10.06 | 3.81 | -4.37 | 5.80 | 0.86 | 3.02 |
| commons-lang-3.12.0 | 10.06 | 3.81 | -4.32 | 5.81 | 0.82 | 3.02 |
| commons-lang-3.13.0 | 10.20 | 3.80 | -3.82 | 5.88 | 0.83 | 3.02 |

Bir Yazılım Mimarı olarak aşağıdaki konularda derinlemesine bir analiz yap:
1. **Genel Kalite Değerlendirmesi:** Yazılım büyüdükçe (özellikle 3.10'dan 3.11'e geçişteki düşüşe dikkat ederek) genel kalitedeki bozulmaları veya iyileşmeleri yorumla.
2. **Bakım Yapılabilirlik Analizi:** "Understandability" metriğinin sürekli negatif olması ve dalgalanmasını nasıl açıklarsın? Bu projeye yeni başlayacak bir geliştirici için kod tabanı ne kadar okunabilir?
3. **Teknik Borç Tahmini:** Özellikle "Reusability" ve "Functionality" skorlarındaki 3.11 sürümündeki ani düşüş teknik borç birikimiyle ilişkilendirilebilir mi? Neden?
4. **Refactoring Önerileri:** Skorları iyileştirmek için mimari açıdan hangi refactoring adımlarını önerirsin?
```

## Karşılaştırmalı İstek Promptu (Sürümler Arası Farklar)

```text
3.10 sürümünden 3.11 sürümüne geçişte Reusability (11.48 -> 10.06), Functionality (6.53 -> 5.80) ve Extendibility (1.09 -> 0.86) skorlarında ciddi düşüşler gözlemlenmiştir. 
Bunun sebebi muhtemelen yeni eklenen karmaşık sınıflar, "God Class" eğilimleri veya Coupling'in (Bağımlılık) artması olabilir.
Nesne yönelimli tasarım prensipleri (SOLID) perspektifinden bu kırılmayı analiz eder misin?
```
