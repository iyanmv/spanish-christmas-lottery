# spanish-christmas-lottery

Official lists of winning numbers of the Spanish Christmas Lottery
(*Sorteo Extraordinario de Navidad*) from 2007 to 2025.

Each file is the official prize list (*lista oficial de premios*) published by
[Sociedad Estatal Loterías y Apuestas del Estado (SELAE)](https://www.loteriasyapuestas.es).
It contains every winning number, from the main prizes down to the *pedrea*.

## Contents

```
.
├── get_all_public_pdfs.sh   # Downloads the publicly available lists (2013–2025)
└── winning_numbers/
    ├── 2007.pdf
    ├── ...
    └── 2025.pdf
```

The PDFs are kept exactly as SELAE distributes them and have only been renamed
to `<year>.pdf`.

## Sources

| Years       | Source                                                         |
|-------------|----------------------------------------------------------------|
| 2013 – 2025 | Publicly available at [loteriasyapuestas.es](https://www.loteriasyapuestas.es) |
| 2007 – 2012 | Obtained through a public information request to the [Spanish Transparency Portal](https://transparencia.gob.es) |

### 2013 – 2025: public download

The lists from 2013 onwards are published on the SELAE website. You can download
them yourself with the included script, which saves them into a `pdfs/` folder:

```sh
./get_all_public_pdfs.sh
```

The script only requires `curl`. To include newer draws, change the year range
in the `for` loop.

### 2007 – 2012: transparency request

The lists from before 2013 are not available on the SELAE website. They were
requested from SELAE under Spain's transparency law
([Ley 19/2013](https://www.boe.es/buscar/act.php?id=BOE-A-2013-12887)) through the
Transparency Portal (file no. `ES_E04996103_2026_EXP_AC2000001216424`).

SELAE granted full access to the lists of the draws from 2007 to 2013 in its
resolution of 10 December 2026, and provided them in PDF format. The 2013 list
returned by SELAE is byte-for-byte identical to the one published on its website.

## Draws before 2007

According to the same resolution, the lists for draws held before 2007 have not
been digitized. They can only be consulted on-site, by appointment, at SELAE's
*Archivo Histórico-Museo*.

Visiting the archive to digitize the older lists, and adding them to this
repository, may be done in the future.

## License

The original content of this repository (the download script and this README)
is dedicated to the public domain under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). See
[`LICENSE`](LICENSE).

The PDFs in `winning_numbers/` are **not** covered by this dedication. They are
official documents produced by Sociedad Estatal Loterías y Apuestas del Estado
(SELAE), redistributed here unmodified for research and reference purposes. No
rights over them are claimed. The sources of each file are described in
[Sources](#sources).
