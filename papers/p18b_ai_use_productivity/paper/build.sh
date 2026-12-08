#!/bin/sh
# Build the P18b paper PDF (appendix included; pandoc + tectonic). Run from this directory.
set -e
pandoc p18b_paper.md --lua-filter=math_blocks.lua -H preamble.tex -V fontsize=11pt -V colorlinks=true -V geometry:margin=0.75in -s -o p18b_paper.pdf --pdf-engine=tectonic
