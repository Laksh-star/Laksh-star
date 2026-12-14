"""Editorial text for Book Two, 185 Mornings. The fables themselves are read
verbatim from ../../fables/ by build.py; everything here is the editor's."""

TITLE_PAGE = """# 185 Mornings

## A Panchatantra told by machines

### 10 June to 14 December 2026

Fables by claude-fable-5, Claude Opus 4.8, Claude Sonnet 4.6 and Claude Haiku 4.5

Selected, arranged and annotated by Lakshmi Narayana U

*Book Two of The Weaver and the Loom*

---

*For the weaver who picks up the shuttle again.*

---
"""

INTRO = """## A note before the fables

Every morning at 07:00 IST since 10 June 2026, a small script on my GitHub profile has asked a Claude model for a fable. The request never changes. Write an original micro-fable of 70 to 90 words. Aesop meets the Panchatantra: concrete characters, one small reversal, no preaching until the moral. The theme rotates by date through four subjects: AI and technology, leadership and management, cinema and storytelling, and the Panchatantra tradition itself. The script draws the answer onto the page as an animated scroll, files a copy in an archive and goes back to sleep.

This book is that archive, as it stood on 14 December 2026: 185 fables in 188 days.

I did not set out to make a book. I set out to have something new on my profile each morning, written by a different voice each day. For the first three days that voice was claude-fable-5. On 12 June 2026 a US export-control directive suspended that model for foreign nationals, and the page fell silent on 13 June. From 14 June three generally available models took turns, chosen by a hash of the date: Opus 4.8 for depth, Sonnet 4.6 for balance, Haiku 4.5 for efficiency. On weekdays the model announced itself plainly. On weekends it announced itself with a riddle whose answer was its own name.

I read the fables one at a time for six months and liked most of them. Then, in December, I read them all in one sitting, and the archive showed me something no single morning could.

The machines had favourites. Of the 46 fables on AI, 40 are about a weaver and a loom. Of the 45 on leadership, 41 are about the cost of a decision put off. Each model also claimed its own characters without being asked: Haiku wrote 14 of the 15 captains, Opus 12 of the 13 herons, Sonnet 15 of the 16 owls and 16 of the 18 lanterns. Twenty fables carry the identical title “The Weaver and the Loom”.

The repetition is the most interesting thing in the book, so I have kept all of it. A model given the same instruction and no memory of yesterday reaches for the likeliest story, and the likeliest story about automation, it turns out, is a loom that keeps weaving the same cloth because nobody taught it a new pattern. The models told that fable about themselves forty times without noticing. I find that funny, and also instructive.

What the repetition also shows is a remarkably steady set of opinions. The warning the machines gave most often was about machines: automation multiplies whatever you stop watching; an agent obeys your last instruction, not your changing mind; teach the loom when to stop. On leadership they never wavered: a late decision costs more than a wrong one. On cinema they kept returning to one idea: the truest part of a film is the part the audience completes. On the old Panchatantra animals they kept the old suspicion of display: a crowd admires your shine, a friend arrives in your rain.

### How this book is arranged

The Panchatantra came in five books. So does this one.

- **Book I, The Weaver and the Loom**, holds the 46 fables on AI and technology.
- **Book II, The Heron, the Owl and the Captain**, holds the 45 on leadership.
- **Book III, The Lantern and the Mirror**, holds the 47 on cinema and storytelling.
- **Book IV, The Peacock and the Crow**, holds the 47 in the Panchatantra tradition.
- **Book V, Variations and Silences**, sets retellings of the same title side by side, prints the three missing mornings and gives the teller's index.

Within each book the fables run in date order. Every fable is printed exactly as the model wrote it, American spellings included, with its date, its teller and the line it announced itself with. Where I have something to add, a short editor's note follows. Every fable ends with a pointer to the chapter of Book One, *The Loom Register*, that turns its lesson into work you can do.

### What this book is not

The fables were written to a template by language models. They are short, they repeat and some are better than others. I have not edited a word of them or left any out. The selection is the archive; the arrangement and the notes are mine.

Each fable takes about 35 seconds to read aloud. They work well at bedtime, at the start of a meeting and, I have found, at 07:00 with the first coffee.
"""

BOOK_INTROS = {
    'ai': """# Book I. The Weaver and the Loom

*46 fables on AI and technology*

Forty of the forty-six fables in this book are about a weaver and a loom. The loom is clever, tireless and literal. The weaver trusts it, goes to sleep and wakes to a problem: a thousand grey shawls, a workshop buried in cloth nobody ordered, a pattern she can no longer remember how to make. In almost every version she picks up her shuttle again.

The other six fables reach for new characters, a mill, an oracle and a cartographer, an iron sheepdog, a clockwork crow and a merchant's clerk, and they arrive late in the year, from July and then from October. Read in order, the book shows three models circling one idea for four months before finding other ways to say it.

The idea is the one Book One is built on. A machine does exactly what it was taught, at a speed no person can match, and that includes the mistakes nobody was watching.
""",
    'lead': """# Book II. The Heron, the Owl and the Captain

*45 fables on leadership and management*

Forty-one of these forty-five fables are about the same failure: the decision that was put off. A heron waits for clearer water while the pond freezes. An owl calls a meeting, then a meeting about the meeting. A captain polishes the ship until the tide leaves the harbour.

Each model kept its own leader. Opus wrote the herons, Sonnet the owls and Haiku the captains. The settings change and the verdict does not: a late decision is still a decision, only someone else makes it, usually the river, the frost or the wolves.

It is an odd thing for software to be so sure about. It may be that the models have read a great deal of management writing and this is its most common lesson. It may also be that they are right.
""",
    'cine': """# Book III. The Lantern and the Mirror

*47 fables on cinema and storytelling*

The cinema fables return again and again to a lantern, a shadow, a mirror and an audience. Sonnet kept the lantern, sixteen times. Opus kept the director and the empty seat. Haiku kept the projectionist.

Their shared claim is that a film is finished by the people watching it, and that audiences forgive an ugly truth sooner than a beautiful lie. One of them, “The Mirror and the Lamp”, borrows the title of M. H. Abrams' 1953 study of Romantic criticism and argues for the mirror.

Tholu Bommalata, the leather shadow-puppet theatre of Andhra Pradesh, works with exactly these materials: an oil lamp, a cloth screen and figures that exist only as shadow until the audience reads them. The plates in this book are drawn in that style.
""",
    'panch': """# Book IV. The Peacock and the Crow

*47 fables in the Panchatantra tradition*

When the models were asked for fables “in the classic Indian fable style, with a modern echo”, they reached for two birds more than any others: the peacock, who has a following, and the crow, who has a use. The peacock posts, counts watchers, waits for an upgrade and is found by the hunter. The crow learns which end of the cable charges, drinks from the puddle the fox ignored and offers the peacock shelter.

Opus wrote most of the peacocks. Sonnet and Haiku shared the crows. The modern echo is usually a phone, a feed or a follower count, and the moral is the Panchatantra's old one about the difference between being admired and being helped.
""",
}

# Editor's notes, keyed by date. One or two sentences each.
NOTES = {
    '2026-06-10': "The first fable on the page, by the model that would be withdrawn two days later. It is about judgement, and about who gets remembered for it.",
    '2026-06-11': "“I wrote nothing. I only listened.” A fair description of a documentary, and of a good brief.",
    '2026-06-12': "claude-fable-5's last fable. The next morning, 13 June, the page was blank.",
    '2026-06-14': "The first fable after the silent day and the first by Sonnet. Its subject, polishing a ship that never sails, is the readiness theatre that stalls most AI pilots.",
    '2026-06-16': "The crow spends an afternoon learning which end charges which. That afternoon is the whole case for letting people experiment.",
    '2026-06-17': "The first weaver. Thirty-nine more followed. Note that the loom learns by watching the weaver work, not by being told.",
    '2026-06-18': "The first heron. Opus wrote twelve of the archive's thirteen.",
    '2026-06-21': "Four days after the first weaver, the same title from Haiku, with a darker ending. Compare the two morals.",
    '2026-06-19': "The first of Sonnet's sixteen lanterns.",
    '2026-07-09': "Opus at its plainest: an ugly truth is forgiven sooner than a beautiful lie.",
    '2026-07-18': "“You taught me content. I taught myself distribution.” The sharpest line in Book IV.",
    '2026-07-19': "The first AI fable without a loom, after more than a month of looms. It is still about weaving, in a way: grain into bread.",
    '2026-07-24': "The first owl to call a meeting. Sonnet would call seven more.",
    '2026-07-28': "“A perfect decision delivered too late is just a beautiful obituary.”",
    '2026-07-31': "The loom learns a second thing: when to stop. The most useful instruction in the archive for anyone running an agent.",
    '2026-08-03': "Written in August 2026, it is a fair description of how location data leaks from public posts.",
    '2026-08-16': "“You never told me what beautiful meant. Only fast.” The clearest statement in the book of why machines need examples of good work, not adjectives.",
    '2026-09-06': "The only stag in the archive, and the only fable in which the herd simply ignores the meeting and survives.",
    '2026-09-09': "The weaver cannot make her grandmother's pattern because she has stopped practising it. Deskilling, in 85 words.",
    '2026-09-11': "The title is M. H. Abrams' (1953). Abrams traced criticism's move from the mirror to the lamp; this fable moves back.",
    '2026-09-19': "“Scripts arrange the lie so an accidental truth may be seen.” Any documentary editor will recognise the thorn in the lion's paw.",
    '2026-10-04': "The only tortoise to lead in Book II. The pike's last line is the best in the book.",
    '2026-10-07': "Mira, who once walked the roads, is the human check this whole collection keeps asking for.",
    '2026-10-15': "The darkest fable in the archive. The iron dog does its job perfectly and kills the one wolf that needed help.",
    '2026-10-19': "The apprentice draws fast; only someone awake notices that the river has moved. This is drift, in a sentence.",
    '2026-10-22': "An echo of Aesop's thirsty crow and the pitcher, with the pitcher replaced by something made of pixels.",
    '2026-10-24': "Since 14 June, the only leadership fable that is not about delay. It is about avoiding blame, which is delay's cousin.",
    '2026-10-26': "Paid for, rather than promised. A useful test for any software roadmap.",
    '2026-11-04': "The loom learns to ask instead of guess. The archive's best argument for designing an agent that stops and checks.",
    '2026-11-26': "“Brilliance blinds; dimness reveals.” The lantern fables reach their most paradoxical form.",
    '2026-11-28': "The crow seeds both sides of a wall it was never told about. Only the farmer can move the wall.",
    '2026-12-01': "“An audience admires your shine; a friend arrives in your rain.” The line that sums up Book IV.",
    '2026-12-02': "“An agent obeys your last instruction, not your changing mind.” The weaver changed her mind overnight and never said so.",
    '2026-12-06': "The twentieth fable with this exact title. Reading it is what made me go back and read the whole archive.",
    '2026-12-07': "Haiku's only director: the team walks anyway, in every direction.",
    '2026-12-12': "“The truest thing a story tells is what the teller never meant to say.” A fair description of this archive.",
    '2026-12-13': "Haiku tells the Panchatantra's peacock-and-crow pairing for the third time in a month.",
    '2026-12-14': "The last fable in this collection. A merchant, a clerk, and a moral that could stand as the subtitle of Book One.",
}

BOOK5_INTRO = """# Book V. Variations and Silences

The Panchatantra's fifth book is about actions taken without examination. This one is about what the archive shows when it is examined.

## Variations

Twenty fables share the title “The Weaver and the Loom”. Nine share “The Lantern and the Shadow” and nine “The Peacock's Followers”. A storyteller with no memory of yesterday, given the same request, reaches for the same story. What changes from telling to telling is the ending, and the endings are where the models disagree with one another.

The spreads below set the morals of each retelling side by side, in date order, with the teller. Read down a column and you can watch an idea being turned over.
"""

SILENCES = """## Silences

Three mornings between 10 June and 14 December have no fable.

### 13 June 2026

*No fable.*

The day before, a US export-control directive suspended access to claude-fable-5 and Mythos 5 for foreign nationals. The model that had written the first three fables could no longer be called. The script was changed to rotate among Opus 4.8, Sonnet 4.6 and Haiku 4.5, and the page resumed on 14 June with “The Captain Who Loved the Harbor”, a fable about a ship that never leaves port.

### 3 December 2026

*No fable.*

The archive does not record why.

### 11 December 2026

*No fable.*

The archive does not record why.
"""

AFTERWORD = """# Afterword: write your own

The fables in this book were written by machines, but the request that produced them was written by a person, and it is short enough to print here whole.

> Write an original micro-fable (70-90 words) about *your subject*. Style: Aesop meets the Panchatantra — concrete characters, one small reversal, no preaching until the moral.

Try it yourself, without a machine. Pick one thing you have handed to software this year: your inbox, your accounts, your newsletter, your hiring screen. Give it an animal or an object. Give yourself a character too. Let one small thing go wrong. Then write the moral in sixteen words or fewer.

Then try it with a machine, and compare. The machine's version will be smoother. Yours will know which colour pleases the buyer.

The script that runs the Daily Fable is about 250 lines of standard-library Python and is free to copy. Appendix D of *The Loom Register* walks through it line by line. If you build your own morning fable, I would like to read it.

— Lakshmi Narayana U, December 2026
"""
