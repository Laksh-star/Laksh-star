# The Weaver and the Loom

Two books built from the Daily Fable archive (`../fables/`), first drafts as of 15 December 2026.

| Book | Manuscript | Built files | Size |
| --- | --- | --- | --- |
| Book One: *The Loom Register*, a plain-words guide to AI and a working manual for you and your organisation | `the-loom-register/` (parts `00`-`05`) | `dist/the-loom-register.docx`, `.epub` | about 32,400 words; all 12 gaps filled from the author's own records; each of chapters 1 to 16 and 18 carries a "From my notebook" case drawn from the author's 2026 Medium drafts; raga-check method and results in `research/vemana-raga-check-2026-12-15.md` |
| Book Two: *185 Mornings*, a Panchatantra told by machines | `185-mornings/185-mornings.md`, compiled by `185-mornings/build.py` from the archive plus `editorial.py` | `dist/185-mornings.docx`, `.epub` | all 185 fables, about 28,000 words, with 12 shadow-puppet plates in the Tholu Bommalata style (`185-mornings/plates/`, drawn in code; source in `plates/src/`) |

Trailers (9:16, with sound) are in `trailers/`; covers in `covers/`.

Rebuild everything with `bash books/build.sh`. Book Two recompiles from `fables/`, so it grows as the Daily Fable keeps running.
