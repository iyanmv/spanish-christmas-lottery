#!/bin/bash
set -euo pipefail

if ! command -v curl >/dev/null 2>&1; then
    echo "Error: curl is not installed" >&2
    exit 1
fi

mkdir -p pdfs

for year in {2013..2026}; do
    echo "=> Downloading lotery results from $year"
    curl \
        --silent \
        --location \
        --output pdfs/$year.pdf \
        --user-agent "Mozilla/5.0 (X11; Linux x86_64; rv:146.0) Gecko/20100101 Firefox/146.0" \
        --header "Accept-Encoding: gzip, deflate, br, zstd" \
        --header "Accept-Language: en-US,en;q=0.5" \
        https://www.loteriasyapuestas.es/f/loterias/documentos/Loter%C3%ADa%20Nacional/listas%20de%20premios/SM_LISTAOFICIAL.A$year.S102.pdf
done
