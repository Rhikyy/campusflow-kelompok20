# Rancangan Algoritma CampusFlow

## Struktur data
- `tasks`: list berisi objek `Task` atau `OrganizationTask`.
- Setiap objek memiliki `task_id`, `title`, `course`, `deadline`, `priority`, `estimated_hours`, dan `status`.
- `course_summary`: dictionary dengan nama mata kuliah/organisasi sebagai key dan jumlah tugas, jumlah selesai, serta estimasi jam sebagai value.

## Rancangan class
- `Task`: entitas tugas umum. Method: `days_remaining()`, `mark_status()`, `category_name()`, `to_dict()`.
- `OrganizationTask(Task)`: class turunan untuk aktivitas organisasi; menggunakan ulang atribut dan method induk serta mengubah hasil `category_name()`.

## Pseudocode: tambah tugas
```text
MULAI
  Baca judul, mata kuliah, deadline, kategori, prioritas, estimasi jam
  Validasi judul dan mata kuliah tidak kosong
  Validasi format tanggal
  Validasi estimasi jam lebih dari nol
  JIKA semua valid
    Tentukan ID berikutnya
    Buat objek sesuai kategori
    Tambahkan objek ke list tasks
    Tampilkan pesan berhasil
  JIKA TIDAK
    Tampilkan pesan kesalahan
SELESAI
```

## Pseudocode: hitung statistik
```text
MULAI
  Inisialisasi total, selesai, dikerjakan, belum mulai, terlambat = 0
  UNTUK setiap tugas dalam tasks
    Tambahkan estimasi jam ke total jam
    Periksa status dan tambahkan penghitung yang sesuai
    JIKA tugas belum selesai dan deadline sudah lewat
      Tambahkan penghitung terlambat
    Perbarui dictionary rekap berdasarkan mata kuliah
  HITUNG persentase selesai
  Kembalikan dictionary statistik
SELESAI
```

## Pseudocode: filter tugas
```text
MULAI
  Buat list hasil kosong
  UNTUK setiap tugas
    Periksa kata kunci pada judul atau mata kuliah
    Periksa status dan kategori
    JIKA semua filter cocok
      Tambahkan tugas ke list hasil
  Urutkan hasil berdasarkan status dan deadline
  Kembalikan hasil
SELESAI
```

## Alur aplikasi
1. Pengguna membuka aplikasi dan memilih halaman dari navigasi.
2. Dashboard membaca list tugas di `st.session_state`.
3. Pengguna dapat menambahkan tugas melalui form.
4. Modul `logika.py` memvalidasi input dan membuat objek.
5. Halaman pengelolaan memfilter, mengubah status, mengedit, atau menghapus objek.
6. Halaman analisis memanggil fungsi statistik dan menampilkan rekap.
