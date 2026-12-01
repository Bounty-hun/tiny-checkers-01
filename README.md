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
