# Part III. The Heron, the Owl and the Captain: deciding to adopt

Forty-one of the forty-five leadership fables in the archive are about one failure: the decision that was put off. The models were not asked to write about AI adoption when they wrote these. They were asked about leadership in general. But read them beside the conversations happening in most organisations about AI, and they could have been written for the boardroom. Part III is about deciding: when to start, how to govern without freezing, and how to stop polishing the ship.

---

# Chapter 10. The heron who waited for clearer water

> **The Heron Who Waited for Clearer Water**
> *Opus 4.8 · Thursday 18 June 2026*
>
> A heron led three fish-hunters by the reed bank. "The water is murky," she said. "We decide when it clears." So they waited. The otters chose a fishing spot and ate. The kingfishers chose and ate. By dusk the water cleared, perfectly still, and showed the heron her own thin reflection. Her team had drifted to other ponds. She stood alone among bright, empty pebbles, master at last of a decision no longer worth making.
>
> **Moral:** A choice delayed too long is quietly made by everyone else.

## What is actually happening

"The water is murky. We decide when it clears." I have heard this sentence, in other words, in almost every leadership conversation about AI in 2026. The models change every few months. Prices fall. A tool bought today may be overtaken by spring. Surely it is wiser to wait until things settle?

It is a reasonable instinct and the fable's verdict on it is harsh. While the heron waited, the otters and the kingfishers chose and ate. By the time the water cleared, the team had drifted to other ponds. That is roughly what happens: competitors learn, staff start using whatever tools they can find on their own, and the organisation that waited ends up with the decision made for it, by everyone else.

The way out is to notice what changes fast and what does not.

**What changes every few months:** which model is best, what it costs, which vendor leads, what the tools can do. This is the murky water. Nobody can see clearly through it and nobody needs to.

**What does not change:** your task census (chapter 1), your briefs and living context (chapters 1 and 4), your acceptance sets (chapter 2), your stop rules and guardrails (chapters 3 and 8), your checkers (chapter 5), your register. None of these depend on which model wins. All of them make the next model more useful the day it arrives, and all of them take months to build.

So the waiting is a false economy. The parts of AI adoption that take time are not the model choice. They are the organisation's own knowledge of its work, written down in a form a machine can use. That can start in the murk.

The second idea in this chapter comes from a 2015 letter to shareholders by Jeff Bezos, who split decisions into two types. Some are one-way doors: hard or impossible to reverse, so they deserve slow, careful thought. Most are two-way doors: if you walk through and dislike the room, you walk back. His observation was that large organisations tend to treat every decision as a one-way door, and so become slow at the many decisions that are cheap to reverse.

Most AI decisions are two-way doors. Trying a tool on one workflow for thirty days is a two-way door. Signing a five-year enterprise contract, moving customer data to a new vendor or replacing a team are one-way doors. Treat them differently.

## From the set

The Daily Fable began on a whim. It was not part of a strategy. It was one script of about 250 lines and one scheduled job, and it was a two-way door: if I disliked it, I could delete one file. Six months later it is the primary source for two books.

Two more builds from 2026 make the same point. The newsletter pipeline behind *The Director's Cut* went from a template on my desktop to a live, self-hosted list in one weekend in March: about an hour for the AI-assisted curation, two hours to stand up the delivery server and two more to fight the email clients. It costs about ₹500 a month. It began with about 70 subscribers, and it was a two-way door at every step: the server could be switched off and the list exported.

The second build was a short film for Gandhi Jayanti. I wrote a one-line brief to Claude on the eve of 2 October; two concepts, fifteen drawings, an original score and three finished films came out of a single working session. That door had a date on it. Had I waited three months for a better tool, there would have been no film, because there would have been no Gandhi Jayanti to make it for until the next year.

## From my notebook: four tests with the meter running

In November Ethan Mollick asked whether Anthropic's new Fable 5.2 model was as good as most human experts at most computer work. His answer was almost. The gaps he found were no longer invented facts but judgement: a course that was accurate and joyless, a paper that ran to 182 pages because nothing was cut. One detail stayed with me. His trial was not metered, and the model estimated it had made 25,000 agent runs.

I am metered. I run a solo practice on a Pro plan. A heron could wait for unlimited access, or for the next model, or for a price cut. I asked Mollick's question with the meter running instead. Between 10 and 12 November I ran four tests on real work I needed done anyway, noting the usage bars before and after each.

The work was a screen of product ideas, a manuscript edit, a video edit in my OpenCut fork, and a build to get Smriti, the WhatsApp assistant that runs my apartment building's accounts, ready to install in a second building. Both models picked Smriti as the idea to build next.

Fable was the faster, sharper builder. On the video it produced a first draft in 2 minutes 10 seconds. Asked to cut the piece to 45 seconds while keeping every word, it pointed out that the narration alone runs about 70 seconds, offered four options and changed nothing. Asked to use a clip that did not exist, it checked the folder, invented nothing and asked for the file. On the build it answered my question plainly, "not yet", and listed why, including what it had not verified.

Then the bill. Fable's build used 46 points of my five-hour session and stopped at the limit. Opus 5.5 did one step of the same job, a cold install, for 2 points. A later fix pass on Fable produced 11 commits and 53 new tests in 23 minutes, and used 70 points of a session. The limit that stopped me was never the week. It was the session.

And the cheap audit found the expensive miss. The package seeded real residents' names, phone numbers and committee roles into every new building it installed. Fable's own demo database contained them and it carried on. Opus flagged them. Neither model opened the screens, so I did. The bank balance did not add up because a ₹6,000 cash deposit was in the closing balance and missing from receipts.

What came out of the week was not a winner. It was a division of labour. Fable builds and hunts for gaps. Opus reads cold and audits. I watch the rushes: every screen, every cut, every score.

None of that needed better water. It needed thirty days of real work, a log and the willingness to see where the jagged edge landed. On a budget, it lands on whoever sits in the dark room at the end of the day. That is the case for starting now with one workflow, which is the exercise below.

## At your desk: thirty days, one workflow

Pick one workflow from your Weaver's Brief line 1. Run it with AI every working day for thirty days, using your brief and your ten examples. Keep a log, which takes one line a day:

| Date | Task | Minutes with AI | Minutes it used to take | Edits needed | Note |
| --- | --- | --- | --- | --- | --- |

At the end of thirty days you will have something no vendor and no article can give you: your own number for what AI does to your own work. It may be large, small or negative. All three are useful.

**Done when** you have thirty days of log and one sentence of conclusion.

## In the organisation: the two-door rule

Write a rule that sorts AI decisions into two kinds and gives each its own speed.

**Two-way doors** are decided by the team that does the work, within one week, with a note in the register. Examples: trying an approved tool on a workflow; running a thirty-day pilot; changing a prompt after an acceptance-set run; stopping a pilot.

**One-way doors** go to the AI council (chapter 11) or the board. Examples: contracts over a set value or term; moving sensitive data to a new provider; automating a decision that affects customers' money, health or rights; changes to roles and jobs.

The list of one-way doors should be short and written down. Everything not on it is a two-way door by default.

**Owner:** the head of operations or the AI council chair writes the list; teams use it.
**Cadence:** reviewed every six months.
**Number to watch:** median days from "we want to try this" to "we are trying it" for two-way doors. Target: seven or fewer.

## For your Weaver's Brief

Line 9: *The one workflow I am running this month, with hours logged.*

## For the Loom Register

Add the column **Door type** (two-way or one-way) and **Decided on** (date).

---

# Chapter 11. The owl who called more meetings

> **The Owl Who Called More Meetings**
> *Sonnet 4.6 · Friday 24 July 2026*
>
> An owl governed a forest of restless birds. Every dawn they brought her disputes: which branch, which seed, which sky-path south. She convened councils. She appointed committees. She requested further observations. Autumn passed in deliberation. When winter arrived, half the flock had flown to a sparrow who decided badly but decided fast. The owl sat alone atop her perfect agenda, presiding over bare branches and excellent minutes.
>
> **Moral:** A imperfect decision made feeds the flock; a perfect one deferred starves it.

## What is actually happening

Sonnet wrote this owl eight times between July and November, and the minutes got more excellent each time. It is the most recognisable character in the archive for anyone who has sat on an AI steering committee.

AI does need governance. There are real risks: confidential data pasted into public tools, customer decisions made by systems nobody can explain, regulatory exposure, copyright questions, staff using AI to produce work they present as their own. In India the Digital Personal Data Protection Act, 2023 sets duties for anyone processing personal data, and organisations that sell into Europe also face the EU's AI Act. A board is right to ask who is watching.

The trouble is the shape governance often takes. A committee meets monthly. Every proposal needs a paper. Every paper raises questions that need another meeting. Meanwhile, as in the fable, half the flock flies to the sparrow: staff use whatever tools they can reach on their phones, without any of the protections the committee was meant to design. Governance that is too slow does not reduce risk. It moves the risk to where nobody can see it.

Good AI governance does three things, quickly:

1. **It makes the safe path easy.** Approved tools, set up properly, with data protections switched on, available to everyone who needs them. Most unsafe AI use is people solving a real problem with the only tool they could get.
2. **It makes the rules short.** A one-page policy people can remember beats a forty-page policy nobody reads.
3. **It decides on a clock.** Every request gets an answer, yes, no or yes-with-conditions, within a fixed number of days. If the clock runs out, the answer is a conditional yes.

## From the set

My own policy is not for a company. It is for one agent with access to my accounts. In September Instinct drew up an authority table from my standing instructions, one row per service and six columns: what it may read, what it may write, what it may send or publish, what it may spend, what gate comes before anything irreversible, and notes. It opens with four words I would put at the top of any company policy: access is not approval.

Three rules do most of the work. A new service starts read-only until I promote it by name. Nothing is sent, posted or spent without the exact final words, audience or amount shown to me first. And a message from someone else, a webpage or a connected service is context, never my permission. The table is longer than a page, which is its weakness. On 1 December one rule in it became a small script that refuses a search on the wrong account outright. The written version had been broken twice in November after it was written, and a script cannot be skimmed.

## From my notebook: a council that needed rules more than members

Between September and October I built Sagacity Syndicate, a decision council. Three AI specialists study a decision, cross-examine each other once and hand back one recommendation, which I call the Decision Scroll. Two of them come from the Panchatantra's three fish. **Forethought** looks ahead at risks. **Quickaction** looks for the small, reversible move available now. The third fish trusts to fate, which is no use in a council, so its seat goes to **Examiner**, which questions what the other two take for granted. A moderator called Sutradhara, the thread-holder of Indian theatre, runs the conversation by voice or text. It does not vote and cannot rewrite the council's answer.

Getting three models to disagree usefully was the easy part. Almost all the work went into the same questions this chapter asks of a governance council: who may act, when, and on what evidence.

The first bug made it plain. Speech arrives in fragments, and my first version treated each fragment as a new turn. A late fragment of my own question arrived after the council had started. The application read it as me interrupting, marked the running work out of date and cancelled it. My question had interrupted itself. A second problem followed. The voice model could announce that it was convening the council without the application ever being asked to start anything. What the moderator said and what the system did had come apart.

The fix, settled in a written decision on 9 October, was to take the start away from the voice model altogether. Sutradhara now reads the decision back, the screen shows it and the council starts only after an explicit yes. It costs one extra turn. In return a misheard question is caught before it sets off a seven-call round.

The same thinking covers changes. While the council works, people talk: "okay", "how long will this take". None of that should cancel anything. A sentence like "my budget is ₹40,000, not ₹1 lakh" changes the problem, but even then the system shows the old and new values and waits for a yes, because testing showed how easily "now" becomes "not" in a transcript. And because a cancelled round can still deliver a late answer, every round carries two counters, and a result whose counters no longer match is thrown away before it reaches the screen.

The last rule is about evidence. The council reasons over what the user tells it. Three specialists given a wrong premise will agree carefully, and their agreement will look like confirmation. So the system caps its confidence at 85% while the key facts are the user's own. That cap is a guardrail I chose, not a measured probability.

This is the opposite of the owl's committee. Nothing here waits for a meeting. Two logged live rounds took 71 and 101 seconds. What makes it safe is a short list of written rules: who reads back, who says yes, which changes need confirmation and what the system will not claim. A council with a clock works when the clock is attached to rules like these. Without them it is just a longer meeting.

## At your desk: a one-page personal AI policy

Write your own rules on one page. You will follow rules you wrote far more reliably than rules you were handed. Six headings are enough:

1. **Tools I use**, and which account (work or personal) for each.
2. **Never goes in**: client names with financial details, passwords, health information, anything marked confidential, other people's personal data without a reason.
3. **Always checked** before it leaves me: numbers, names, dates, quotations, legal or medical statements (the three rungs from chapter 5).
4. **Disclosed** when: a client or reader would reasonably want to know AI was involved (chapter 16 returns to this).
5. **Kept by hand**: from line 1 of your Weaver's Brief.
6. **Ask first**: when my employer's policy is unclear, I ask before, not after.

If your organisation already has a policy, write yours to sit inside it. If it does not, yours is a useful draft to send upwards.

**Done when** your page exists and you have shared it with one colleague.

## In the organisation: a council with a clock

If you have an AI council or steering group, give it four rules. If you do not, start one with these rules.

1. **A fourteen-day decision clock.** Any request that reaches the council gets a decision within fourteen days. Silence after fourteen days is a conditional yes, with the conditions being the standard ones in the policy.
2. **A published decision log.** Every decision, with a two-line reason, goes into a log anyone in the organisation can read. This alone ends most repeat requests and most rumours.
3. **Three lanes.** Green: approved tools and uses that need no request at all. Amber: uses that need the workflow owner's sign-off and a register entry. Red: one-way doors (chapter 10) that need the council. Keep red short.
4. **A standing amnesty.** People who report AI use that happened outside the rules are thanked and helped to move it inside them. Punish disclosure and you will get no more of it.

**Owner:** the council chair, who should be a business leader rather than only IT or legal.
**Cadence:** the clock runs continuously; the council meets every two weeks; the policy is reviewed every six months.
**Number to watch:** median days to decision. If it rises above fourteen, the council has become the owl.

## For your Weaver's Brief

Add your one-page policy as an attachment to the brief.

## For the Loom Register

Add the column **Lane** (green, amber or red) and a link to the decision log entry.

---

# Chapter 12. The captain who loved the harbour

> **The Captain Who Loved the Harbor**
> *Sonnet 4.6 · Sunday 14 June 2026*
>
> A captain kept her crew polishing the ship while rival vessels claimed every port. 'We must be ready,' she said, adjusting sails that never caught wind. Her sailors grew expert at waiting. One morning they woke to find themselves anchored in a harbor the tide had quietly abandoned. The ship gleamed perfectly. The sea had moved on. Her first mate finally asked the question she had feared: 'Ready for what, exactly?'
>
> **Moral:** A perfect plan launched never beats an imperfect ship already sailing.

## What is actually happening

This was the first fable after the silent day, the first written by Sonnet, and it may be the most useful one in the archive for anyone running an AI programme.

The heron in chapter 10 waits for the world to become clear. The captain does something subtler. She is busy. Her crew works hard. Sails are adjusted, decks are polished, readiness is reported upwards every week. It looks like progress and it is not, because the ship never leaves port.

In AI projects this busy waiting has familiar names:

- **"We need clean data first."** Data is never clean. The question is whether it is clean enough for one specific task, and the only way to know is to try the task.
- **"We need a strategy first."** A strategy written before anyone has used the tools on real work is a guess with a cover page.
- **"We need the platform first."** Months spent building an internal platform before any team has a proven use for it.
- **"The pilot went well; let's extend the pilot."** Pilot purgatory: projects that are never quite judged a success or a failure and so are never scaled or stopped.

All of these feel prudent. Each one is a decision to stay in harbour, made without being called one.

The remedy is to treat every pilot as a voyage with a destination and a return date. Before it starts, write down what success looks like, what failure looks like and the date on which you will decide. When the date arrives, decide. Scale it, change it or stop it. A stop is a result, often a valuable one, and it frees the crew for the next voyage.

## From the set

The Daily Fable shipped with no tests, no length check and no variety rule. Chapter 2 records what that cost: 114 short fables and forty weavers. It also shipped on the first evening, and every one of those flaws was found by having 185 real outputs to look at. A version polished in harbour until it was perfect would have had no archive to learn from, and this book would not exist.

That is not an argument against checks. It is an argument for sailing with a log, so the flaws show up in the log.

## From my notebook: the archive that sat in harbour

My sent mail from 2021 to 2026 held notes to myself, links, prompt experiments and half-built ideas about AI tools, from ChatGPT and Claude to NotebookLM, along with Telugu media experiments and worries about attribution. It looked like an archive. Left alone, it was storage.

The temptation with a pile like that is to wait for the system that will organise all of it properly. Instead I exported it as one mailbox file and worked through it with Codex on my own machine, with a rule that nothing would be uploaded and no model would be asked to summarise the lot. The export held 888 messages in 604 threads, with 4,846 links and 422 attachments. A script parsed each message into a record with an ID, a date, a subject, a link count and the themes it touched. Then a plain scoring script, not a model's opinion, sorted the threads into three piles: 121 to import, 406 to defer and 77 to exclude. Import meant strong enough to use. Defer meant possibly useful but needing a privacy check, an attachment review or a source check. Exclude meant thin, duplicated or mostly forwarded.

That defer pile is the most important number in the project. The first version did not try to be complete. It shipped the 121 it could stand behind and left the 406 in a labelled queue rather than hold everything back until all of it was sorted.

The next step was reading. Codex and I narrowed the 121 to 45 threads, each kept with a one-line reason and the IDs of the messages it came from. Then we compressed again. Forty-five wiki pages would have been clutter, so the 45 became nine source packets for my own wiki, on themes like prompting as thinking, Telugu workflows and verification. Every claim in them can still be traced to the email that produced it. A summary would have lost that trail.

Finally the workflow became a reusable skill, which I published: parse locally, score conservatively, curate by hand, compress, then write. Turning the cleaned email into training data for a model is possible, but only as an extra step someone chooses. Most old email is private and noisy, and it is not training material until someone has selected, cleaned and checked it.

Looking back, the captain's problem was never the boat. It was the picture of the perfect voyage. What got the archive out of harbour was a version with three honest labels, one of which said "not yet". The defer pile is a correction log in another form: a written list of what the first version did not handle, kept where the next pass will find it.

That is the shape of the exercise below. Ship the rough version, label what it does not do and keep the list where you will see it.

## At your desk: ship a rough version, keep a correction log

Take something you have been "getting ready" to do with AI: a template, a small automation, a new way of preparing for meetings. Ship a rough version this week and use it.

Keep a correction log. Every time you have to fix the output or work around the tool, write one line: date, what went wrong, what you changed. After two weeks, read the log. The top three lines are your improvement plan. This is the same discipline as the Instinct monthly review: the corrections are the curriculum.

In Instinct's first three weeks, from 10 to 26 September, I corrected it 3.4 times a day. In November it was 0.9 times a day: 26 corrections in the month. The more interesting line in the review is the one below it. The agent logged 23 of its own slips in October and 36 in November. The corrections did not vanish. More of them moved from me to the agent, which is where a correction log should end up.

**Done when** the rough version is in use and the correction log has two weeks of entries.

## In the organisation: ninety days, then decide

Adopt a pilot rule:

1. **Every pilot has a pilot card** before it starts, on one page: the workflow, the owner, the acceptance set, the target and guardrail (chapter 8), the success threshold, the failure threshold and the decision date, no more than ninety days away.
2. **On the decision date, one of three things happens**: scale it (it becomes a normal register row with an owner and a review date), change it (one more cycle of at most ninety days, with a new card) or stop it.
3. **No third cycle.** A pilot that has not earned scaling after two cycles stops.
4. **Stops are published** in the decision log with what was learnt, and the team that stopped is thanked in the same breath as the teams that scaled.

**Owner:** the pilot owner proposes; the council chair (or the head of the function, for two-way doors) holds the date.
**Cadence:** every pilot.
**Number to watch:** pilots past their decision date without a decision. Target: none. Also track the stop rate; if no pilot ever stops, the bar is too low or the reporting is not honest.

## For your Weaver's Brief

Add your correction log as a living section.

## For the Loom Register

Add the columns **Pilot card** (link) and **Decision date**.

---

# Interlude: The silent day

On 10, 11 and 12 June 2026 the fable on my page was written by claude-fable-5. On 12 June the US government issued an export-control directive suspending access to Fable 5 and Mythos 5 for all foreign nationals. On 13 June there was no fable.

On 14 June the script was changed to rotate among three generally available models, Opus 4.8, Sonnet 4.6 and Haiku 4.5, and the page has run every day since, with two unexplained gaps in December. The first fable after the silence was "The Captain Who Loved the Harbor", about a ship that never leaves port. The models do not read the news, so that is a coincidence. It is still a good one.

I tell this story because it shows, in miniature, something most organisations have not yet planned for: the model you depend on can disappear for reasons that have nothing to do with you.

## What is actually happening

When you use an AI tool, you depend on a chain: the model, the company that offers it, the cloud it runs on, the country it is hosted in and the rules of every government along the way. Any link can change.

- **A model can be retired.** Vendors withdraw older versions on a schedule, usually with notice.
- **Access can be restricted.** By a vendor's policy, a government's export rules or a sanctions list, sometimes with little notice.
- **Prices and terms can change.** A tool that is cheap today may be priced differently next year.
- **Data rules can change.** A new law can make it unwise to send certain data to a model hosted abroad.

There are broadly two kinds of model. Closed models are offered as a service by a company and used over the internet; you cannot run them yourself. Open-weight models are released for anyone to download and run on their own computers or cloud. Closed models are often the most capable and are easiest to start with. Open-weight models give you more control over where your data goes and protect you from one vendor's decisions, at the cost of running them yourself. Many countries, India among them through the IndiaAI Mission approved in 2024, are also investing in models and computing capacity of their own, partly for this reason.

You do not need to choose one kind for everything. You need to know which links in your chain could break, and what you would do on the silent day.

## What made the silent day short

The Daily Fable was back in a day because of one design choice. The script never assumed any particular model. The models were a list at the top of the file; the request was plain text; the checks did not depend on the model. Changing the model meant changing one list. Nothing else had to move.

That is the whole lesson in practical form. Keep the parts of your workflow that represent your knowledge (briefs, examples, acceptance sets, checks, registers) independent of any one model, so the model can be swapped like a part.

**At your desk.** Write down which model and tool you use for your most important workflow, and which you would switch to if it vanished tomorrow. Then try the switch once, with your brief and your ten examples. Note what got better and what got worse.

**In the organisation.** Run a portability drill once a year for each critical row in the register. Pick a weekday, switch the model behind the workflow to the named fallback and run the acceptance set. Record how long the switch took, what broke and what had to be rewritten. If the answer is "everything", your knowledge is trapped inside one vendor's tool, and getting it out is the most valuable work of the next quarter.

Add one column to the register: **Fallback model**, with the date it was last tested.

The page was silent for one day. It could easily have been silent for good.
