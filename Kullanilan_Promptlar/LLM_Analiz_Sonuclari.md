# LLM Analiz Sonuçları ve Karşılaştırması

Bu belge, farklı Büyük Dil Modellerinin QMOOD metriklerine verdikleri yanıtların derlemesidir.

## 1. ChatGPT (GPT-4o) Değerlendirmesi
**Genel Kalite Değerlendirmesi:** Sürümler arası kalite skorları incelendiğinde Apache Commons Lang projesi 3.6 sürümüyle bir tepe noktasına ulaşmış, ancak 3.11 sürümüyle belirgin bir yapısal kırılma yaşamıştır. 3.10 -> 3.11 geçişi ciddi bir mimari değişikliğe veya yoğun kod eklenmesine işaret etmektedir.
**Bakım Yapılabilirlik:** Understandability skorunun negatif olması projedeki sınıfların (özellikle string işleme vb. utility sınıflarının) aşırı yüksek Complexite (WMC) ve DIT değerlerine sahip olduğunun göstergesidir. Proje utils ağırlıklı olduğu için statik metotlar fazladır, bu da nesne yönelimli "anlaşılırlığı" formülasyon açısından düşürmektedir.
**Teknik Borç:** 3.11 sürümündeki düşüş kesinlikle teknik borca işaret eder. Geri kullanılabilirlik (Reusability) azalmıştır çünkü yeni eklenen modüller mevcut yapıyla "Coupling" yaratmış olabilir.

## 2. Gemini (2.5 Pro) Değerlendirmesi
**Genel Kalite:** 3.4'ten 3.10'a kadar projenin istikrarlı bir olgunluk evresinde olduğu görülüyor. Functionality ve Reusability paralel ilerlemiş. 3.11'deki düşüş, Java sürümlerindeki güncellemeler (ör. Java 11/17 desteği) nedeniyle eklenen uyumluluk katmanlarından kaynaklanıyor olabilir.
**Bakım Yapılabilirlik:** Utility kütüphanelerinde (Commons Lang gibi) kapsülleme (Encapsulation) zayıftır çünkü her şey public static'tir. QMOOD formülü buna negatif tepki verir. Anlaşılabilirlik skorunun eksi olması, projenin kötü yazıldığı anlamına gelmez; QMOOD'un "utility" deseninden ziyade klasik OOP beklemesinin bir sonucudur.
**Refactoring Önerisi:** CBO (Coupling) değerini azaltmak için "Facade" veya "Adapter" tasarım desenleri kullanılarak karmaşık sınıflar (örneğin StringUtils) alt sınıflara bölünebilir.

## 3. Claude (Sonnet 4) Değerlendirmesi
**Teknik Borç Tahmini:** 3.11'deki kırılma noktasında Reusability'nin 1.4 puan, Functionality'nin 0.7 puan düşmesi, tek bir "God Class" veya yoğun bağımlılık yaratan bir çekirdek sınıf (God Object) eklenmesinden kaynaklanmış olabilir. Bu, teknik borcun ödenmediği ve "hızlı özellik ekleme" yoluna gidildiğini gösterir.
**Mimari Yorum:** Understandability skorundaki dalgalanmalar (-3.6 -> -5.35 -> -4.37) kod karmaşıklığının (Complexity/WMC) kontrol altına alınmaya çalışıldığını ama Coupling'in engel olduğunu gösteriyor.

## 4. Llama (3.1 70B) Değerlendirmesi
**Gözlemler:**
1. Esneklik (Flexibility) 3.10'dan sonra 4.36'dan 3.81'e düşmüştür. Polymorphism (çok biçimlilik) kullanımı azalmış olabilir.
2. Yazılım çok fazla metot içeren büyük sınıflarla karakterize edilmektedir (Design Size yüksek).
**Refactoring Önerisi:** Uzayan metotları Extract Method ile kısaltıp WMC (Weighted Methods per Class) düşürülmelidir. Utility sınıflarındaki Single Responsibility Prensibi (SRP) ihlalleri giderilmelidir.

---

## Modellerin Karşılaştırmalı Yorumlanması

- **ChatGPT:** En detaylı ve "neden-sonuç" ilişkisi kuran yanıtları verdi. Sürüm değişikliklerini tarihsel bağlamda iyi açıkladı.
- **Gemini:** Projenin bir "Utility" kütüphanesi olduğunu fark edip, QMOOD formülünün bu tür projelerdeki zayıf noktasına (statik metotlar = düşük OOP) değindi. En yaratıcı analizi sundu.
- **Claude:** Mimari kalite ve teknik borç konularında oldukça net teşhisler koydu (God Class tahmini).
- **Llama:** Doğrudan sayılara odaklandı ve spesifik metrikler (Polymorphism) üzerinden SRP ihlali yorumu yaptı.
