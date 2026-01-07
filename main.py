import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Langkah 2: Memuat Data ---
# Ganti path di bawah ini dengan lokasi file CSV di komputer Anda
# Contoh: dataframe = pd.read_csv("C:/Users/NamaAnda/Documents/Zomato-data-.csv")
dataframe = pd.read_csv("Zomato-data-.csv") 
print("Data Awal:")
print(dataframe.head())

# --- Langkah 3: Pembersihan Data (Cleaning) ---
# Fungsi untuk membersihkan format rating (misal: "4.1/5" menjadi 4.1)
def handleRate(value):
    value = str(value).split('/')
    value = value[0]
    return float(value)

# Menerapkan fungsi ke kolom 'rate'
dataframe['rate'] = dataframe['rate'].apply(handleRate)
print("\nData setelah cleaning kolom rate:")
print(dataframe.head())

# Melihat informasi data dan null values
print("\nInfo Dataframe:")
dataframe.info()
print("\nJumlah Null Values:")
print(dataframe.isnull().sum())

# --- Langkah 4: Menjelajahi Jenis Restoran ---
plt.figure(figsize=(10,6))
sns.countplot(x=dataframe['listed_in(type)'])
plt.xlabel("Type of restaurant")
plt.title("Jumlah Restoran Berdasarkan Tipe")
plt.show()

# --- Langkah 5: Votes berdasarkan Jenis Restoran ---
grouped_data = dataframe.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({'votes': grouped_data})

plt.figure(figsize=(10,6))
plt.plot(result, c='green', marker='o')
plt.xlabel('Type of restaurant')
plt.ylabel('Votes')
plt.title("Total Votes per Tipe Restoran")
plt.show()

# --- Langkah 6: Identifikasi Restoran dengan Votes Tertinggi ---
max_votes = dataframe['votes'].max()
restaurant_with_max_votes = dataframe.loc[dataframe['votes'] == max_votes, 'name']
print('\nRestaurant(s) with the maximum votes:')
print(restaurant_with_max_votes)

# --- Langkah 7: Ketersediaan Pesanan Online ---
plt.figure(figsize=(6,6))
sns.countplot(x=dataframe['online_order'])
plt.title("Distribusi Restoran yang Menerima Order Online")
plt.show()

# --- Langkah 8: Analisis Distribusi Rating ---
plt.figure(figsize=(8,6))
plt.hist(dataframe['rate'], bins=5)
plt.title('Ratings Distribution')
plt.show()

# --- Langkah 9: Perkiraan Biaya untuk Pasangan ---
plt.figure(figsize=(10,6))
couple_data = dataframe['approx_cost(for two people)']
sns.countplot(x=couple_data)
plt.title("Kisaran Harga untuk Dua Orang")
plt.xticks(rotation=45) # Memutar label agar terbaca
plt.show()

# --- Langkah 10: Perbandingan Rating (Online vs Offline) ---
plt.figure(figsize=(6,6))
sns.boxplot(x='online_order', y='rate', data=dataframe)
plt.title("Hubungan Order Online dan Rating")
plt.show()

# --- Langkah 11: Heatmap (Hubungan Mode Pesan & Jenis Restoran) ---
pivot_table = dataframe.pivot_table(
    index='listed_in(type)', 
    columns='online_order', 
    aggfunc='size', 
    fill_value=0
)

plt.figure(figsize=(10,8))
sns.heatmap(pivot_table, annot=True, cmap='YlGnBu', fmt='d')
plt.title('Heatmap: Tipe Restoran vs Order Online')
plt.xlabel('Online Order')
plt.ylabel('Listed In (Type)')
plt.show()