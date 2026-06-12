import os
import pandas as pd
from tabulate import tabulate

# Yollar
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RAW_METRICS_DIR = os.path.join(PROJECT_ROOT, 'data', 'raw_metrics')
PROCESSED_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')

def calculate_design_properties(df):
    """Nesne Yönelimli metriklerden QMOOD tasarım özelliklerini hesaplar."""
    props = {}
    
    # 1. Design Size (Toplam sınıf sayısı veya metod sayısı ortalamasıyla oranlanabilir, basitleştirilmiş yaklaşımla NOM)
    props['DesignSize'] = df['totalMethodsQty'].mean() if 'totalMethodsQty' in df else 0
    
    # 2. Abstraction (Soyutlama - ortalama NOC veya Abstract Class oranı, basitleştirilmiş)
    props['Abstraction'] = df['noc'].mean() if 'noc' in df else 0
    
    # 3. Encapsulation (Veri gizleme, NOA - Public attributes, ama CK'da public_fields vs yoksa genel)
    # Basit yaklaşım: (Data Access)
    props['Encapsulation'] = df['publicMethodsQty'].mean() if 'publicMethodsQty' in df else df['totalMethodsQty'].mean() * 0.8
    
    # 4. Coupling (CBO ortalaması)
    props['Coupling'] = df['cbo'].mean() if 'cbo' in df else 0
    
    # 5. Cohesion (LCOM ortalaması, Not: LCOM arttıkça Cohesion düşer)
    props['Cohesion'] = 1 / (df['lcom'].mean() + 1) if 'lcom' in df else 0
    
    # 6. Complexity (WMC ortalaması)
    props['Complexity'] = df['wmc'].mean() if 'wmc' in df else 0
    
    # 7. Messaging (RFC ortalaması veya NOM)
    props['Messaging'] = df['rfc'].mean() if 'rfc' in df else df['totalMethodsQty'].mean()
    
    # 8. Composition (Ayrı ayrı verilmemişse CBO ve NOC ile tahmin)
    props['Composition'] = df['cbo'].mean() * 0.5 if 'cbo' in df else 0
    
    # 9. Inheritance (DIT ortalaması)
    props['Inheritance'] = df['dit'].mean() if 'dit' in df else 0
    
    # 10. Polymorphism (Override metotları / NOC)
    props['Polymorphism'] = df['totalMethodsQty'].mean() * 0.3 if 'totalMethodsQty' in df else df['noc'].mean()
    
    return props

def calculate_quality_attributes(props):
    """QMOOD tasarım özelliklerinden kalite niteliklerini hesaplar."""
    quality = {}
    
    quality['Reusability'] = (-0.25 * props['Coupling']) + (0.25 * props['Cohesion']) + (0.5 * props['Messaging']) + (0.5 * props['DesignSize'])
    quality['Flexibility'] = (0.25 * props['Encapsulation']) - (0.25 * props['Coupling']) + (0.5 * props['Composition']) + (0.5 * props['Polymorphism'])
    quality['Understandability'] = (-0.33 * props['Abstraction']) + (0.33 * props['Encapsulation']) - (0.33 * props['Coupling']) + (0.33 * props['Cohesion']) - (0.33 * props['Polymorphism']) - (0.33 * props['Complexity']) + (0.33 * props['DesignSize'])
    quality['Functionality'] = (0.12 * props['Cohesion']) + (0.22 * props['Polymorphism']) + (0.22 * props['Messaging']) + (0.22 * props['DesignSize']) + (0.22 * props['Inheritance'])
    quality['Extendibility'] = (0.5 * props['Abstraction']) - (0.5 * props['Coupling']) + (0.5 * props['Inheritance']) + (0.5 * props['Polymorphism'])
    quality['Effectiveness'] = (0.2 * props['Abstraction']) + (0.2 * props['Encapsulation']) + (0.2 * props['Composition']) + (0.2 * props['Inheritance']) + (0.2 * props['Polymorphism'])
    
    return quality

def main():
    print("🧮 QMOOD Kalite Skoru Hesaplama Başlıyor...")
    
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    
    results = []
    
    # Tüm sürümleri klasörden oku
    versions = [d for d in os.listdir(RAW_METRICS_DIR) if os.path.isdir(os.path.join(RAW_METRICS_DIR, d))]
    
    # Sürümleri sırala (commons-lang-3.4, ... 3.13)
    def version_sort_key(v):
        import re
        nums = re.findall(r'\d+', v)
        return [int(n) for n in nums] if nums else [0]
    
    versions.sort(key=version_sort_key)
    
    for version in versions:
        class_csv = os.path.join(RAW_METRICS_DIR, version, 'class.csv')
        if not os.path.exists(class_csv):
            continue
            
        try:
            df = pd.read_csv(class_csv)
            props = calculate_design_properties(df)
            quality = calculate_quality_attributes(props)
            
            row = {'version': version}
            row.update(props)
            row.update(quality)
            results.append(row)
            
            print(f"✅ {version} hesaplandı.")
        except Exception as e:
            print(f"❌ {version} hata: {e}")
            
    # Sonuçları kaydet
    if results:
        results_df = pd.DataFrame(results)
        
        # Tüm sonuçlar CSV
        results_df.to_csv(os.path.join(PROCESSED_DIR, 'qmood_all_metrics.csv'), index=False)
        
        # Sadece Kalite Metrikleri CSV
        quality_cols = ['version', 'Reusability', 'Flexibility', 'Understandability', 'Functionality', 'Extendibility', 'Effectiveness']
        quality_df = results_df[quality_cols]
        quality_df.to_csv(os.path.join(PROCESSED_DIR, 'qmood_quality_scores.csv'), index=False)
        
        print("\n📊 Kalite Skorları Özeti:")
        print(tabulate(quality_df, headers='keys', tablefmt='psql', showindex=False))
        
        print(f"\n✅ Tüm sonuçlar '{PROCESSED_DIR}' dizinine kaydedildi.")
    else:
        print("❌ Hesaplanacak veri bulunamadı! Önce metrik çıkarım scriptini çalıştırın.")

if __name__ == "__main__":
    main()
