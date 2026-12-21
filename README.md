# CampusFlow — Student Academic Management System

CampusFlow adalah aplikasi web sederhana berbasis Python dan Streamlit untuk membantu mahasiswa mengelola tugas akademik dan aktivitas organisasi.

## Masalah yang diselesaikan
Mahasiswa dapat lupa deadline, kesulitan menentukan prioritas, dan tidak mengetahui progres tugas. CampusFlow menyediakan satu tempat untuk mencatat, mencari, mengelola, dan menganalisis tugas.

## Fitur
1. Dashboard ringkasan tugas dan progres.
2. Tambah tugas akademik maupun organisasi.
3. Pencarian dan filter berdasarkan kata kunci, status, dan kategori.
4. Penentuan urgensi berdasarkan deadline dan prioritas.
5. Ubah status, edit, dan hapus tugas.
6. Analisis penyelesaian dan estimasi beban per mata kuliah/organisasi.

## Struktur folder
```text
CampusFlow/
├── app.py
├── logika.py
├── requirements.txt
└── README.md
```

## Cara menjalankan di komputer
Disarankan menggunakan Python 3.10 atau lebih baru.

```bash
python -m venv .venv
```

Aktifkan virtual environment:

Windows:
```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Pasang dependency dan jalankan:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Aplikasi akan terbuka di browser pada alamat lokal yang ditampilkan Streamlit.

## Deploy ke Streamlit Community Cloud
1. Buat repository GitHub publik.
2. Upload `app.py`, `logika.py`, `requirements.txt`, dan `README.md`.
3. Buka https://share.streamlit.io/ dan masuk dengan GitHub.
4. Pilih repository, branch, dan file utama `app.py`.
5. Klik Deploy.

## Penyimpanan data
Versi contoh ini menyimpan data di `st.session_state`, sesuai ketentuan tugas. Data hanya bertahan selama sesi aplikasi aktif dan bukan database permanen. Untuk demonstrasi, tambahkan beberapa tugas setelah aplikasi dibuka.

## Konsep DDP yang diterapkan
| Konsep | Penerapan |
|---|---|
| Variabel, tipe data, operator | ID integer, estimasi jam float, string, tanggal, selisih deadline, persentase progres |
| Percabangan | Validasi input, kategori tugas, status, urgensi, dan saran |
| Perulangan | Menampilkan tugas, menghitung statistik, menyusun rekap mata kuliah |
| List | `st.session_state.tasks` dan hasil filter |
| Dictionary | Data hasil `to_dict()`, statistik, dan rekap per mata kuliah |
| Fungsi | Validasi, pencarian, pengurutan, statistik, dan pembuatan objek |
| Modul | `app.py` terpisah dari `logika.py` |
| Class dan object | `Task` dan objek tugas |
| Inheritance | `OrganizationTask` mewarisi `Task` dan mengubah `category_name()` |

Inheritance merupakan nilai tambah. Rekursif tidak digunakan karena alur pengelolaan tugas tidak membutuhkan pemanggilan fungsi berulang secara rekursif; perulangan biasa lebih tepat.

## Kasus uji
| Kasus | Input/kondisi | Hasil yang diharapkan |
|---|---|---|
| Tambah valid | Judul dan mata kuliah terisi, tanggal `2026-12-01`, jam 2 | Tugas tersimpan |
| Judul kosong | Judul kosong | Pesan validasi |
| Tanggal salah | `01-12-2026` | Pesan format tanggal |
| Estimasi nol | 0 jam | Pesan validasi |
| Deadline lewat | Deadline sebelum hari ini | Urgensi Terlambat |
| Tandai selesai | Status diubah menjadi Selesai | Statistik selesai bertambah |
| Cari tugas | Kata kunci cocok dengan judul/mata kuliah | Hanya hasil yang cocok ditampilkan |
| Hapus tugas | Pilih tugas lalu hapus | Tugas tidak lagi ada di daftar |

## Pembagian tugas kelompok (contoh 4 orang)
- Raga Sambang Kumara — Analisis masalah, kebutuhan pengguna, proposal, flowchart/pseudocode.
- Naufal Henry Putra — Model `Task`, inheritance, validasi dan fungsi logika di `logika.py`.
- Habibi Mudzakir — Antarmuka Streamlit dan integrasi di `app.py`.
- Rhiky Setiawan — Pengujian, README, GitHub, deploy, dan slide presentasi.

Setiap anggota tetap harus menulis minimal satu fungsi atau class dan memahami seluruh aplikasi. Sesuaikan pembagian ini dengan kontribusi nyata kelompok.

## Penggunaan AI dan referensi
AI digunakan sebagai pendamping untuk menyusun contoh awal struktur proyek, memberi ide fitur, dan membantu memahami implementasi. Kelompok wajib membaca, menguji, mengubah sesuai kebutuhan, dan mampu menjelaskan setiap bagian kode. Cantumkan penggunaan AI ini sesuai ketentuan dosen.

Dokumentasi resmi: https://docs.streamlit.io/
