
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import sys


sns.set_theme(style="whitegrid")

print("Kütüphaneler yüklendi.")



try:
    
    df = pd.read_csv("vgsales.csv")
    print(f"Başarılı: 'vgsales.csv' yüklendi. Toplam {len(df)} satır veri var.")
except FileNotFoundError:
    print("HATA: 'vgsales.csv' dosyası bulunamadı. Lütfen dosyanın doğru yerde olduğundan emin olun.")
    
    sys.exit("Analiz durduruldu: Veri dosyası eksik.")


df['Year'] = pd.to_numeric(df['Year'], errors='coerce')


df = df.dropna(subset=['Platform', 'Genre', 'Global_Sales', 'NA_Sales', 'EU_Sales'])
print(f"Eksik veriler temizlendi. Analiz için {len(df)} satır kaldı.")


print("\n" + "="*50)
print("ANALİZ BAŞLIYOR...")
print("="*50 + "\n")




print("--- Soru 1: Platformlara Göre Global Satışlar ---")


def group_platform(platform_str):
    
    if 'PS' in platform_str or platform_str == 'PSP' or platform_str == 'PSV':
        return 'PlayStation' 
    elif platform_str in ['XB', 'X360', 'XOne']: 
        return 'Xbox'
    elif platform_str == 'PC':
        return 'PC'
    elif platform_str in ['Wii', 'NES', 'GB', 'DS', 'GBA', '3DS', 'N64', 'GC', 'WiiU', 'SNES', 'Switch']:
        return 'Nintendo'
    else:
        
        return 'Other/Sega/Atari'


df['Platform_Group'] = df['Platform'].apply(group_platform)


platform_sales = df.groupby('Platform_Group')['Global_Sales'].sum().sort_values(ascending=False)

print("Platform Gruplarına Göre Toplam Global Satışlar (Milyon):")
print(platform_sales)
print("\n")


plt.figure(figsize=(10, 8)) 

platform_sales.plot(
    kind='pie', 
    autopct='%1.1f%%', 
    startangle=90,     
    pctdistance=0.85,  
    colors=sns.color_palette("pastel") 
)
plt.title('Platform Gruplarına Göre Global Satış Dağılımı', fontsize=16)
plt.ylabel('') 
plt.axis('equal') 
plt.tight_layout() 
plt.savefig('platform_sales_piechart.png')
print("Grafik 1 (Pasta Grafik) 'platform_sales_piechart.png' olarak kaydedildi.")
plt.clf() 




print("\n" + "="*50 + "\n")
print("--- Soru 2: Oyun Türlerine Göre Global Satışlar ---")


genre_sales = df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)

print("Oyun Türlerine Göre Toplam Global Satışlar (Milyon):")
print(genre_sales)
print("\n")


if len(genre_sales) > 6:
    top_genres = genre_sales.head(6)
    other_sales_sum = genre_sales.iloc[6:].sum()
    top_genres['Other (Diğerleri)'] = other_sales_sum
    plot_data_genre = top_genres
else:
    plot_data_genre = genre_sales 

plt.figure(figsize=(10, 8))
plot_data_genre.plot(
    kind='pie', 
    autopct='%1.1f%%', 
    startangle=90, 
    pctdistance=0.85,
    colors=sns.color_palette("muted") 
)
plt.title('Oyun Türlerine Göre Global Satış Dağılımı (Top 6 ve Diğerleri)', fontsize=16)
plt.ylabel('')
plt.axis('equal')
plt.tight_layout()
plt.savefig('genre_sales_piechart.png')
print("Grafik 2 (Pasta Grafik) 'genre_sales_piechart.png' olarak kaydedildi.")
plt.clf() 




print("\n" + "="*50 + "\n")
print("--- Soru 3: Kuzey Amerika (NA) ve Avrupa (EU) Satışları Arasındaki İlişki ---")


sales_df = df[['NA_Sales', 'EU_Sales', 'JP_Sales', 'Other_Sales', 'Global_Sales']]


corr_matrix = sales_df.corr()


na_eu_corr = corr_matrix.loc['NA_Sales', 'EU_Sales']
print(f"Kuzey Amerika (NA) ve Avrupa (EU) satışları arasındaki Pearson korelasyonu: {na_eu_corr:.4f}")


if na_eu_corr > 0.8:
    print("Yorum: Bu, iki bölge arasında ÇOK GÜÇLÜ bir pozitif ilişki olduğunu gösterir.")
elif na_eu_corr > 0.5:
    print("Yorum: Bu, iki bölge arasında GÜÇLÜ bir pozitif ilişki olduğunu gösterir.")
else:
    print("Yorum: İki bölge arasında orta/zayıf bir pozitif ilişki vardır.")
print("\n")


plt.figure(figsize=(10, 7))
sns.heatmap(
    corr_matrix, 
    annot=True,     
    cmap='coolwarm', 
    fmt=".2f"       
)
plt.title('Bölgesel Satışların Korelasyon Isı Haritası', fontsize=16)
plt.tight_layout()
plt.savefig('sales_correlation_heatmap.png')
print("Grafik 3 (Isı Haritası) 'sales_correlation_heatmap.png' olarak kaydedildi.")
plt.clf() 


if len(df) > 2000:
    plot_df = df.sample(n=2000, random_state=1) 
else:
    plot_df = df
    
plt.figure(figsize=(10, 6))

sns.regplot(
    data=plot_df, 
    x='NA_Sales', 
    y='EU_Sales', 
    scatter_kws={'alpha':0.3}, 
    line_kws={'color':'red'}   
)
plt.title('NA Satışları vs. EU Satışları (2000 Oyun Örneklemi)', fontsize=16)
plt.xlabel('Kuzey Amerika Satışları (Milyon)')
plt.ylabel('Avrupa Satışları (Milyon)')
plt.tight_layout()
plt.savefig('na_eu_scatterplot.png')
print("Ek Grafik 4 (Dağılım Grafiği) 'na_eu_scatterplot.png' olarak kaydedildi.")
plt.clf() 

print("\n" + "="*50)
print("ANALİZ TAMAMLANDI.")
print("="*50)