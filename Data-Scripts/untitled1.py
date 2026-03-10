import requests
import pandas as pd
import urllib3
import matplotlib.pyplot as plt # Grafik çizmek için bu kütüphaneyi çağırdık

# Güvenlik uyarılarını kapatıyoruz
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

api_url = "http://localhost:5120/api/Accidents"

try:
    response = requests.get(api_url, verify=False)
    
    if response.status_code == 200:
        data = response.json()
        
        if data:
            df = pd.DataFrame(data)
            
            # --- YENİ BÖLÜM: GRAFİK ÇİZME ---
            # 1. Grafiğin boyutunu ayarlıyoruz
            plt.figure(figsize=(8, 5))
            
            # 2. Departmanlara göre Risk Skorlarını çubuk (bar) grafiği olarak çiziyoruz
            # 'Department' sütununu ve 'RiskScore' sütununu kullanıyoruz
            plt.bar(df['department'], df['riskScore'], color='skyblue')
            
            # 3. Grafiğin üzerine başlık ve etiketler ekliyoruz
            plt.title('Departman Bazlı Risk Analizi', fontsize=14)
            plt.xlabel('Departmanlar', fontsize=12)
            plt.ylabel('Risk Skoru (0-10)', fontsize=12)
            
            # 4. Y eksenini 0 ile 10 arasında sabitliyoruz (skorumuz 10 üzerinden olduğu için)
            plt.ylim(0, 10)
            
            # 5. Grafiği ekranda gösteriyoruz
            plt.show()
            
            print("--- Analiz ve Grafik Başarıyla Oluşturuldu ---")
        else:
            print("Veritabanı boş, grafik çizilecek veri bulunamadı.")
    else:
        print(f"Hata! API yanıt vermiyor. Kod: {response.status_code}")

except Exception as e:
    print(f"Bağlantı hatası: {e}")