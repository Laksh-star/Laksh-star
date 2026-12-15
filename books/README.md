# The Weaver and the Loom

Two books built from the Daily Fable archive (`../fables/`), first drafts as of 14 December 2026.

| Book | Manuscript | Built files | Size |
| --- | --- | --- | --- |
| Book One: *The Loom Register*, a plain-words guide to AI and a working manual for you and your organisation | `the-loom-register/` (parts `00`-`05`) | `dist/the-loom-register.docx`, `.epub` | about 23,100 words; 11 of 12 gaps filled from the author's own records; one gap marked **[TK: ...]** (raga-check results) remains |
| Book Two: *185 Mornings*, a Panchatantra told by machines | `185-mornings/185-mornings.md`, compiled by `185-mornings/build.py` from the archive plus `editorial.py` | `dist/185-mornings.docx`, `.epub` | all 185 fables, about 27,900 words |

Trailers (9:16, with sound) are in `trailers/`; covers in `covers/`.

Rebuild everything with `bash books/build.sh`. Book Two recompiles from `fables/`, so it grows as the Daily Fable keeps running.
