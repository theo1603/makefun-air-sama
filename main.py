"""Entri "Apakah semua air sama?" untuk make.fun.

Menulis satu baris jawaban berbahasa Indonesia ke
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; tanpa jaringan, tanpa acak,
deterministik.

Barisnya (118 karakter): tiga air dibedakan lewat tiga kata kerja
sejajar — diminum, direbus, ditahan — lalu punchline-nya membalik:
yang beda bukan airnya, melainkan siapa yang bikin nangis.
Revisi dari draf pertama ("...buat nyuci, ...buat minum, ...buat
nangisin mantan — sama-sama air, beda urusan."): struktur paralel
tiga kata kerja membuat ritmenya lebih rapat, dan penutupnya
menjawab "kenapa" dengan twist yang lebih tajam dan mudah dikutip.
"""

import os

LINE = (
    "Tidak \u2014 air galon diminum, air keran direbus, air mata ditahan: "
    "sama-sama air, yang beda cuma siapa yang bikin nangis."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
