import os
import subprocess
import shutil
import pandas as pd
import time

# Proje yolları
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TOOLS_DIR = os.path.join(PROJECT_ROOT, 'tools')
REPO_DIR = os.path.join(TOOLS_DIR, 'commons-lang-src')
CK_JAR_PATH = os.path.join(TOOLS_DIR, 'ck', 'target', 'ck-0.7.1-SNAPSHOT-jar-with-dependencies.jar') # Maven build sonucu oluşan dosya
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'data', 'raw_metrics')

# Analiz edilecek sürümler
VERSIONS = [
    'commons-lang-3.4',
    'commons-lang-3.5',
    'LANG_3_6',
    'LANG_3_7',
    'LANG_3_8',
    'LANG_3_8_1',
    'commons-lang-3.9',
    'commons-lang-3.10',
    'commons-lang-3.11',
    'commons-lang-3.12.0',
    'commons-lang-3.13.0'
]

# Hedef metrikler
TARGET_METRICS = ['file', 'class', 'type', 'cbo', 'wmc', 'dit', 'rfc', 'lcom', 'nom', 'nopm', 'nosm', 'nof', 'nopf', 'nosf', 'nosi', 'loc']

def run_git_checkout(version):
    """Git reposunda ilgili sürüme (tag) geçer."""
    tag_name = version
    if version.startswith('commons-lang-'):
        # Bazı sürümlerde rel/ prefixi var, bazıları direkt adında
        if version in ['commons-lang-3.4', 'commons-lang-3.5']:
            tag_name = version
        else:
            tag_name = f'rel/{version}'
            
    print(f"[{version}] Git tag'ine geçiliyor: {tag_name}")
    subprocess.run(['git', 'checkout', '-f', tag_name], cwd=REPO_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1) # Dosyaların senkronizasyonu için bekle

def run_ck_tool(version):
    """CK Tool'u çalıştırıp ilgili sürümün metriklerini çıkarır."""
    version_out_dir = os.path.join(OUTPUT_DIR, version)
    os.makedirs(version_out_dir, exist_ok=True)
    
    print(f"[{version}] CK Tool çalıştırılıyor...")
    
    # CK Tool komutu: java -jar ck.jar <project_dir> <use_jars> <max_files> <variables_and_fields> <output_dir>
    # commons-lang kaynak kodları genelde src/main/java altındadır.
    src_dir = os.path.join(REPO_DIR, 'src', 'main', 'java')
    if not os.path.exists(src_dir):
        src_dir = os.path.join(REPO_DIR, 'src', 'java') # Eski sürümler için
        
    cmd = [
        'java', '-jar', CK_JAR_PATH,
        src_dir,
        'false', '0', 'false',
        version_out_dir + '/'
    ]
    
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Oluşan class.csv dosyasından ilgili metrikleri filtrele ve kaydet
    class_csv = os.path.join(version_out_dir, 'class.csv')
    if os.path.exists(class_csv):
        try:
            df = pd.read_csv(class_csv)
            # Sadece istediğimiz kolonları alalım
            available_cols = [col for col in TARGET_METRICS if col in df.columns]
            df_filtered = df[available_cols]
            
            # Tüm değerlerin ortalamasını alıp summary.csv oluşturalım
            numeric_df = df_filtered.select_dtypes(include='number')
            summary_series = numeric_df.mean()
            
            summary_df = pd.DataFrame([summary_series])
            summary_df['version'] = version
            summary_df.to_csv(os.path.join(version_out_dir, 'summary.csv'), index=False)
            
            print(f"[{version}] ✅ Başarılı! {len(df)} sınıf analiz edildi.")
        except Exception as e:
            print(f"[{version}] ❌ Hata (CSV okuma): {str(e)}")
    else:
        print(f"[{version}] ❌ class.csv bulunamadı!")

def main():
    print("🚀 QMOOD Metrik Çıkarım İşlemi Başlıyor...")
    
    if not os.path.exists(CK_JAR_PATH):
        print(f"❌ CK Tool bulunamadı: {CK_JAR_PATH}")
        print("Lütfen önce CK Tool'u maven ile derleyin.")
        return
        
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    for version in VERSIONS:
        run_git_checkout(version)
        run_ck_tool(version)
        
    # İşlem bitince master'a dön
    subprocess.run(['git', 'checkout', '-f', 'master'], cwd=REPO_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    print("✅ Tüm sürümler için metrik çıkarımı tamamlandı!")

if __name__ == "__main__":
    main()
