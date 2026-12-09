#!/bin/sh
# Build the P18b paper PDF (appendix included; pandoc + tectonic). Run from this directory.
# Layout follows the P18 SSRN preprint's LaTeX (ssrn_template.tex); ssrn.lua typesets tables, captions,
# subscripts and the reference list without changing any text.
set -e
pandoc p18b_paper.md --lua-filter=ssrn.lua --template=ssrn_template.tex -s -o p18b_paper.pdf --pdf-engine=tectonic
