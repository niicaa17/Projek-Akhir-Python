#!/usr/bin/env python
# coding: utf-8

# In[41]:


#Analisis Visualisasi dan Statistik Penjualan Laptop ASUS dan Lenovo serta Produk TV Berdasarkan Harga,
# Rating, dan Lokasi Pembeli

# Nanda Chairunnisa
# 23112003
#Program Akhir
# Perbandingan Harga Laptop ASUS dan Lenovo per Minggu
#Latihan 1

import matplotlib.pyplot as plt

# Data minggu
minggu = list(range(1, 53))

# Data harga laptop ASUS (dalam ribuan)
harga_asus = [
    10500, 10200, 9900, 9700, 9400, 9200, 8900, 8600, 8700, 8800,
    9000, 9100, 9200, 9400, 9500, 9600, 9700, 9600, 9500, 9400,
    9200, 9000, 8800, 8600, 8500, 8400, 8200, 8000, 7900, 7800,
    7600, 7500, 7400, 7300, 7100, 6900, 6800, 6700, 6500, 6400,
    6200, 6000, 5900, 5700, 5600, 5500, 5400, 5300, 5200, 5100,
    5000, 4900
]

# Data harga laptop Lenovo (dalam ribuan)
harga_lenovo = [
    8000, 8100, 8200, 8300, 8500, 8700, 8900, 9100, 9300, 9400,
    9600, 9700, 9800, 9900, 10000, 10100, 10200, 10300, 10400, 10450,
    10500, 10600, 10700, 10800, 10900, 11000, 11050, 11100, 11200, 11250,
    11300, 11350, 11300, 11200, 11100, 11000, 10900, 10800, 10700, 10600,
    10500, 10400, 10300, 10200, 10100, 10000, 9900, 9800, 9700, 9600,
    9500, 9400
]

# Ukuran gambar
plt.figure(figsize=(10, 6))

# Plot data ASUS dengan titik bulat dan garis
plt.plot(minggu, harga_asus, 'o-', label='ASUS', color='blue', linewidth=2, markersize=5)

# Plot data Lenovo dengan tanda silang dan garis
plt.plot(minggu, harga_lenovo, 'x-', label='Lenovo', color='orange', linewidth=2, markersize=5)

# Judul dan label sumbu
plt.title('Perbandingan Harga Laptop ASUS dan Lenovo per Minggu Tahun 2024-2025', fontsize=14)
plt.xlabel('Minggu', fontsize=12)
plt.ylabel('Harga (ribu Rupiah)', fontsize=12)

# Tampilkan legenda dan grid
plt.legend()
plt.grid(True)

# Tampilkan grafik
plt.tight_layout()
plt.show()


# Program ini digunakan untuk:
# Membandingkan harga dua merek laptop (ASUS dan Lenovo) sepanjang 1 tahun (52 minggu).
# Menunjukkan tren harga: apakah naik, stabil, atau turun.
# Memberikan visualisasi data agar mudah dianalisis oleh pengguna.

# In[44]:


#Latihan 2
# Latihan Heatmap: Jumlah Pembeli Laptop ASUS dan Lenovo per Hari dan Jam

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Hari dan jam operasional toko
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
hours = ['8', '9', '10', '11', '12', '13', '14', '15', '16', '17']

# Data simulasi: jumlah pembeli laptop ASUS (7 hari x 10 jam)
asus = np.array([
    [1, 2, 3, 4, 5, 5, 4, 3, 2, 1],
    [2, 3, 4, 5, 6, 6, 5, 4, 3, 2],
    [1, 3, 5, 6, 7, 7, 6, 5, 3, 1],
    [1, 2, 4, 5, 6, 6, 5, 4, 2, 1],
    [2, 3, 5, 6, 7, 7, 6, 5, 3, 2],
    [3, 5, 6, 7, 8, 8, 7, 6, 4, 3],
    [2, 4, 5, 6, 7, 7, 6, 5, 3, 2],
])

# Tampilkan heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(asus, annot=True, fmt='d', cmap="YlGnBu", xticklabels=hours, yticklabels=days)

plt.title("Heatmap Jumlah Pembeli Laptop ASUS per Hari dan Jam")
plt.xlabel("Jam (08:00 - 17:00)")
plt.ylabel("Hari")
plt.tight_layout()
plt.show()


# Program ini dibuat untuk memvisualisasikan pola jumlah pembelian laptop ASUS berdasarkan hari dalam seminggu dan jam operasional toko dalam satu hari. Tujuan utamanya adalah untuk memahami kapan waktu paling ramai pembelian terjadi, yang bisa membantu pemilik toko menentukan strategi penjualan, jam kerja karyawan, atau momen promosi yang lebih efektif.
# Setelah data disiapkan, program kemudian menyiapkan ukuran gambar visualisasi menggunakan plt.figure(figsize=(10, 6)), yang berarti grafik akan berukuran 10 inci lebar dan 6 inci tinggi. Fungsi sns.heatmap dari pustaka Seaborn digunakan untuk membuat visualisasi heatmap dari data array asus. Parameter annot=True berfungsi agar angka jumlah pembeli ditampilkan di setiap kotak, dan fmt='d' memastikan angka tersebut diformat sebagai bilangan bulat. Parameter cmap="YlGnBu" menentukan skema warna yang digunakan, yaitu gradasi dari kuning ke biru, di mana warna yang lebih gelap menunjukkan jumlah pembeli yang lebih banyak.

# In[43]:


import matplotlib.pyplot as plt

# Data simulasi longitude dan latitude lokasi pembeli laptop ASUS di Pulau Sumatera (76 titik)
longitude = [101.5, 100.8, 102.3, 99.9, 100.1, 101.3, 102.5, 99.7, 100.5, 101.8,
             102.1, 99.3, 100.6, 101.2, 100.2, 101.6, 102.7, 99.5, 101.9, 100.7,
             101.1, 100.4, 102.6, 99.4, 100.3, 101.7, 99.8, 100.9, 102.2, 100.0,
             102.4, 100.1, 101.0, 102.3, 99.6, 101.4, 100.5, 102.0, 99.2, 100.8,
             101.6, 100.0, 101.3, 102.2, 99.1, 100.4, 101.9, 99.5, 100.7, 101.2,
             100.9, 101.8, 102.5, 99.9, 101.5, 100.3, 99.7, 100.2, 101.1, 102.4,
             99.8, 100.6, 102.1, 101.7, 100.0, 102.6, 99.6, 101.4, 100.1, 102.3,
             101.9, 99.3, 100.5, 101.0]

latitude = [-0.5, -0.8, 0.3, -1.2, -1.1, 0.5, 1.2, -1.3, -0.7, 0.6,
            0.9, -1.5, -0.6, 1.0, -0.9, 0.8, 1.3, -1.4, 0.7, -0.8,
            -0.5, -1.0, 1.4, -1.1, -0.9, 0.6, -1.2, -0.6, 1.1, -1.0,
            1.5, -0.8, 0.9, 1.3, -1.3, 0.7, -0.7, 1.0, -1.6, -0.5,
            0.8, -1.0, 0.4, 1.1, -1.5, -0.9, 0.9, -1.4, -0.7, 0.6,
            -0.5, 1.0, 1.2, -1.1, 0.7, -0.8, -1.3, -0.6, -0.9, 0.5,
            1.4, -0.7, -0.5, 1.1, 0.9, -1.2, 1.3, -1.4, 0.6, 1.2,
            0.8, -1.6, -0.6, -0.9]

# Membuat scatter plot
plt.figure(figsize=(8, 6))
plt.scatter(longitude, latitude, color='blue', edgecolor='black')
plt.title("Sebaran Lokasi Pembeli Laptop ASUS di Pulau Sumatera")
plt.xlabel("Longitude (°E)")
plt.ylabel("Latitude (°S)")
plt.grid(True)
plt.tight_layout()
plt.show()


# Program ini digunakan untuk memvisualisasikan sebaran lokasi para pembeli laptop ASUS di Pulau Sumatera berdasarkan titik koordinat lintang dan bujur (latitude dan longitude). Data berupa 76 titik yang merepresentasikan lokasi konsumen berdasarkan wilayah tempat tinggal atau tempat pembelian laptop mereka.
# 
# Pertama-tama, program mengimpor pustaka matplotlib.pyplot, yang berfungsi untuk membuat grafik dalam Python. Kemudian dua variabel longitude dan latitude berisi data simulasi posisi geografis para pembeli. Longitude menunjukkan posisi bujur (arah timur), sedangkan latitude menunjukkan posisi lintang (arah selatan/utara), yang jika digabungkan dapat menunjukkan lokasi spesifik di peta Sumatera.
# 
# Visualisasi dilakukan dengan fungsi plt.scatter(), yang membuat scatter plot atau grafik sebar. Masing-masing titik menggambarkan satu lokasi pembeli. Warna titik ditentukan biru (color='blue') dengan tepi hitam agar terlihat lebih jelas. Judul grafik menjelaskan isi peta, yaitu sebaran lokasi pembeli laptop ASUS. Label pada sumbu X dan Y menunjukkan satuan derajat bujur (°E) dan lintang (°S), yang sesuai dengan sistem koordinat geografis.
# 
# plt.grid(True) menambahkan garis kisi untuk mempermudah membaca posisi setiap titik, dan plt.tight_layout() memastikan elemen grafik tidak terpotong ketika ditampilkan. Akhirnya, plt.show() digunakan untuk menampilkan grafik hasil visualisasi ke layar.
# 
# Dengan visualisasi ini, kita bisa melihat konsentrasi pembeli di wilayah tertentu di Sumatera. Jika digunakan untuk analisis bisnis, peta ini bisa membantu produsen atau penjual mengetahui wilayah-wilayah yang memiliki permintaan tinggi terhadap produk laptop ASUS, sehingga mereka bisa menyusun strategi pemasaran yang lebih terfokus.

# In[6]:


#Latihan 3
import pandas as pd
import matplotlib.pyplot as plt

# Lokasi file CSV
latihan1 = r"D:\TV_Final.csv"
# Membaca file CSV ke dalam DataFrame
df = pd.read_csv(latihan1)


# In[7]:


df


# In[8]:


grup = df.groupby("Resolution").count()


# In[9]:


grup # Menampilkan data dari data Resolution


# In[10]:


sort = grup.sort_values(by='Resolution', ascending=False)


# In[11]:


sort # menampilkan data dari sort


# In[12]:


top1 = sort.head(1)


# In[13]:


top1


# In[14]:


tabeltop1 = top1.rename(columns={'Resolution':'Brand', 'size':'2'})


# In[15]:


tabeltop1


# In[16]:


import pandas as pd
import numpy as np
latihan2 = r"D:\TV_Final.csv"
df = pd.read_csv(latihan2)


# In[17]:


df.describe()


# In[18]:


df1=df['Rating'].value_counts()


# In[19]:


df1


# In[20]:


top2=df1.head()


# In[21]:


top2


# In[22]:


produk_counts = df['Rating'].value_counts().to_frame()
produk_counts.rename(columns={'Rating': 'value_counts'}, inplace=True)
produk_counts


# In[23]:


top2 = produk_counts.head(2)


# In[24]:


top2


# a. Buatlah deskripsi statistik visualisasi BoxPlot untuk menjelaskan Top 2 Rating dengan penjualan terbanyak.
# Deskripsi statistik visualisasi BoxPlot seperti di atas tampilan di atas.
# Terlihat pada grafik bahwa, Rating terbanyak adalah produk dengan kode 1 dengan nama Rating 4.3, yaitu sebanyak 156, selanjutnya, Rating dengan kode 2 dengan nama Rating 4.4, yaitu sebanyak 121. diurutan ke-3. Diesel+
# b. Buatlah visualisasi matrix korelasi dan trend perbandingan variable-variable tersebut. Jelaskan keterhubungan antara satu variable dan variable lainya. Silahkan anda pilih variable yang akan anda buat matrix korelasinya.
# Misal: kita lihat apakah jenis 'Rating' mempengaruhi 'Time'

# In[25]:


import pandas as pd
import numpy as np
latihan6b = r"D:\TV_Final.csv"
df = pd.read_csv(latihan6b)
df_gptest2=df[['Rating','Selling Price']]
grouped_test_bodystyle=df_gptest2.groupby(['Rating'])


# In[26]:


grup = grouped_test_bodystyle.head()


# In[27]:


grup


# In[28]:


sort = grup.sort_values(by=['Rating'], ascending=False)


# In[29]:


sort


# kita dapat memperoleh nilai dari grop, method yang digunakan adalah "get_group"

# In[30]:


ok = grouped_test_bodystyle.get_group(5.0) ['Selling Price']


# In[31]:


ok #menampilkan harga untuk grup dengan customerID 49788


# Tampilan hasil get_grup menunjukkan bahwa grup Selling Price 5.0 terdiri dari 18 transaksi (165,165,226,228,245,327,330,344,359,385,543,548,686,719,765,785,804,838) dengan harga masing-masing

# In[32]:


#jika menampilkan harga untuk grup dengan Selling Price 2.0
ok1 = grouped_test_bodystyle.get_group(2.0) ['Selling Price']
print(ok1)


# Tampilan hasil get_grup menujukkan bahwa grup Selling Price 2.0 terdiri dari 1 transaksi (15552) dengan harga masing-masing
# ----Fungsi f_oneway--- Selanjutnya dapat menggunakan fungsi 'f_oneway' di modul 'stats' untuk mendapatkan F-Score dan P-Value ANOVA satu arah menguji hipotesis bahwa dua atau lebih kelompok memiliki rata-rata populasi yang sama. Tes ini diterapkan pada sampel dari dua atau lebih kelompok, yaitu CustomerID dan Price.

# In[33]:


# ANOVA
from scipy.stats import f_oneway
f_val, p_val = f_oneway(grouped_test_bodystyle.get_group (5.0) ['Selling Price'],
                                grouped_test_bodystyle.get_group (2.7) ['Selling Price'],
                                grouped_test_bodystyle.get_group (2.0) ['Selling Price'])

print( "ANOVA results: F=", f_val, ", P =", p_val)


# Selanjutnya Hasil ANOVA di atas termasuk hasil yang bagus, dengan F-score (0.5290978661568365) yang besar menunjukkan korelasi yang 'kuat' dan nilai P (0.5975668433004807) hampir 0 menyiratkan signifikansi statistik yang 'hampir pasti'.
# Selanjutnya, menguji ketiga kelompok yang diuji apakah semuanya berkorelasi tinggi

# In[34]:


from scipy.stats import f_oneway
f_val, p_val = f_oneway(grouped_test_bodystyle.get_group (5.0) ['Selling Price'],
                                grouped_test_bodystyle.get_group (2.0) ['Selling Price'])

print( "ANOVA results: F=", f_val, ", P =", p_val)


# In[35]:


from scipy.stats import f_oneway
f_val, p_val = f_oneway(grouped_test_bodystyle.get_group (2.7) ['Selling Price'],
                                grouped_test_bodystyle.get_group (2.0) ['Selling Price'])

print( "ANOVA results: F=", f_val, ", P =", p_val)


# In[36]:


from scipy.stats import f_oneway
f_val, p_val = f_oneway(grouped_test_bodystyle.get_group (5.0) ['Selling Price'],
                                grouped_test_bodystyle.get_group (2.7) ['Selling Price'])
                               

print( "ANOVA results: F=", f_val, ", P =", p_val)


# In[37]:


import pandas as pd
import numpy as np
latihan6c = r"D:\TV_Final.csv"
df = pd.read_csv(latihan6c)
grup1=df.groupby("Selling Price").count()


# In[38]:


grup1


# In[39]:


import matplotlib.pyplot as plt

selling_prices = [4849.0, 5200.0, 5364.0, 5459.0, 5490.0, 419900.0, 449900.0, 469999.0, 470900.0, 499990.0]
Brand = [1, 2, 1, 1, 1, 1, 1, 1, 1, 1]

plt.plot(selling_prices, Brand, linestyle='--', marker='o')
plt.title('Grafik Penjualan Berdasarkan Harga Jual')
plt.ylabel('Jumlah Penjualan')
plt.xlabel('Harga Jual')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# In[ ]:




