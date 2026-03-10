# 🛡️ Industrial Safety Decision Support System (İSG-DSS)

Bu proje, bir endüstriyel tesisin İş Sağlığı ve Güvenliği (İSG) verilerini analiz etmek, gelecek risklerini öngörmek ve kök neden analizi yaparak kalıcı çözümler üretmek amacıyla geliştirilmiş bir **Karar Destek Sistemi (DSS)** mimarisidir.

## 🚀 Proje Genel Bakışı
Sistem, manuel olarak tutulan 92 farklı kaza verisini dijital bir iş akışına dönüştürür. Sadece geçmiş veriyi raporlamakla kalmaz; **Tahminleyici Analiz** yöntemleriyle gelecek periyottaki vaka yoğunluğunu matematiksel olarak öngörür.

## 🧠 Teknik Mimari
Proje, **Full-Stack** bir yaklaşımla üç ana katmandan oluşmaktadır:
1. **Veri İşleme (Python):** Ham verilerin temizlenmesi, normalize edilmesi ve SQLite veritabanına aktarılması (ETL Süreci).
2. **Backend (C# .NET API):** Veritabanı ile arayüz arasındaki veri köprüsünün kurulması ve iş mantığının (Business Logic) yönetilmesi.
3. **Frontend (JS/HTML/CSS):** Verilerin **Chart.js** ile görselleştirildiği, dinamik filtreleme ve raporlama özelliklerine sahip interaktif dashboard.

## ✨ Öne Çıkan Özellikler
- **92 Benzersiz Vaka Analizi:** Mükerrer kayıtlardan arındırılmış, gerçek zamanlı veri doğruluğu.
- **Proaktif Tahminleme:** Regresyon modelleri ile gelecek dönem risk projeksiyonu.
- **Kök Neden (Root Cause) Matrisi:** Kazaların kök nedenlerini (5S ihlali, LOTO eksikliği vb.) saptayan ve aksiyon öneren uzman sistem.
- **Dijital Raporlama:** Tek tıkla profesyonel PDF raporu oluşturma.

## 🛠️ Kullanılan Teknolojiler
- **Diller:** Python, C#, JavaScript
- **Framework:** .NET Core Web API
- **Veritabanı:** SQLite
- **Kütüphaneler:** Pandas, Chart.js, Html2Pdf, Bootstrap

## 📂 Dosya Yapısı
- `/Backend-API`: C# Proje dosyaları ve Web API katmanı.
- `/Data-Scripts`: Python ile veri işleme kodları.
- `/Documentation`: Sistem mimarisi, ekran görüntüleri ve veri sözlüğü.

---
*Bu proje, Bilişim Sistemleri bölümü son sınıf bitirme çalışmaları kapsamında profesyonel bir ürün mimarisi örneği olarak geliştirilmiştir.*