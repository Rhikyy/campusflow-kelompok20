# Logika CampusFlow (`logika.py`)

File `logika.py` berisi semua aturan dan perhitungan di balik aplikasi CampusFlow. Tampilan di `app.py` hanya memanggil fungsi-fungsi di file ini, jadi perubahan aturan cukup dilakukan di sini.

## 1. Waktu Hari Ini

- `hari_ini()` mengambil tanggal hari ini dengan zona waktu WIB (Asia/Jakarta). Dengan begitu, hitungan sisa hari tidak bergantung pada jam server.

## 2. Model Data Tugas

- Kelas `Task` menyimpan satu aktivitas: ID, judul, mata kuliah/organisasi, deadline, prioritas, estimasi jam, dan status.
- Status hanya boleh `Belum mulai`, `Dikerjakan`, atau `Selesai`. Perubahan status lewat `mark_status()` akan ditolak jika nilainya tidak dikenal.
- `days_remaining()` menghitung selisih hari dari hari ini ke deadline. Nilai negatif berarti sudah terlambat.
- `to_dict()` mengubah tugas menjadi dictionary agar mudah ditampilkan dalam tabel.

### Pewarisan (inheritance)

- `OrganizationTask` adalah turunan dari `Task`. Perbedaannya hanya pada `category_name()`, yang mengembalikan `"Organisasi"` (tugas akademik mengembalikan `"Akademik"`).
- `create_task()` memilih kelas yang sesuai berdasarkan kategori, jadi kode lain tidak perlu tahu jenis objek yang dibuat.

## 3. Validasi Input

- `parse_deadline()` mengubah teks `YYYY-MM-DD` menjadi tanggal. Jika format salah, muncul pesan error.
- `validate_task_data()` memeriksa semua input sebelum disimpan:
  - Judul dan mata kuliah/organisasi tidak boleh kosong.
  - Prioritas harus `Tinggi`, `Sedang`, atau `Rendah`.
  - Kategori harus `Akademik` atau `Organisasi`.
  - Estimasi waktu harus lebih dari 0 jam.

## 4. Urgensi Tugas

`get_urgency()` menentukan label urgensi dengan urutan aturan berikut:

1. Jika status `Selesai`, hasilnya `Selesai`.
2. Jika deadline sudah lewat, hasilnya `Terlambat`.
3. Jika sisa 0 atau 1 hari, hasilnya `Sangat mendesak`.
4. Jika sisa 2 sampai 3 hari, hasilnya `Mendesak`.
5. Jika prioritas `Tinggi`, hasilnya `Perlu perhatian`.
6. Selain itu, hasilnya `Normal`.

## 5. Pengurutan dan Pencarian

- `sort_tasks()` mengurutkan tugas dengan urutan:
  1. Tugas yang belum selesai di atas.
  2. Deadline paling dekat.
  3. Prioritas (Tinggi, lalu Sedang, lalu Rendah).
  4. Judul (abjad).
- `filter_tasks()` menyaring tugas berdasarkan kata kunci (dicocokkan ke judul atau mata kuliah), status, dan kategori. Hasilnya langsung diurutkan dengan `sort_tasks()`.

## 6. Statistik

`calculate_statistics()` menghitung ringkasan untuk dashboard dan analisis:

- Jumlah total, selesai, sedang dikerjakan, dan belum mulai.
- Jumlah tugas terlambat (belum selesai dan deadline sudah lewat).
- Total estimasi jam.
- Tingkat penyelesaian dalam persen: tugas selesai dibagi total tugas, dikali 100.
- Ringkasan per mata kuliah/organisasi: jumlah tugas, jumlah selesai, dan total jam.

## 7. ID Tugas

- `next_task_id()` memberi ID baru dengan menambahkan 1 pada ID terbesar yang ada.
- `find_task_by_id()` mencari satu tugas berdasarkan ID.

## Catatan

Semua logika ini berjalan di memori. Data hilang saat sesi browser berakhir atau halaman di-refresh penuh.
