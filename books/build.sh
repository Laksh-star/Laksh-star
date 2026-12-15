#!/usr/bin/env bash
# Build both books: Markdown manuscripts, then DOCX and EPUB with pandoc.
# Usage: bash books/build.sh   (from the repository root or anywhere)
set -euo pipefail
cd "$(dirname "$0")"

# Book One: join the parts in order
cat the-loom-register/0*.md > the-loom-register/the-loom-register.md
# Book Two: compile from the fables archive
python3 185-mornings/build.py

mkdir -p dist
pandoc the-loom-register/the-loom-register.md -o dist/the-loom-register.docx \
  --metadata title="The Loom Register" --metadata author="Lakshmi Narayana U" --toc --toc-depth=1
pandoc the-loom-register/the-loom-register.md -o dist/the-loom-register.epub \
  --metadata title="The Loom Register" --metadata author="Lakshmi Narayana U" --metadata lang=en-IN \
  --epub-cover-image=covers/the-loom-register.png --toc --toc-depth=1 --split-level=1
pandoc 185-mornings/185-mornings.md -o dist/185-mornings.docx --resource-path=185-mornings \
  --metadata title="185 Mornings" --metadata author="Lakshmi Narayana U (editor)" --toc --toc-depth=1
pandoc 185-mornings/185-mornings.md -o dist/185-mornings.epub --resource-path=185-mornings \
  --metadata title="185 Mornings" --metadata author="Lakshmi Narayana U (editor)" --metadata lang=en-IN \
  --epub-cover-image=covers/185-mornings.png --toc --toc-depth=1 --split-level=1
ls -la dist
