# QMOOD Tabanlı Yazılım Kalitesi Analizi ve LLM Destekli Değerlendirme

## 📌 Proje Hakkında

Bu proje, **Yazılım Mimarileri ve Tasarım Yöntemleri** dersi kapsamında gerçekleştirilen dönem projesidir. Çalışmada, açık kaynak kodlu **Apache Commons Lang** kütüphanesinin 11 farklı sürümü üzerinde **QMOOD (Quality Model for Object-Oriented Design)** modeli kullanılarak yazılım tasarım kalitesi analiz edilmiştir.

Elde edilen metrik verileri, 4 farklı **Büyük Dil Modeline (LLM)** sunularak modellerin yazılım kalitesi değerlendirme yetenekleri karşılaştırmalı olarak incelenmiştir.

## 🎯 Analiz Edilen Yazılım

| Özellik | Detay |
|---------|-------|
| **Proje** | [Apache Commons Lang](https://github.com/apache/commons-lang) |
| **Dil** | Java |
| **Analiz Edilen Sürümler** | 3.4, 3.5, 3.6, 3.7, 3.8, 3.8.1, 3.9, 3.10, 3.11, 3.12.0, 3.13.0 |
| **Sürüm Aralığı** | 2014 - 2023 |

## 🔬 Kullanılan QMOOD Bileşenleri

### Tasarım Özellikleri
Abstraction, Encapsulation, Coupling, Cohesion, Complexity, Design Size, Messaging, Composition, Inheritance, Polymorphism

### Kalite Nitelikleri
Reusability, Flexibility, Understandability, Functionality, Extendibility, Effectiveness

### Nesne Yönelimli Metrikler
DIT, NOC, WMC, CBO, RFC, LCOM, NOM, NOA, MPC, DAC

## 🤖 Kullanılan LLM Modelleri

| Model | Versiyon |
|-------|----------|
| ChatGPT | GPT-4o |
| Gemini | 2.5 Pro |
| Claude | Sonnet 4 |
| Llama | 3.1 70B |

## 📂 Proje Yapısı

```
QMOOD_FINAL_PROJESI/
├── Teknik_Rapor/           # Teknik rapor dökümanı
├── Sunum_Dosyasi/          # Sunum dosyası
├── Analiz_Kodlari/         # Python analiz scriptleri
├── Kullanilan_Promptlar/   # LLM'lere gönderilen promptlar
├── Grafikler_ve_Gorsellestirmeler/  # Üretilen grafikler
├── GitHub_Proje_Baglantisi/         # Repo bilgileri
├── data/
│   ├── raw_metrics/        # CK Tool ham metrik çıktıları
│   └── processed/          # İşlenmiş QMOOD skorları
└── tools/                  # Kullanılan araçlar (CK Tool)
```

## 🛠️ Kullanılan Araçlar

| Araç | Amaç |
|------|------|
| **CK Tool** | Java kaynak kodundan OO metrik çıkarımı |
| **Python 3.x** | Veri analizi ve görselleştirme |
| **Pandas** | Veri işleme |
| **Matplotlib / Seaborn** | Grafik oluşturma |
| **NumPy** | Sayısal hesaplamalar |

## 🚀 Kurulum ve Çalıştırma

```bash
# Gerekli Python kütüphanelerini kurun
pip install -r Analiz_Kodlari/requirements.txt

# Metrik çıkarımı (CK Tool gerekli)
python Analiz_Kodlari/01_metrik_cikarim.py

# QMOOD hesaplama
python Analiz_Kodlari/02_qmood_hesaplama.py

# Sürüm analizi
python Analiz_Kodlari/03_surum_analizi.py

# Görselleştirmeler
python Analiz_Kodlari/04_gorselleştirme.py
```

## 👥 Ekip

| İsim | GitHub |
|------|--------|
| Muhammet Talha KIYAK | [@tlh-k](https://github.com/tlh-k) |
| Tunahan Özen | [@tonyblack97](https://github.com/tonyblack97) |
| Zafer Kaşık | [@Zafer-Kasik](https://github.com/Zafer-Kasik) |

## 📄 Lisans

Bu proje akademik amaçlı geliştirilmiştir.
