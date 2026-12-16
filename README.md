# spanish-christmas-lottery

[![DOI](https://zenodo.org/badge/github/1499103506.svg)](https://doi.org/10.5281/zenodo.25288409)

Official lists of winning numbers of the Spanish Christmas Lottery
(*Sorteo Extraordinario de Navidad*) from 2007 to 2025.

Each file is the official prize list (*lista oficial de premios*) published by
[Sociedad Estatal Loterías y Apuestas del Estado (SELAE)](https://www.loteriasyapuestas.es).
It contains every winning number, from the main prizes down to the *pedrea*.

The numbers drawn each year are also available in a single CSV file,
[`winning_numbers.csv`](winning_numbers.csv), extracted from the PDFs.

## Contents

```
.
├── extract_winning_numbers.py  # Extracts the winning numbers from the PDFs into a CSV
├── get_all_public_pdfs.sh      # Downloads the publicly available lists (2013–2025)
├── winning_numbers.csv         # Winning numbers extracted from the PDFs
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

## Winning numbers (CSV)

[`winning_numbers.csv`](winning_numbers.csv) contains all the numbers drawn from
the big drum between 2007 and 2025, one row per number:

| Column   | Description                                                        |
|----------|--------------------------------------------------------------------|
| `year`   | Year of the draw                                                   |
| `number` | Winning number, as a 5-digit string with leading zeros (`00000`–`99999`) |
| `prize`  | Prize in euros per *billete* (10 *décimos*)                        |

```csv
year,number,prize
2007,00058,1000
2007,00061,1000
...
```

Rows are sorted by year and then by number. The file is generated from the PDFs
by `extract_winning_numbers.py`, which requires
[`pypdf`](https://pypi.org/project/pypdf/). To regenerate it, for example after
adding a new year to `winning_numbers/`:

```sh
pip install pypdf
python extract_winning_numbers.py
```

Only the numbers that came out of the drum are kept: the 13 major prizes and the
*pedrea*. Prizes that follow from a major prize (approximations, same hundred,
same last two digits) are skipped. The script checks that no number is repeated
and that each year has the expected number of draws: 1,787 until 2010 and 1,807
from 2011 onwards.

## Draws before 2007

According to the same resolution, the lists for draws held before 2007 have not
been digitized. They can only be consulted on-site, by appointment, at SELAE's
*Archivo Histórico-Museo*.

Visiting the archive to digitize the older lists, and adding them to this
repository, may be done in the future.

## Citation

This repository is archived on Zenodo. If you use this data, please cite it. The
DOI [10.5281/zenodo.25288409](https://doi.org/10.5281/zenodo.25288409) always
points to the latest version. Each release also has its own DOI, such as
[10.5281/zenodo.25288410](https://doi.org/10.5281/zenodo.25288410) for version
2026.12. The citation metadata is in [`CITATION.cff`](CITATION.cff), and GitHub
shows it under "Cite this repository".

## License

The original content of this repository (the scripts, this README and
`winning_numbers.csv`) is dedicated to the public domain under
[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). See
[`LICENSE`](LICENSE).

The PDFs in `winning_numbers/` are **not** covered by this dedication. They are
official documents produced by Sociedad Estatal Loterías y Apuestas del Estado
(SELAE), redistributed here unmodified for research and reference purposes. No
rights over them are claimed. The sources of each file are described in
[Sources](#sources).
