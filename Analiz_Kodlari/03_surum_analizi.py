import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Yollar
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PROCESSED_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')
GRAPHICS_DIR = os.path.join(PROJECT_ROOT, 'Grafikler_ve_Gorsellestirmeler')

def plot_quality_trends(df):
    """Kalite niteliklerinin zaman içindeki (sürümler arası) değişimini çizer."""
    plt.figure(figsize=(14, 8))
    
    # X ekseninde version kullanacağız. Görüntü kalabalık olmasın diye version isimlerini temizleyelim
    def clean_version(v):
        v = v.replace('commons-lang-', '').replace('LANG_', '')
        return v.replace('_', '.')
        
    df['clean_version'] = df['version'].apply(clean_version)
    
    quality_attributes = ['Reusability', 'Flexibility', 'Understandability', 'Functionality', 'Extendibility', 'Effectiveness']
    
    for attr in quality_attributes:
        plt.plot(df['clean_version'], df[attr], marker='o', linewidth=2, label=attr)
        
    plt.title('Apache Commons Lang - QMOOD Kalite Nitelikleri Trendi', fontsize=16)
    plt.xlabel('Sürüm', fontsize=12)
    plt.ylabel('Kalite Skoru', fontsize=12)
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    
    output_path = os.path.join(GRAPHICS_DIR, 'qmood_quality_trends.png')
    plt.savefig(output_path, dpi=300)
    print(f"✅ Grafikler kaydedildi: {output_path}")

def plot_correlation_matrix(df):
    """Kalite nitelikleri arasındaki korelasyon matrisini çizer."""
    plt.figure(figsize=(10, 8))
    
    quality_attributes = ['Reusability', 'Flexibility', 'Understandability', 'Functionality', 'Extendibility', 'Effectiveness']
    corr_matrix = df[quality_attributes].corr()
    
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
    
    plt.title('QMOOD Kalite Nitelikleri Korelasyon Matrisi', fontsize=14)
    plt.tight_layout()
    
    output_path = os.path.join(GRAPHICS_DIR, 'qmood_correlation.png')
    plt.savefig(output_path, dpi=300)
    print(f"✅ Grafikler kaydedildi: {output_path}")

def main():
    print("📈 Sürüm Analizi ve Görselleştirme Başlıyor...")
    
    os.makedirs(GRAPHICS_DIR, exist_ok=True)
    
    data_path = os.path.join(PROCESSED_DIR, 'qmood_quality_scores.csv')
    if not os.path.exists(data_path):
        print(f"❌ Veri bulunamadı: {data_path}")
        print("Lütfen önce QMOOD hesaplama scriptini çalıştırın.")
        return
        
    df = pd.read_csv(data_path)
    
    # Görselleştirmeleri çalıştır
    sns.set_theme(style="whitegrid")
    plot_quality_trends(df)
    plot_correlation_matrix(df)
    
    print("\n✅ Analiz tamamlandı!")

if __name__ == "__main__":
    main()
