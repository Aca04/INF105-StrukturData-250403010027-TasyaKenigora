# MODUL PRAKTIKUM 11
## PEMODELAN GRAF (ADJACENCY MATRIX & LIST) DAN ALGORITMA TRAVERSAL (BFS & DFS)

### A. Identitas Mahasiswa

 **Nama:** Tasya Kenigora
 **NIM:** 250403010027
 **Kelas:** A
 **Mata Kuliah:** Struktur Data
 **Dosen Pengampu:** Abdul Aziz, M.Kom

### B. Tujuan Praktikum

Praktikum ini bertujuan untuk memahami pemodelan graf menggunakan Adjacency Matrix dan Adjacency List, mengimplementasikan algoritma Breadth-First Search (BFS) dan Depth-First Search (DFS), serta menerapkan deteksi siklus dan pencarian jalur terpendek menggunakan BFS.

### C. Hasil Implementasi Program

Program telah dibuat menggunakan bahasa pemrograman Python dengan beberapa komponen, yaitu:

**1. GraphMatrix untuk merepresentasikan graf menggunakan matriks dua dimensi.
**2. GraphList untuk merepresentasikan graf menggunakan daftar ketetanggaan.
**3. BFS untuk melakukan penelusuran graf berdasarkan tingkat kedekatan.
**4. DFS untuk melakukan penelusuran graf secara mendalam.
**5. Cycle Detection untuk mendeteksi keberadaan siklus pada graf tak berarah.
**6. Shortest Path BFS untuk mencari jalur dengan jumlah sisi paling sedikit.

### D. Dokumentasi Hasil Eksekusi

**1. Hasil GraphMatrix**

![Hasil BFS DFS](screenshots/hasil_bsf_dfs.png)

**2. Hasil GraphList, BFS, dan DFS**

![Hasil BFS DFS](screenshots/hasil_bsf_dfs.png)

**3. Hasil Cycle Detection dan Shortest Path**

![Hasil Cycle Detection](screenshots/hasil_cycle_detection.png)

**4. Hasil Pengujian Unittest**

![Hasil Unittest](screenshots/hasil_unittest.png)

### E. Jawaban Pertanyaan Analisis

**1. Mengapa Adjacency Matrix pada graf tak berarah memiliki pola simetris terhadap diagonal utama? Mengapa pola tersebut berubah jika directed=True diaktifkan?**

Pada graf tak berarah (undirected), matriks memiliki pola simetris terhadap diagonal utama karena hubungan antara dua simpul berlaku dua arah. Artinya, apabila simpul 0 terhubung dengan simpul 1, maka simpul 1 juga terhubung dengan simpul 0. Oleh karena itu, nilai pada posisi baris 0 kolom 1 akan sama dengan nilai pada baris 1 kolom 0.

Berbeda dengan graf berarah (directed), hubungan antarsimpul memiliki arah tertentu. Jika terdapat hubungan dari simpul 0 menuju simpul 1, belum tentu terdapat hubungan dari simpul 1 menuju simpul 0. Hal tersebut menyebabkan nilai pada kedua posisi matriks tidak harus sama sehingga pola simetrinya tidak selalu terbentuk.

**2. Mengapa perintah visited.add(neighbor) pada BFS wajib dilakukan saat neighbor dimasukkan ke dalam queue (enqueue), bukan saat dikeluarkan (dequeue)?**

Perintah visited.add(neighbor) harus dilakukan ketika simpul dimasukkan ke dalam queue agar simpul tersebut langsung ditandai sebagai sudah dikunjungi. Hal ini penting karena dalam graf, satu simpul bisa memiliki hubungan dengan beberapa simpul lainnya.

Jika penandaan baru dilakukan ketika simpul dikeluarkan dari antrean, simpul yang sama masih berpeluang dimasukkan berkali-kali oleh tetangga yang berbeda. Akibatnya, antrean menjadi tidak efisien dan proses penelusuran dapat melakukan pekerjaan berulang.

Dengan menandai simpul ketika enqueue, setiap simpul hanya dimasukkan ke dalam antrean satu kali. Cara ini membuat proses BFS lebih teratur, menghindari pengulangan, dan membantu menjaga kompleksitas waktu BFS sebesar O(V + E) pada representasi Adjacency List.

**3. Mengapa algoritma BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi (unweighted shortest path), sedangkan DFS tidak menjamin hal tersebut?**

BFS dapat menemukan jalur terpendek berdasarkan jumlah sisi karena algoritma ini melakukan penelusuran secara bertahap berdasarkan tingkat kedekatan dari simpul awal. BFS akan mengunjungi seluruh simpul yang memiliki jarak satu sisi terlebih dahulu, kemudian dilanjutkan ke simpul yang berjarak dua sisi, tiga sisi, dan seterusnya.

Dengan urutan tersebut, ketika BFS pertama kali mencapai simpul tujuan, jalur yang ditemukan merupakan jalur dengan jumlah sisi paling sedikit.

Sementara itu, DFS melakukan penelusuran secara mendalam pada satu cabang terlebih dahulu sebelum kembali dan mencoba cabang lainnya. Karena tidak mempertimbangkan urutan jarak dari simpul awal, DFS bisa menemukan jalur yang lebih panjang terlebih dahulu meskipun terdapat jalur lain yang lebih pendek. Oleh karena itu, DFS tidak menjamin jalur terpendek.

### F. Analisis Kompleksitas dan Penggunaan Memori

**1. Adjacency Matrix**

Adjacency Matrix membutuhkan ruang penyimpanan sebesar O(V²), karena setiap simpul memiliki kemungkinan hubungan dengan seluruh simpul lainnya. Kelebihannya adalah pemeriksaan hubungan dua simpul dapat dilakukan dalam waktu O(1).

**2. Adjacency List**

Adjacency List membutuhkan ruang penyimpanan sebesar O(V + E), karena hanya menyimpan simpul dan hubungan yang benar-benar terdapat pada graf. Representasi ini lebih hemat memori untuk graf yang memiliki sedikit sisi.

**3. BFS dan DFS**

BFS dan DFS menggunakan Adjacency List memiliki kompleksitas waktu O(V + E), karena setiap simpul dan sisi diperiksa paling banyak dalam proses penelusuran. Keduanya membutuhkan ruang tambahan O(V) untuk menyimpan visited set dan struktur pendukung.

**4. Shortest Path BFS**

Shortest Path BFS menggunakan antrean untuk menyimpan jalur yang sedang diperiksa. Algoritma ini menjamin jalur dengan jumlah sisi paling sedikit pada graf tidak berbobot.

### G. Kesimpulan

Berdasarkan praktikum yang telah dilakukan, dapat disimpulkan bahwa graf dapat direpresentasikan menggunakan Adjacency Matrix maupun Adjacency List. Kedua representasi tersebut memiliki karakteristik dan penggunaan memori yang berbeda. Adjacency Matrix lebih mudah digunakan untuk memeriksa hubungan antarsimpul, sedangkan Adjacency List lebih hemat memori untuk graf yang jarang memiliki hubungan.

Selain itu, algoritma BFS dan DFS memiliki cara kerja yang berbeda dalam melakukan penelusuran graf. BFS menelusuri simpul berdasarkan tingkat kedekatan, sedangkan DFS menelusuri graf secara mendalam. Penggunaan visited set sangat penting untuk mencegah pengulangan simpul. Melalui praktikum ini, juga dapat dipahami bagaimana mendeteksi siklus dan mencari jalur terpendek menggunakan BFS.

### H. Pengujian Program

Pengujian dilakukan menggunakan perintah:

`python -m unittest test_praktikum_11.py`

Hasil pengujian akan didokumentasikan setelah seluruh pengujian berhasil dijalankan.

### I. Repository GitHub

Tautan repositori: [https://github.com/Aca04/INF105-StrukturData-250403010027-TasyaKenigora.git]


