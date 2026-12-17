
# LAPORAN PRAKTIKUM 10
## IMPLEMENTASI BINARY SEARCH TREE (BST) KUSTOM & SIMULASI BALANCED TREES (AVL ROTATION)

### A. Identitas Mahasiswa

- Mata Kuliah: INF105 - Struktur Data
- Nama: Tasya Kenigora
- NIM: 250403010027
- Kelas: A
- Dosen Pengampu: Abdul Aziz, M.Kom

---

### B. Tujuan Praktikum

1. Memahami implementasi Binary Search Tree dari nol.
2. Mengimplementasikan operasi insert, search, inorder, dan delete.
3. Memahami perbedaan BST seimbang dan Skewed BST.
4. Menghitung Height dan Balance Factor.
5. Memahami mekanisme rotasi AVL.
6. Melakukan pengujian menggunakan unittest.

---

### C. Hasil Praktikum

#### 1. Pengujian BST Dasar

Data yang dimasukkan:

```python
[50, 30, 70, 20, 40, 60, 80]
```

Hasil Inorder Traversal:

```text
[20, 30, 40, 50, 60, 70, 80]
```

Hasil pencarian:

- Search 40 = True
- Search 99 = False

Kesimpulan:

Operasi Inorder Traversal berhasil menghasilkan data secara ascending. Operasi pencarian juga berhasil mengidentifikasi data yang tersedia dan tidak tersedia.

#### 2. Pengujian Delete BST

Penghapusan dilakukan secara bertahap.

**Kasus 1: Menghapus Leaf Node (20)**

```text
[30, 40, 50, 60, 70, 80]
```

**Kasus 2: Menghapus Node dengan Satu Anak (30)**

```text
[40, 50, 60, 70, 80]
```

**Kasus 3: Menghapus Node dengan Dua Anak (50)**

```text
[40, 60, 70, 80]
```

Root baru:

```text
60
```

Kesimpulan:

Operasi delete berhasil menangani ketiga kasus penghapusan. Pada penghapusan simpul dengan dua anak, digunakan In-Order Successor untuk menggantikan simpul yang dihapus.

#### 3. Eksperimen Balanced BST dan Skewed BST

**Balanced BST**

- Data: [40, 20, 60, 10, 30, 50, 70]
- Height = 2
- Balance Factor = 0

**Skewed BST**

- Data: [10, 20, 30, 40, 50, 60, 70]
- Height = 6
- Balance Factor = -6

**Hasil Perbaikan Skewed BST**

- Tinggi sebelum rotasi = 6
- Tinggi setelah satu Left Rotation = 5
- Inorder setelah rotasi = [10, 20, 30, 40, 50, 60, 70]

Kesimpulan:

Balanced BST mempunyai tinggi lebih rendah sehingga operasi pencarian lebih efisien. Skewed BST memiliki bentuk menyerupai linked list sehingga performanya dapat mengalami degradasi menjadi O(N).

Satu kali rotasi kiri berhasil mengurangi tinggi pohon dari 6 menjadi 5 tanpa mengubah urutan data. Namun, pohon tersebut belum sepenuhnya seimbang.

#### 4. Simulasi Rotasi AVL

**Kasus Left-Left (LL)**

Sebelum Right Rotation:

```text
       30
      /
     20
    /
   10
```

Setelah Right Rotation:

```text
       20
      /  \
     10   30
```

**Kasus Right-Right (RR)**

Sebelum Left Rotation:

```text
   10
     \
      20
        \
         30
```

Setelah Left Rotation:

```text
       20
      /  \
     10   30
```

Kesimpulan:

Rotasi AVL mengubah hubungan pointer antarsimpul untuk memperbaiki keseimbangan pohon tanpa merusak aturan Binary Search Tree.

#### 5. Pengujian Otomatis (Unittest)

Perintah yang digunakan:

```bash
python -m unittest test_praktikum_10.py
```

Hasil pengujian:

```text
.....
----------------------------------------------------------------------
Ran 5 tests

OK
```

Kesimpulan:

Seluruh lima pengujian otomatis berhasil dijalankan tanpa kesalahan.

---

### D. Jawaban Pertanyaan Analisis

#### Analisis 1: Mengapa Inorder Traversal menghasilkan urutan ascending?

Inorder Traversal menghasilkan urutan ascending karena Binary Search Tree mempunyai aturan bahwa nilai pada subtree kiri lebih kecil daripada root, sedangkan nilai pada subtree kanan lebih besar daripada root.

Traversal dilakukan dengan urutan Left-Node-Right (LNR), yaitu mengunjungi subtree kiri, simpul induk, kemudian subtree kanan.

Urutan tersebut menyebabkan nilai selalu dikunjungi dari yang terkecil sampai terbesar. Oleh karena itu, Inorder Traversal selalu menghasilkan data secara ascending selama properti BST tetap terjaga, terlepas dari urutan penyisipan datanya.

#### Analisis 2: Di manakah letak In-Order Predecessor dan mengapa tetap menjaga validitas BST?

In-Order Predecessor merupakan simpul dengan nilai terbesar pada subtree sebelah kiri dari simpul yang akan dihapus.

Cara menemukannya adalah dengan berpindah ke anak kiri, kemudian menelusuri anak kanan sampai ditemukan simpul paling kanan.

Penggunaan In-Order Predecessor maupun In-Order Successor tetap menjaga validitas BST karena keduanya merupakan nilai terdekat yang memenuhi aturan pengurutan.

In-Order Successor adalah nilai terkecil pada subtree kanan, sedangkan In-Order Predecessor adalah nilai terbesar pada subtree kiri.

Dengan demikian, properti BST tetap terjaga, yaitu nilai subtree kiri lebih kecil daripada simpul induk dan nilai subtree kanan lebih besar daripada simpul induk.

#### Analisis 3: Mengapa Red-Black Tree lebih banyak digunakan daripada AVL Tree?

Red-Black Tree lebih banyak digunakan pada pustaka standar seperti std::map di C++ dan TreeMap di Java karena memiliki keseimbangan yang baik antara operasi pencarian, penyisipan, dan penghapusan.

AVL Tree memiliki keseimbangan lebih ketat sehingga pencarian dapat sedikit lebih cepat karena tinggi pohonnya cenderung lebih rendah.

Namun, AVL Tree dapat memerlukan lebih banyak operasi rotasi ketika terjadi penyisipan atau penghapusan data.

Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga operasi penyisipan dan penghapusan umumnya membutuhkan penyesuaian struktur yang lebih sedikit.

Oleh karena itu, Red-Black Tree lebih sesuai untuk penggunaan umum yang melibatkan banyak operasi penambahan, penghapusan, dan pencarian data.

---

### E. Dokumentasi Screenshot

#### 1. Hasil Eksekusi Program

Screenshot hasil menjalankan file praktikum_10.py.

![Hasil Program](screenshots/hasil_program.png)

#### 2. Hasil Pengujian Unittest

Screenshot hasil menjalankan file test_praktikum_10.py.

![Hasil Unittest](screenshots/hasil_unittest.png)

#### 3. Struktur Folder VS Code

Screenshot struktur folder praktikum di Visual Studio Code.

![Struktur Folder](screenshots/struktur_folder.png)

#### 4. Repository GitHub

Screenshot repository GitHub setelah seluruh file berhasil diunggah.

![Repository GitHub](screenshots/github_repository.png)

---

### F. Kesimpulan Akhir

Berdasarkan praktikum yang telah dilakukan, Binary Search Tree dapat digunakan untuk menyimpan dan mengelola data secara hierarkis dengan operasi penyisipan, pencarian, penelusuran, dan penghapusan.

Inorder Traversal menghasilkan data secara ascending, sedangkan operasi delete dapat menangani tiga kondisi simpul, yaitu simpul tanpa anak, satu anak, dan dua anak.

Eksperimen menunjukkan bahwa BST yang menerima data terurut dapat mengalami degradasi menjadi Skewed BST dengan kompleksitas O(N). Rotasi AVL dapat memperbaiki keseimbangan struktur pohon dan mempertahankan urutan data.

Seluruh implementasi telah diuji menggunakan unittest untuk memastikan setiap operasi berjalan sesuai dengan fungsinya.