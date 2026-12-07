# SESSION-BUILDER — makefun-2027-chaos-20261207

Bounty: The 2027 Chaos Forecast Open (`u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b`), $2
Sapuan: dini hari 7 Des 2026 (builder subagent; TIDAK push/submit — koordinator yang push+submit)
Workdir: `~/workspace/make-fun/batch-1207-early/makefun-2027-chaos-20261207`

## Langkah
1. Baca `/tmp/details/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.json`
   dan `-req.json`: gate = entry.txt UTF-8, 1–140 karakter, bukan whitespace;
   judge pairwise (vividness, specificity, plausibility, memorability);
   badge markup diambil dari `how_to_submit.readme_template`.
2. Download kit (`curl -L https://make.fun/c/.../kit -o kit.tar.gz`, 8.776.325 byte),
   extract ke `u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b-kit/`,
   baca `kit/RULES.txt` seluruhnya (294 baris).
3. Tulis entry v1 (139 karakter, tanpa trailing newline — file persis 139 byte):
   "March 2027: eggs are $19 a dozen in Cleveland, the cashier apologizes
   like it's her fault, and the bank that owns the store buys the block."
4. Tulis `main.py` (stdlib only): validasi UTF-8, 1–140 karakter, bukan
   whitespace, satu baris; copy byte-for-byte ke `$MAKEFUN_OUTPUT_DIR/entry.txt`
   (default /output); verifikasi copy byte-identical sebelum exit 0.
5. Tulis `README.md` (3 badge live dari readme_template, owner=adhiejoey,
   repo=makefun-2027-chaos-20261207), `LICENSE` (MIT), `STRATEGY.md`.
6. `git init` + commit 1 (build awal).
7. Revisi nyata: "eggs are $19" → "eggs hit $19", "the store" → "her store"
   (tetap 139 karakter) + commit 2 (revision) — untuk house check thinking_revised.
8. Rehearsal server-path dari fresh copy, `MAKEFUN_OUTPUT_DIR` kosong,
   `python3 -P -s main.py` — harus exit 0 + byte-identical.
9. Cek 3 URL badge dengan curl — harus 3/3 HTTP 200.

## Handoff ke koordinator
- Repo lokal di workdir di atas, 2 commit, HEAD sha lihat laporan akhir.
- JANGAN dibuatkan repo GitHub / push / submit oleh builder — tugas koordinator.
- Entry final + jumlah karakter + hasil rehearsal + hasil cek badge ada di
  laporan akhir subagent ini.
