#!/bin/sh
# Build the P18b paper and supplement PDFs (pandoc + tectonic). Run from this directory.
set -e
for d in p18b_paper p18b_supplement; do
  [ -f $d.md ] || continue
  pandoc $d.md --lua-filter=math_blocks.lua -H preamble.tex -V fontsize=11pt -V colorlinks=true -s -o $d.tex
  tectonic -X compile $d.tex
done
