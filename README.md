# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Bounty-hun/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Bounty-hun/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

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

- Papan = int Python, satu bit per petak gelap; bitwise ganti loop per petak.
- Tabel langkah/lompat dihitung sekali di awal; pencarian tinggal baca tabel.
- Pion maju ke petak gelap kosong; raja boleh mundur; tangkapan wajib dulu.
- Tangkapan ganda tuntas satu giliran: cek lompatan lanjutan dari petak akhir.
- Alpha-beta memangkas cabang yang tak mengubah hasil akhir.
- Transposition table 262144 entri simpan skor + kedalaman tiap posisi.
- Urutan langkah: tangkapan, lalu killer, lalu skor history tertinggi.
- Killer per kedalaman, history menaikkan bobot langkah yang sering memangkas.
- Quiescence: selama ada tangkapan, pencarian lanjut sampai posisi tenang.
- Iterative deepening menaikkan kedalaman per langkah dalam budget 16000 node.
- Eval: material pion/raja + bonus piece-square berbeda untuk pion dan raja.
- Trade term: unggul material lebih suka menukar, tertinggal menahan tukar.
- Keputusan hanya dari jumlah node terpakai, bukan jam dinding.
- Tanpa waktu, tanpa acak tanpa seed, tanpa masukan selain posisi papan.
- Total main.py 4093 byte, tiga byte di bawah batas 4096.
- Grade-local trial-0: Elo 1044, 4 menang 16 seri 4 kalah vs baseline depth 7,
  hidup 286,4 detik dari batas 360, spare_plies 1136.
