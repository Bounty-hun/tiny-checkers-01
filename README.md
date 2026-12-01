# tiny-checkers-01

Engine English draughts (checkers) Python murni, ≤4096 byte, untuk bounty
make.fun `tiny-checkers-01`.

- Bitboard (int Python), tabel STEP/JUMP precomputed
- Alpha-beta + transposition table 2^18, killer + history, quiescence
  (tangkapan paksa), iterative deepening dengan budget node tetap 16000
- Eval cermin house: material + piece-square + trade term
- Deterministik: tanpa jam, tanpa random tak berseed

Jalankan: `MAKEFUN_ENV_URL=<url> python3 main.py`

Lisensi: MIT

## Cara kerja engine

- Papan direpresentasikan sebagai bilangan bulat Python, satu bit per petak
  gelap; operasi bitwise menggantikan loop per petak saat menguji langkah.
- Dua tabel lompat dan langkah biasa dihitung sekali di awal, sehingga
  pencarian hanya membaca tabel dan tidak membangun arah gerak berulang.
- Pion hanya maju ke petak gelap kosong di depannya, sedangkan raja boleh
  bergerak mundur; penangkapan wajib diambil sebelum langkah biasa.
- Rangkaian tangkapan ganda diselesaikan dalam satu giliran: sesudah melompat,
  mesin memeriksa lagi dari petak pendaratan apakah ada lompatan lanjutan.
- Pencarian memakai alpha-beta dengan pemangkasan jendela, jadi cabang yang
  tidak bisa mengubah hasil dipotong tanpa mengubah nilai akhir.
- Transposition table berisi 262144 entri dan menyimpan skor plus kedalaman
  terbaik tiap posisi, sehingga posisi yang terulang tidak dihitung ulang.
- Urutan langkah didahulukan untuk tangkapan, lalu langkah pembunuh (killer)
  dari saudara sebelumnya, lalu langkah dengan skor history tertinggi.
- Killer moves dicatat per kedalaman, history menaikkan bobot langkah yang
  berulang kali memangkas, dan keduanya hanya mengurutkan, bukan mengubah skor.
- Quiescence memperdalam posisi yang masih gaduh: selama ada tangkapan yang
  tersedia, pencarian berlanjut sampai posisi tenang sebelum dievaluasi.
- Iterative deepening menaikkan kedalaman selangkah demi selangkah dalam
  anggaran node 16000, jadi setiap kedalaman memakai hasil kedalaman sebelumnya.
- Evaluasi memakai nilai material dasar pion dan raja, ditambah bonus posisi
  dari tabel piece-square yang berbeda untuk pion dan raja.
- Trade term menyesuaikan nilai tukar: unggul material membuat mesin lebih
  suka menukar, tertinggal membuatnya menahan pertukaran.
- Semua keputusan hanya bergantung pada jumlah node yang sudah dipakai,
  bukan jam dinding, jadi dua kali jalan menghasilkan langkah yang sama.
- Tanpa pemanggilan waktu, tanpa angka acak tanpa seed, dan tanpa masukan
  dari luar selain posisi papan dari environment.
- Total main.py 4093 byte, tiga byte di bawah batas 4096, termasuk komentar
  dan baris kosong yang masih tersisa di dalam file.
- Grade-local trial-0: Elo 1044, skor 4 menang 16 seri 4 kalah melawan
  baseline house depth 7, waktu hidup 286,4 detik dari batas 360 detik.
- Sisa margin 1136 spare plies pada trial tersebut, artinya pencarian
  hampir tidak pernah kehabisan anggaran node di tengah langkah.
