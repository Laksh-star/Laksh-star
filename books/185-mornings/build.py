#!/usr/bin/env python3
"""Compile Book Two, 185 Mornings, from the fables/ archive plus editorial.py.
Usage: python3 build.py   ->  writes 185-mornings.md beside this file."""
import collections
import datetime as dt
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import editorial as ed  # noqa: E402

FABLES = HERE.parent.parent / 'fables'
THEMES = {'AI & technology': 'ai', 'leadership & management': 'lead',
          'cinema & storytelling': 'cine', 'the Panchatantra tradition': 'panch'}


def parse(path):
    s = path.read_text(encoding='utf-8')
    lines = s.splitlines()
    title = lines[0][2:].strip()
    meta = lines[2]
    theme = re.match(r'^\*([^*]+)\*', meta).group(1)
    teller = re.search(r'told by ([A-Za-z0-9.\- ]+?)(?: \(|$)', meta).group(1).strip()
    ann = next((l[2:].strip() for l in lines if l.startswith('> ')), None)
    moral = re.search(r'\*\*Moral:\*\* (.*)', s).group(1).strip()
    body = [l for l in lines[3:] if l and not l.startswith('> ') and not l.startswith('**Moral')]
    return dict(date=path.stem, title=title, theme=THEMES[theme], teller=teller,
                ann=ann, text=' '.join(body).strip(), moral=moral)


def character(title):
    t = title.lower()
    for k in ['weaver', 'loom', 'heron', 'owl', 'captain', 'peacock', 'crow', 'lantern',
              'projectionist', 'projector', 'mirror', 'director', 'filmmaker', 'influencer']:
        if k in t:
            return {'loom': 'weaver', 'projector': 'projectionist'}.get(k, k)
    return 'other'


OPENERS = {'2026-06-17': 1, '2026-08-16': 2, '2026-07-31': 3, '2026-11-04': 3, '2026-12-02': 4, '2026-10-07': 5,
           '2026-10-15': 6, '2026-10-19': 7, '2026-12-14': 8, '2026-09-09': 9, '2026-06-18': 10, '2026-07-24': 11,
           '2026-06-14': 12, '2026-12-01': 13, '2026-06-16': 14, '2026-06-20': 15, '2026-06-23': 16,
           '2026-07-09': 17, '2026-08-06': 18}


def chapter(f):
    """Book One chapter that puts this fable to work."""
    if f['date'] in OPENERS:
        return OPENERS[f['date']]
    t = f['title'].lower()
    rules = [
        ('oracle', 5), ('clockwork shepherd', 6), ('cartographer and her', 7), ('merchant', 8),
        ('mill', 9), ('clockwork crow', 3), ('heron', 10), ('owl', 11), ('stag', 11),
        ('captain', 12), ('tortoise who held', 12), ('director and the forking', 11),
        ('director who loved maybe', 10), ('compiler', 18),
        ('charging cable', 14), ('smartphone', 15), ('streaming box', 15), ('algorithmic well', 14),
        ('peacock', 13), ('influencer', 13), ('crow', 14),
        ('lantern', 16), ('shadow', 16), ('mirror', 17), ('projection', 17), ('projector', 17),
    ]
    if f['theme'] == 'ai':
        for k, n in rules[:6]:
            if k in t:
                return n
        m = f['moral'].lower()
        if 'pause' in m or 'stop' in m or 'ask' in m:
            return 3
        if 'instruction' in m or 'silence' in m:
            return 4
        if 'forget' in m or 'practic' in m or 'skill' in m or 'craft' in m or 'memory' in m:
            return 9
        if 'teach' in m or 'beautiful' in m or 'perfection' in m:
            return 2
        return 1
    for k, n in rules[6:]:
        if k in t:
            return n
    return {'lead': 10, 'cine': 18, 'panch': 13}[f['theme']]


CH_TITLES = {1: 'The loom that wove grey', 2: 'You never told me what beautiful meant', 3: 'Teach it when to stop',
             4: 'The last instruction', 5: 'The road learnt from a rumour', 6: 'The iron dog', 7: 'When the river moves',
             8: 'The clerk who emptied the shop', 9: "The grandmother's pattern", 10: 'The heron who waited for clearer water',
             11: 'The owl who called more meetings', 12: 'The captain who loved the harbour', 13: "The peacock's followers",
             14: 'The crow and the charging cable', 15: 'The crow and the smartphone', 16: 'The lamp behind the screen',
             17: 'The raga test', 18: 'The story you fear to tell'}


def nice_date(d):
    x = dt.date.fromisoformat(d)
    return f"{x:%A} {x.day} {x:%B %Y}"


# Twelve shadow-puppet plates (Tholu Bommalata style, drawn in code); each sits before
# the first fable with its title, except XI (Book V) and XII (Afterword).
PLATES = {
    'The Weaver and the Loom': (1, 'The weaver and the loom'),
    'The Clockwork Shepherd and the Sleeping Wolf': (2, 'The iron dog and the wolf'),
    'The Heron Who Waited for Clearer Water': (4, 'The heron who waited for clearer water'),
    'The Owl Who Called More Meetings': (5, 'The owl who called more meetings'),
    'The Captain Who Loved the Harbor': (3, 'The captain who loved the harbour'),
    'The Lantern and the Shadow': (6, 'The lantern and the shadow'),
    'The Filmmaker and the Honest Mirror': (7, 'The filmmaker and the honest mirror'),
    "The Peacock's Followers": (10, "The peacock's followers"),
    'The Crow and the Charging Cable': (8, 'The crow and the charging cable'),
    'The Crow and the Smartphone': (9, 'The crow and the smartphone'),
}
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']
_placed = set()


def plate(n, caption):
    return f"![Plate {ROMAN[n - 1]}. {caption}](plates/plate-{n:02d}.jpg)\n"


def maybe_plate(f):
    hit = PLATES.get(f['title'])
    if hit and f['title'] not in _placed:
        _placed.add(f['title'])
        return plate(*hit)
    return ''


def render_fable(f):
    out = [f"## {f['title']}", '', f"*{f['teller']} · {nice_date(f['date'])}*", '']
    if f['ann']:
        out += [f"> {f['ann']}", '']
    out += [f['text'], '', f"**Moral:** {f['moral']}", '']
    if f['date'] in ed.NOTES:
        out += [f"*Editor's note.* {ed.NOTES[f['date']]}", '']
    n = chapter(f)
    out += [f"<small>Put it to work: *The Loom Register*, chapter {n}, “{CH_TITLES[n]}”.</small>", '', '---', '']
    return '\n'.join(out)


def main():
    fs = [parse(p) for p in sorted(FABLES.glob('2026-*.md'))]
    by = collections.defaultdict(list)
    for f in fs:
        by[f['theme']].append(f)
    parts = [ed.TITLE_PAGE]
    parts.append('## Contents\n\n' + '\n'.join([
        '- A note before the fables',
        f"- Book I. The Weaver and the Loom ({len(by['ai'])} fables)",
        f"- Book II. The Heron, the Owl and the Captain ({len(by['lead'])} fables)",
        f"- Book III. The Lantern and the Mirror ({len(by['cine'])} fables)",
        f"- Book IV. The Peacock and the Crow ({len(by['panch'])} fables)",
        '- Book V. Variations and Silences',
        '- Afterword: write your own',
        '- Appendix A. The tellers and their announcements',
        '- Appendix B. The ledger of 185 mornings',
    ]) + '\n\n---\n')
    parts.append(ed.INTRO + '\n---\n')
    for key in ['ai', 'lead', 'cine', 'panch']:
        parts.append(ed.BOOK_INTROS[key] + '\n---\n')
        parts += [maybe_plate(f) + render_fable(f) for f in by[key]]

    # Book V
    parts.append(ed.BOOK5_INTRO)
    parts.append(plate(11, 'The empty screen'))
    titles = collections.Counter(f['title'] for f in fs)
    for t in ['The Weaver and the Loom', 'The Lantern and the Shadow', "The Peacock's Followers",
              'The Owl Who Called More Meetings', 'The Captain and the Crossroads']:
        rows = [f for f in fs if f['title'] == t]
        parts.append(f"### “{t}”, told {len(rows)} times\n\n| Date | Teller | Moral |\n| --- | --- | --- |\n" +
                     '\n'.join(f"| {dt.date.fromisoformat(f['date']).day} {dt.date.fromisoformat(f['date']):%B} | {f['teller']} | {f['moral']} |" for f in rows) + '\n')
    parts.append(ed.SILENCES)
    # teller's index
    tellers = ['claude-fable-5', 'Opus 4.8', 'Sonnet 4.6', 'Haiku 4.5']
    chars = collections.defaultdict(collections.Counter)
    for f in fs:
        chars[character(f['title'])][f['teller']] += 1
    order = sorted(chars, key=lambda c: -sum(chars[c].values()))
    names = {'other': 'Others (a mill, an oracle, a stag, a tortoise and more)'}
    rows = '\n'.join(f"| {names.get(c, c.capitalize())} | " + ' | '.join(str(chars[c][t] or '') for t in tellers) +
                     f" | {sum(chars[c].values())} |" for c in order)
    totals = collections.Counter(f['teller'] for f in fs)
    parts.append("## The teller's index\n\nWhich model told which character, by the first character named in each title.\n\n"
                 "| Character | Fable 5 | Opus 4.8 | Sonnet 4.6 | Haiku 4.5 | All |\n| --- | --- | --- | --- | --- | --- |\n"
                 + rows + '\n| **All fables** | ' + ' | '.join(f"**{totals[t]}**" for t in tellers) + f" | **{len(fs)}** |\n\n"
                 f"Distinct titles: {len(titles)}. The most repeated: “The Weaver and the Loom”, {titles['The Weaver and the Loom']} times.\n\n---\n")
    parts.append(ed.AFTERWORD + '\n' + plate(12, 'A blank figure, waiting for your story') + '\n---\n')
    # Appendix A
    anns = collections.defaultdict(collections.Counter)
    for f in fs:
        if f['ann']:
            anns[f['teller']][f['ann']] += 1
    a = ['# Appendix A. The tellers and their announcements', '',
         'Each morning’s model announced itself before its fable: plainly on weekdays, as a riddle at weekends. The three opening fables by claude-fable-5 carry no announcement.', '']
    for t in ['Opus 4.8', 'Sonnet 4.6', 'Haiku 4.5']:
        a.append(f"### {t} ({totals[t]} fables)\n")
        for line, n in anns[t].most_common():
            a.append(f"- {line} ({n} times)")
        a.append('')
    parts.append('\n'.join(a) + '\n---\n')
    # Appendix B
    themes = {'ai': 'AI', 'lead': 'Leadership', 'cine': 'Cinema', 'panch': 'Panchatantra'}
    parts.append('# Appendix B. The ledger of 185 mornings\n\n| Date | Title | Theme | Teller |\n| --- | --- | --- | --- |\n' +
                 '\n'.join(f"| {f['date']} | {f['title']} | {themes[f['theme']]} | {f['teller']} |" for f in fs) + '\n')
    out = HERE / '185-mornings.md'
    out.write_text('\n'.join(parts), encoding='utf-8')
    words = len(re.findall(r"\b\w+\b", out.read_text()))
    print(f"wrote {out} ({len(fs)} fables, ~{words:,} words)")


if __name__ == '__main__':
    main()
