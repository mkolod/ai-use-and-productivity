#!/bin/sh
# Build the paper PDF (appendix included; pandoc + tectonic). Run from this directory.
# Layout follows the companion paper's SSRN preprint LaTeX (ssrn_template.tex); ssrn.lua typesets tables, captions,
# subscripts and the reference list without changing any text.
set -e
pandoc ai_use_and_productivity.md --lua-filter=ssrn.lua --template=ssrn_template.tex -s -o ai_use_and_productivity.pdf --pdf-engine=tectonic
