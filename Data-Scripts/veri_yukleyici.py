import requests
import pandas as pd
import matplotlib.pyplot as plt
import urllib3

# 1. GÜVENLİK AYARI
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. VERİYİ ÇEK (API'DEN)
api_url = "http://localhost:5120/api/Accidents"

try:
    response = requests.get(api_url, verify=False)
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data)
        
        # --- ANALİZ BÖLÜMÜ ---
        print(f"--- Toplam Analiz Edilen Kayıt: {len(df)} ---")
        
        # Departmanlara göre ortalama risk skorunu hesapla
        # Bu işlem, hangi bölümün daha tehlikeli olduğunu matematiksel olarak söyler
        dept_risk = df.groupby('department')['riskScore'].mean().sort_values(ascending=False).head(5)

        # --- GÖRSELLEŞTİRME ---
        plt.figure(figsize=(10, 6))
        
        # Grafik renklerini "Tehlike" hissi vermesi için kırmızı tonlarında yapıyoruz
        bars = plt.bar(dept_risk.index, dept_risk.values, color='salmon', edgecolor='black')
        
        plt.title('En Riskli 5 Departman (Ortalama Skor)', fontsize=14, fontweight='bold')
        plt.xlabel('Departmanlar (Bölüm Kodları)', fontsize=12)
        plt.ylabel('Ortalama Risk Puanı', fontsize=12)
        plt.ylim(0, max(dept_risk.values) + 5) # Grafiğin üstten sıkışmasını önler
        
        # Barların üzerine tam puanları yazalım
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, round(yval, 2), ha='center', fontweight='bold')

        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()
        
    else:
        print("API'den veri çekilemedi!")

except Exception as e:
    print(f"Hata: {e}")