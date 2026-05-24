# 📋 PANDUAN PELAKSANAAN PROJEK
## Dashboard Visual Data + Artikel Akademik
### "Krisis Kemampuan Milik Rumah Malaysia (1995-2055)"

---

## 🎯 GAMBARAN KESELURUHAN PROJEK

Projek ini terdiri daripada dua komponen utama yang saling melengkapi:

1. **Dashboard Interaktif Python (Streamlit)** — alat visualisasi data interaktif
2. **Artikel Akademik (Format Word)** — dokumen formal untuk penerbitan jurnal

Kedua-duanya direka untuk **menyokong satu sama lain**: artikel akademik memberikan kerangka teoretikal dan empirikal, manakala dashboard membolehkan pembaca meneroka data secara mendalam.

---

## 📦 FAIL-FAIL YANG DIBEKALKAN

| Fail | Penerangan | Saiz |
|------|------------|------|
| `app.py` | Aplikasi utama Streamlit | ~30 KB |
| `requirements.txt` | Pakej Python yang diperlukan | < 1 KB |
| `README.md` | Panduan pengguna dashboard | ~3 KB |
| `artikel-akademik.docx` | Draf artikel akademik penuh | ~50 KB |
| `panduan-pelaksanaan.md` | Dokumen ini | ~10 KB |

---

## 🚀 BAHAGIAN 1: DASHBOARD INTERAKTIF

### 1.1 Pemasangan & Penjalanan Tempatan

```bash
# 1. Pastikan Python 3.9+ tersedia
python --version

# 2. Cipta environment maya (disyorkan)
python -m venv venv
source venv/bin/activate   # Linux/Mac
# atau: venv\Scripts\activate  # Windows

# 3. Pasang pakej yang diperlukan
pip install -r requirements.txt

# 4. Jalankan dashboard
streamlit run app.py
```

Dashboard akan dibuka secara automatik di `http://localhost:8501`.

### 1.2 Penerbitan Percuma di Internet

**Pilihan A: Streamlit Community Cloud (Disyorkan untuk akademik)**

1. Cipta akaun GitHub di https://github.com
2. Cipta repository baharu, masukkan `app.py` dan `requirements.txt`
3. Pergi ke https://share.streamlit.io
4. Connect ke GitHub repository anda
5. Pilih `app.py` sebagai main file
6. Klik "Deploy"
7. Dashboard akan tersedia di URL seperti: `https://[nama-anda]-housing-malaysia.streamlit.app`

**Pilihan B: Hugging Face Spaces**

1. Cipta akaun di https://huggingface.co
2. Cipta "Space" baharu, pilih SDK: Streamlit
3. Upload `app.py` dan `requirements.txt`
4. Dashboard akan auto-deploy

### 1.3 Pengembangan Dashboard

Kod telah disusun dalam struktur modular yang memudahkan pengembangan:

```python
# Tambah halaman baharu:
# 1. Tambah dalam senarai radio sidebar (line ~155)
# 2. Tambah blok elif untuk halaman tersebut (line ~700)

# Tukar data:
# - Edit fungsi load_historical_data() (line ~50)
# - Atau muat dari CSV: pd.read_csv('your-data.csv')
```

### 1.4 Penambahbaikan yang Disyorkan

**Untuk versi 2.0:**

- [ ] Sambungan langsung ke API DOSM (data live)
- [ ] Multi-bahasa (BM, English, Mandarin)
- [ ] Eksport laporan PDF dari dashboard
- [ ] Kalkulator "Bila Saya Mampu Beli Rumah?" yang lebih canggih
- [ ] Peta panas (heatmap) negeri dan daerah
- [ ] Forum komen untuk pengguna berkongsi pengalaman
- [ ] Simulator polisi (cth: "Apa jadi kalau cukai progresif diperkenalkan?")

---

## 📄 BAHAGIAN 2: ARTIKEL AKADEMIK

### 2.1 Struktur Artikel

Artikel telah disusun mengikut format jurnal akademik standard:

```
1. Cover Page
2. Abstrak (BM + English)
3. Pengenalan
   ├── Latar Belakang
   ├── Pernyataan Masalah
   ├── Objektif Kajian
   └── Kepentingan Kajian
4. Tinjauan Literatur
   ├── Teori Perumahan
   ├── Konteks Malaysia
   └── Jurang dalam Literatur
5. Metodologi
   ├── Reka Bentuk Kajian
   ├── Sumber Data
   ├── Formula Pengiraan
   └── Limitasi
6. Keputusan dan Penemuan
   ├── Trend 30 Tahun
   ├── Analisis Amortisasi
   ├── Agihan Keuntungan
   ├── Krisis EPF
   └── Implikasi Demografi
7. Perbincangan
8. Cadangan Polisi
9. Kesimpulan
10. Rujukan
11. Lampiran
```

### 2.2 Jurnal yang Disyorkan untuk Penerbitan

**Jurnal Tempatan Malaysia:**

| Jurnal | Indeks | Fokus | URL |
|--------|--------|-------|-----|
| Jurnal Ekonomi Malaysia | Scopus Q3 | Ekonomi & Polisi | http://www.ukm.my/jem |
| Malaysian Journal of Economic Studies | Scopus Q3 | Ekonomi Pembangunan | https://mjes.um.edu.my |
| International Journal of Housing Policy | Scopus Q1 | Polisi Perumahan | https://www.tandfonline.com |
| Habitat International | Scopus Q1, IF 6.8 | Perumahan & Urbanisasi | https://www.sciencedirect.com |

**Jurnal Antarabangsa:**

| Jurnal | IF | Fokus |
|--------|-----|-------|
| Housing Policy Debate | 2.5 | Polisi perumahan |
| Journal of Housing Economics | 2.3 | Ekonomi perumahan |
| Urban Studies | 4.5 | Urbanisasi & sosial |
| International Journal of Urban and Regional Research | 3.0 | Polisi bandar |

### 2.3 Penyesuaian Sebelum Penghantaran

**WAJIB diisi:**

- [ ] Nama penulis (cover page)
- [ ] Afiliasi institusi
- [ ] Email pengarang berkenaan
- [ ] ORCID ID (jika ada)
- [ ] URL dashboard (selepas deploy)

**Disyorkan ditambah:**

- [ ] Acknowledgements (jika ada penaja/penyumbang)
- [ ] Conflict of Interest declaration
- [ ] Data Availability Statement
- [ ] Author Contributions (jika lebih dari seorang penulis)

### 2.4 Penyesuaian Mengikut Jurnal

**Jika jurnal memerlukan format APA 7:**

```
Author, A. (Year). Title. Journal Name, Volume(Issue), pages. https://doi.org/xxx
```

**Jika jurnal memerlukan format Harvard:**

```
Author, A., Year. Title. Journal Name, Volume(Issue), pp.start-end.
```

**Jika jurnal memerlukan format Chicago:**

```
Author, Andrew. "Title." Journal Name vol, no. issue (Year): pages.
```

Rujukan dalam artikel sedia ada perlu diformat semula mengikut keperluan jurnal sasaran.

---

## 🔬 BAHAGIAN 3: STRATEGI PENERBITAN

### 3.1 Timeline Cadangan (6-9 bulan)

```
Bulan 1-2: Penyemakan & Pemurnian
├── Semak data terkini (DOSM, NAPIC mungkin keluarkan data baru)
├── Tambah analisis statistik (regression, correlation)
├── Sahkan dengan rakan akademik (peer review informal)
└── Deploy dashboard ke awan

Bulan 3: Penghantaran ke Jurnal
├── Pilih jurnal sasaran (mulakan dengan 1-2 pilihan)
├── Format mengikut keperluan jurnal
├── Submit melalui sistem online
└── Tunggu maklum balas editor (1-2 minggu)

Bulan 4-6: Peer Review
├── Terima ulasan reviewer
├── Buat penambahbaikan
├── Hantar semula (revision)
└── Iterasi sehingga diterima

Bulan 7-9: Penerbitan
├── Proofread artikel
├── Sahkan format final
├── Penerbitan online & cetak
└── Promosi melalui media sosial akademik
```

### 3.2 Strategi Maksimumkan Impak

**Sebelum Penerbitan:**

1. **Pre-print di ResearchGate atau SSRN** untuk dapatkan maklum balas awal
2. **Bentangkan di seminar akademik** untuk uji idea
3. **Lapor kepada media (The Edge, Malaysiakini)** untuk minat awam

**Selepas Penerbitan:**

1. **Op-ed di akhbar utama** (Berita Harian, The Star, MalaysiaKini)
2. **Wawancara podcast** (BFM, NerveCentre)
3. **Pembentangan di Parlimen atau MPC** jika dapat akses
4. **Diskusi di Twitter/X akademik** dengan hashtag #MalaysianHousing
5. **Kongsi melalui LinkedIn** dengan analisis utama

### 3.3 Pengukuran Impak (KPI)

| Metrik | Target Tahun 1 |
|--------|--------------------|
| Petikan (Google Scholar) | 5-10 |
| Muat turun artikel | 500-1,000 |
| Pengunjung dashboard | 5,000-10,000 |
| Liputan media | 3-5 artikel berita |
| Penyertaan dasar | Sekurangnya 1 forum polisi |

---

## 📚 BAHAGIAN 4: BAHAN SOKONGAN TAMBAHAN

### 4.1 Yang Patut Diperolehi

1. **Data raw dari DOSM** (CSV/Parquet) untuk analisis statistik yang lebih mendalam
2. **Akses ke NAPIC** untuk data hartanah peringkat daerah
3. **Akses akademik ke Bloomberg/Refinitiv** untuk data bank
4. **Software statistik**: R atau Stata untuk pemodelan ekonometrik

### 4.2 Kerjasama yang Disyorkan

| Pihak | Mengapa Bekerjasama |
|-------|-----------------------|
| Khazanah Research Institute (KRI) | Akses data ekonomi, validasi metodologi |
| Bank Negara Malaysia | Data kewangan dan polisi |
| Institute for Democracy and Economic Affairs (IDEAS) | Penyelidikan polisi |
| Penang Institute / Institut Darul Ehsan | Sokongan negeri |
| Universiti tempatan (UKM, UM, USM, UTM) | Penyeliaan akademik |

### 4.3 Bacaan Lanjut yang Disyorkan

**Buku:**
- Piketty, T. (2013). *Capital in the Twenty-First Century*
- Ryan-Collins, J. (2018). *Why Can't You Afford a Home?*
- Henry George (1879). *Progress and Poverty*
- Stiglitz, J. (2012). *The Price of Inequality*

**Laporan:**
- World Bank Malaysia Economic Monitor (terkini)
- Demographia International Housing Affordability Survey (tahunan)
- Khazanah Research Institute - The State of Households series

---

## ⚠️ NOTA PENTING

### Etika Penyelidikan

1. **Sitasi yang tepat**: Setiap data harus dirujuk kepada sumbernya
2. **Transparency**: Buka semua kod dan data (open science)
3. **Tidak fitnah**: Hadkan kritikan kepada sistem, bukan individu
4. **Disclaimer**: Nyatakan bahawa artikel ini ialah analisis akademik, bukan nasihat kewangan

### Sokongan Politik & Kontroversi

Topik ini mungkin menarik perhatian:
- **Sokong**: NGO perumahan, pengguna, generasi muda
- **Mungkin tidak setuju**: Pemaju besar, persatuan bank, pemilik hartanah berbilang

Bersedia dengan:
- Data yang kukuh untuk setiap dakwaan
- Sumber yang boleh disahkan
- Sikap profesional dalam perdebatan

---

## 🤝 SOKONGAN BERTERUSAN

Sekiranya anda memerlukan bantuan lanjut dalam:
- Penambahbaikan dashboard
- Penyemakan artikel
- Analisis statistik tambahan
- Strategi penerbitan

Sila kembali kepada perbincangan ini untuk panduan lanjut.

---

## ✅ CHECKLIST AKHIR

Sebelum penerbitan, pastikan:

### Dashboard
- [ ] Berfungsi tanpa error pada pelayar utama (Chrome, Safari, Firefox)
- [ ] Mobile responsive
- [ ] Data terkini (semak DOSM/NAPIC untuk update)
- [ ] Citations dalam kod (footer, halaman metodologi)
- [ ] Performance optimisation (caching, lazy loading)
- [ ] URL custom (jika boleh)
- [ ] Analytics terpasang (Google Analytics/Plausible)

### Artikel
- [ ] Nama penulis dan afiliasi
- [ ] Abstrak < 250 perkataan
- [ ] Setiap dakwaan ada rujukan
- [ ] Rajah dan jadual jelas dan diberi label
- [ ] Format mengikut jurnal sasaran
- [ ] Proofread oleh sekurang-kurangnya 2 orang
- [ ] Plagiarism check (Turnitin)
- [ ] Bahasa konsisten (BM throughout atau English throughout)

### Etika
- [ ] Conflict of Interest dideclare
- [ ] Data sources transparently cited
- [ ] No personal attacks
- [ ] Constructive criticism only

---

**Selamat menjalankan projek penting ini untuk Malaysia! 🇲🇾**

*"Kajian yang baik bukan sekadar menerangkan masalah, tetapi memberi inspirasi untuk perubahan."*
