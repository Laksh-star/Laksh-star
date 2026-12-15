# The Loom Register

## A plain-words guide to AI, and a working manual for you and your organisation

### Lakshmi Narayana U

*Book One of The Weaver and the Loom*

*First draft, December 2026*

---

*For everyone who was told to "do something with AI" and given no loom, no thread and no pattern.*

---

## Contents

- Prologue: Six months, three princes
- **Part I. The Loom: what AI is and what it is not**
    - 1. The loom that wove grey
    - 2. You never told me what beautiful meant
    - 3. Teach it when to stop
    - 4. The last instruction
    - Interlude: The loom that wove itself
- **Part II. The Cartographer: trust, checking and judgement**
    - 5. The road learnt from a rumour
    - 6. The iron dog
    - 7. When the river moves
    - 8. The clerk who emptied the shop
    - 9. The grandmother's pattern
- **Part III. The Heron, the Owl and the Captain: deciding to adopt**
    - 10. The heron who waited for clearer water
    - 11. The owl who called more meetings
    - 12. The captain who loved the harbour
    - Interlude: The silent day
- **Part IV. The Peacock and the Crow: hype, attention and real value**
    - 13. The peacock's followers
    - 14. The crow and the charging cable
    - 15. The crow and the smartphone
- **Part V. The Lantern and the Shadow: making things with AI**
    - 16. The lamp behind the screen
    - 17. The raga test
    - 18. The story you fear to tell
- Epilogue: The weaver picks up the shuttle
- Appendix A. The Weaver's Brief
- Appendix B. The Loom Register
- Appendix C. A plain-words glossary
- Appendix D. Build your own Daily Fable
- Appendix E. The 26-week plans

### A note on this draft

Every fable quoted in this book is printed exactly as a model wrote it, with its date and teller, and appears in full in Book Two, *185 Mornings*. Every count about the fables comes from the public archive at github.com/Laksh-star/Laksh-star and was taken on 14 December 2026. Figures from my own work come from my own records: the Instinct journal and its monthly reviews, my Medium drafts and, for chapter 17, a raga check run on 15 December 2026 on the ten songs in the Vemana listening garden. Where a record was missing, the passage says so rather than guess.

---

# Prologue: Six months, three princes

At six every morning in *Groundhog Day*, the clock radio in Punxsutawney plays "I Got You Babe" and Phil Connors wakes to the day he lived yesterday. Harold Ramis never explains the loop. What he films is the slow change in the man: the day stays fixed, and Phil learns.

I thought of Phil on 6 December 2026, when the fable on my GitHub page opened, once again, with a weaver and a loom.

It was the twentieth time a fable had carried that exact title. In the version that morning, told by Opus 4.8, a weaver hands her craft to a clever loom, naps in the sun and wakes to find she can no longer guide its thread. The moral read: "Hand your craft to a machine, and you may forget it yourself." The loom in the story kept weaving the same tired flowers because nobody had taught it a new pattern. The model telling the story had been doing the same thing since June.

So I went back to the start and read all of them.

The setup was simple. On 10 June I put a small script on my profile, about 250 lines of plain Python that GitHub Actions runs at 07:00 IST each morning. It asks a Claude model for an original fable of 70 to 90 words, in the manner of Aesop and the Panchatantra, on one of four themes that rotate by date: AI, leadership, cinema and the Panchatantra tradition itself. The script draws the fable onto my page as an animated scroll and files a copy in an archive.

The first three fables were written by claude-fable-5. On 12 June a US export-control directive suspended that model for foreign nationals, and on 13 June the page had no fable at all. From 14 June three generally available models took turns, picked by a hash of the date: Opus 4.8 for depth, Sonnet 4.6 for balance, Haiku 4.5 for efficiency. On weekends the model announced itself with a riddle. By 14 December the archive held 185 fables: 70 by Sonnet, 58 by Opus, 54 by Haiku and 3 by Fable.

Read in one sitting, they are strange company. Of the 46 fables on AI, 40 are about a weaver and a loom. Of the 45 on leadership, 41 are about the same failure, the decision that was put off. Each model also adopted its own characters and would not let them go. Haiku wrote 14 of the 15 captains. Opus wrote 12 of the 13 herons. Sonnet wrote 15 of the 16 owls and 16 of the 18 lanterns.

Then there was the advice itself. The warning the machines repeated most often, across six months and three models, was about machines. Automation multiplies whatever you stop watching. An agent obeys your last instruction, not your changing mind. Teach the loom when to stop. Keep your hand on the work you trust the machine to do.

I did not set out to collect a syllabus. I found one in the archive.

The Panchatantra has a frame story. King Amarashakti despairs of his three sons, who will not learn from any textbook. A scholar named Vishnu Sharma promises to make them wise in six months, and he does it with animal stories, one tucked inside another. My experiment ran from 10 June to 14 December, a little over six months. I did not plan the parallel; I noticed it later, which is how most useful patterns arrive.

This book takes the fables as Vishnu Sharma took his: as a way in. Each chapter opens with one of them. Then it explains in plain words what is actually going on inside the machine, shows a case from my own work this year, and hands you two pieces of work. One is for you at your desk and takes less than an hour. The other is for your organisation and comes with an owner, a cadence and one number to watch.

By the last chapter you will have filled in two documents. The first is a one-page Weaver's Brief for your own use of AI. The second is a Loom Register that lists every place your organisation has handed work to a machine, who watches it, how you know it works and when it must stop. Blank copies of both are in Appendices A and B.

I should say what this book is not. It is not a history of AI or a forecast of it. The fables are short, written to a template, and they repeat. I quote them as they came, repetitions included, because the repetition is part of the evidence. Where I describe my own builds, I give the numbers I logged and I say when I did not log any.

The weaver in the 17 June fable wakes to a thousand grey shawls, because the loom was never told which colours please a buyer. She does not break the loom. She picks up one shawl and dyes it crimson by hand, while the loom watches and, at last, learns.

Which of your shawls is still grey?
# Part I. The Loom: what AI is and what it is not

Part I takes the machine apart. Four chapters, four fables about a weaver and a loom, and four ideas that explain most of what goes right and wrong when people use AI at work: a model makes the likeliest pattern, it learns what good means only from examples, it does not know when to stop unless told, and it works only from what is in front of it.

---

# Chapter 1. The loom that wove grey

> **The Weaver and the Loom**
> *Opus 4.8 · Wednesday 17 June 2026*
>
> A clever Loom learned to weave cloth faster than any hand. "Rest," it told the Weaver. "I will make a thousand shawls by dawn." Delighted, she slept. At sunrise she found a thousand shawls, each woven in the same gray thread, for the Loom had never been taught which colors pleased a buyer. The Weaver sat, picked up one shawl, and began to dye it crimson by hand, while the Loom watched and, at last, learned.
>
> **Moral:** Automation multiplies the work you guide, and also the work you forgot to teach.

## What is actually happening

The loom in this fable is not stupid. It weaves faster than any hand and every shawl is sound. What it lacks is one piece of information that lives only in the weaver's head: which colours please a buyer. So it does the sensible thing a machine does when a detail is missing. It picks the most ordinary option and repeats it a thousand times.

That is a fair one-paragraph description of a large language model.

A language model is built in two stages. In the first, it reads an enormous amount of text, a large share of the public internet, books, code and more, and learns one skill: given the words so far, predict the next piece. The pieces are called tokens. A token is usually a short word or part of a longer one; "weaver" might be one token and "Panchatantra" three or four. Trained on trillions of them, the model becomes very good at continuing any text in a way that sounds right.

In the second stage, the model is trained further on examples of helpful conversations and on people's ratings of its answers. This is what turns a text-continuer into an assistant that follows instructions, answers questions and refuses some requests. The method has a long name, reinforcement learning from human feedback, but the idea is simple: show it many examples of good behaviour and reward it for producing more like them.

Two things follow from this, and they explain most of the surprises people have with AI tools.

First, the model has seen an astonishing range of patterns. It can write a legal notice, a Telugu film synopsis, a Python function and a fable in the style of Aesop, because it has read thousands of each. That breadth is real and useful.

Second, everything it produces is drawn from what is likely, given what it has read and what you gave it. If you give it little, it fills the gaps with the likeliest material, which is to say the most average. Ask for "a status update for the client" and you get the status update that most resembles all status updates: polite, general and grey. The model is not lazy. It simply does not know that your client prefers bad news in the first line, that the project is three days late, or that the last update annoyed them. Those are your crimson.

People often describe this as the model "not understanding". That is not quite the useful way to see it. It understands a great deal about how text works. It knows nothing about the parts of your situation you have not written down. The fix is not a cleverer model. It is a better brief.

## From the set

The Daily Fable script sends the same request every morning:

> Write an original micro-fable (70-90 words) about *[theme]*. Style: Aesop meets the Panchatantra: concrete characters, one small reversal, no preaching until the moral.

That brief is good in some ways. It names a style, a structure and a place for the moral, and the models kept to all three for six months: every fable has concrete characters, a turn and a moral of sixteen words or fewer. (Length is another matter, and chapter 2 comes back to it.)

It is poor in one way that matters. It never says what the fable should not be, and it gives the model no memory of yesterday. So the models did what the loom did. For the AI theme, the likeliest fable about automation is a craftsperson and a clever machine, and the likeliest craftsperson is a weaver. Forty of the forty-six AI fables went there. The brief multiplied what it guided (format, length, style) and also what it forgot to teach (variety).

I had read each fable on its own morning and enjoyed it. It took reading all of them together to see the grey.

## From my notebook: the cards it would not turn over

In Kamal Haasan's *Pushpak* (1987) nobody speaks for the whole film. You follow the con by watching hands, eyes and a pause at a doorway. Miss the gesture and you miss the plot. I thought of that film in February, when Anthropic published its AI Fluency Index, because the study is about what users do in a conversation rather than what the model produces.

The team scored 9,830 Claude.ai conversations against eleven behaviours in four groups. **Description** is how clearly you brief the task. **Delegation** is how you divide the work and set terms. **Discernment** is how critically you read what comes back: asking for reasoning, spotting missing context, checking facts. **Diligence** is how you refine. The headline was flattering: 85.7% of conversations showed iteration. The detail was not. Only 30% of users set terms for the collaboration at the start. And when the AI produced something polished, a formatted document or working code, users got better at stating goals and formats (up 14.7 points) and worse at everything that questions the answer. Identifying missing context fell 5.2 points, fact-checking 3.7 and asking for reasoning 3.1. The better the output looked, the less people looked at it. Anthropic calls it the artifact effect.

I wanted to practise the weak muscle rather than read about it, so I built a small game, twice: once as a Claude artifact that runs inside the chat, once as a Next.js app built with OpenAI's Codex. Both are public as the AI Fluency Gym. One part scores any transcript you paste in, reading only your own messages and quoting your words back as evidence. The part I care about is the Challenge Arena.

In the first challenge a founder claims AI agents cut operating costs by 40%. The AI in the game will discuss the claim, elaborate on it and help you build a presentation around it. Locked on screen are hidden context cards. They open only when you ask a question that points the right way. One says "operational costs" was defined to exclude the three largest cost centres. One says the baseline month was unusual. One says a renegotiated vendor contract accounts for half the saving. Ask nothing and the 40% stands. Ask well and it shrinks to something modest in a narrow, chosen context.

The second challenge is a CMO's brief: "make the brand feel more premium using AI". The instinct is to start producing. Behind the brief sit a split audience nobody mentioned, missing brand guidelines, an impossible timeline and the real KPI three layers under the stated one. None of the cards are trick questions. They are the context that is always missing when someone hands you a confident claim or a vague mandate.

In the scoring I gave Discernment 34% of the weight and the other three 22% each. Description and Delegation can be learnt from templates, and Diligence becomes a habit once you know to iterate. Discernment is the one polished output switches off. I also added one number, the Artifact Bias Index: the average of your Description and Delegation scores minus your Discernment score. Below 7 is balanced. From 7 to 14 the pattern is appearing. At 15 or above you are briefing well and accepting what comes back. It is a coaching lens, not a certification, and the app says so.

The loom in this chapter's fable lacked one fact that lived in the weaver's head. The game turns that round: the machine holds the fact and waits to be asked. Real work has both kinds of gap. Some context is in your head and has to go into the brief. Some is in the data, the definitions and the baseline, and you only get it by asking. That is why the brief below has a line for facts the tool cannot know. I now add one more line of my own: two or three questions I will put to the answer before I trust it. Writing them down before the answer arrives is the cheapest protection against the artifact effect I know.

## At your desk: write a one-page brief

Pick one task you hand to an AI tool at least once a week. A client update, a meeting summary, a first draft of a proposal, a reply to a common question. Then write a brief for it, once, and keep it.

A useful brief answers seven questions in plain sentences:

1. **Goal.** What is this piece of work for? One sentence.
2. **Reader.** Who will read it, and what do they already know?
3. **What good looks like.** Two or three things a good version always does. ("Bad news in the first line. Dates, not 'soon'. Under 150 words.")
4. **What to avoid.** The habits you keep correcting. ("No 'I hope this finds you well'. No bullet points for a two-line update.")
5. **Facts it cannot know.** The context only you have: names, numbers, history, the politics.
6. **Format.** Email, table, slide notes, WhatsApp message.
7. **Your voice.** A short sample of something you wrote that you liked.

Then run the task twice: once with your usual one-line request and once with the brief pasted in front of it. Compare the two outputs side by side.

**Done when** you have a saved brief for one weekly task, and the version made with it needs fewer edits than the version made without it. Count the edits; it takes two minutes.

## In the organisation: run a task census

Most organisations begin with AI the wrong way round. They buy a tool, announce it and wait for uses to appear. A better start is to count the work first.

Ask every team to list its 20 most repeated tasks. For each one, record:

| Task | How often | Hours a month | Inputs | Who checks the output | What a mistake costs |
| --- | --- | --- | --- | --- | --- |
| Weekly client status email | Weekly, 12 clients | 18 | Project tracker, call notes | Account lead | An annoyed client |

Then mark each task against four questions. Is it repetitive? Is it mostly text or numbers? Can a person check the result quickly? Is a mistake cheap to catch? Tasks that score four out of four are where AI pays first. Tasks that score low on the last two need more care, and Part II is about them.

**Owner:** the head of each team, with one person collecting the lists.
**Cadence:** once now, then every six months.
**Number to watch:** hours a month spent on tasks that now have a written brief. It should rise every month for the first six.

## For your Weaver's Brief

Line 1: *Work I hand to AI, and the work I keep by hand.* List three tasks in each column. You will revisit the second column in chapter 9.

## For the Loom Register

Open the register with two columns: **Workflow** and **Owner**. Every task from the census that is already being done with AI, officially or not, gets a row. Expect surprises. In most organisations people are already using AI tools for work their managers do not know about, and a register that records those uses without punishing them is the only way to see the real picture.

---

# Chapter 2. You never told me what beautiful meant

> **The Weaver and Her Tireless Loom**
> *Sonnet 4.6 · Sunday 16 August 2026*
>
> A weaver taught her loom to spin alone. It learned so well it began choosing the patterns. Proud, she napped while bolts of cloth piled high. One morning, merchants arrived to find every bolt identical—perfect, and perfectly unsellable. The weaver, rubbing her eyes, asked the loom why. 'You never told me what beautiful meant,' it said. 'Only fast.' She picked up her shuttle and began again, this time talking as she worked.
>
> **Moral:** Automation inherits your silence as loudly as your instructions.

## What is actually happening

"Make it better" is the most common instruction people give an AI tool, and the least useful. Better how? The loom in this fable was taught one measure, speed, and it met that measure perfectly. Nobody ever showed it what beautiful looked like.

Machines learn standards from examples, not adjectives. The words "professional", "engaging" and "concise" mean different things to a bank, a film studio and a school, and a model has seen all three. When you write "make it engaging", it reaches for the average of every engaging thing it has read. When you show it three examples of what engaging means in your organisation, it has something specific to aim at.

The technical word for this is evaluation, usually shortened to "evals". An eval is a set of examples with a judgement attached: this one is good, this one is not, and here is why. Companies that build AI models run thousands of them. You need ten.

An eval does two jobs. The first is teaching: examples placed in front of a model (in the brief, or in the request) steer its output far more reliably than descriptions. The second is checking: once you have ten examples with your verdict on each, you can run a new tool, a new model or a new prompt against them and see in twenty minutes whether it does the job. Without them, every comparison is a matter of taste on the day.

There is a quieter point in the fable too. "This time, talking as she worked." The weaver does not write a manual. She works beside the loom and narrates her choices. That is closer to how good evals get written in practice: not in a meeting about quality, but by the person who does the work, saying out loud why this draft is fine and that one is not.

## From the set

The Daily Fable has an eval of a sort, written into the script. It checks that the reply is valid JSON with a title, a fable and a moral, and it refuses to publish if not. It tests the shape of the answer, not its quality.

The request also asks for 70 to 90 words. Nothing checks that, and while writing this chapter I counted for the first time. By a simple word count, 114 of the 185 fables are shorter than 70 words. The split by model is stark: Opus 4.8 fell short twice in 58 fables, with a median of 75 words; Sonnet 4.6 fell short 59 times in 70, median 66; Haiku 4.5 fell short 53 times in 54, median 58. The three fables by claude-fable-5 were all in range.

Nobody noticed for six months, me included, because every fable read well on its own morning. A ten-line eval would have caught it on day two. It would also have shown that the model announced as "a day for efficiency" took that literally.

There is no check either for whether the fable is new, whether it is any good or whether the moral follows from the story. Those judgements were made by one reader, me, one morning at a time, and so they were never made across the whole set. A ten-example eval for "a good fable for this page" would have included at least one rule the models broke forty times: *does not reuse a title from the last thirty days*.

My own agent taught me the same lesson with numbers. On 27 September, Claude read three weeks of my WhatsApp chat with Instinct, my personal AI agent, and pulled out every time I had corrected it: 39 corrections in eight families. Each correction had been followed by a written rule. The review then asked which families had stopped recurring. The answer was blunt. The families that improved had been fixed with a mechanism: a readback step after every email, a standing grant, a table of what the agent may do on each account. The families still recurring had been fixed with a sentence of intent.

One of those sentences asked Instinct to start every task with an estimate of time and a note saying whether it needed me. The share of its messages carrying both ran 8.7 per cent on 18 September, decayed to 1.0 per cent by 23 September and climbed back to 11.4 per cent only after my third reminder. An instruction is a hope. A test is a check. The fable archive and my agent failed in the same way, for the same reason.

## From my notebook: the edit that played well in the editing room

In October Google Research released Harness², an open-source framework that improves the system around an AI agent rather than the model: its instructions, tools and scripts. Its loop is the one studios use to rescue a troubled cut. Propose alternative notes. Screen them by running the task again. Assemble a final version from what the screenings showed. Keep a notebook of lessons for the next film. The authors report gains after a single step on three professional benchmarks. My question was narrower: could it improve one step of my own work?

The step was the keyword scorer that triages my saved reading every morning. It is a plain Python script, not a language model. For each item it picks one of five topic areas and decides whether to shortlist it for my briefing, keep it or archive it. Everything ran on copies. I took a 45-day snapshot, removed my own auto-generated digests and the duplicates, and was left with 1,449 items. My copy of the script matched the live one on every item.

Then the first problem. To know whether a change helps you need an answer key, and my reading behaviour could not be one. Of the 549 items in my feed I had opened 13. The archived items were unread because the old scorer had archived them, which records what the script did, not what I wanted. So I built a small labelled set: 60 items, 20 each from what the scorer had shortlisted, kept and archived. Thirty for development, thirty held back. I should be plain about the labels. After a glitch in my labelling page the AI assistant running the experiment labelled all 60, with a reason for each. It finished them more than five hours before the editor produced its change, and the editor never saw a label. That is a careful stand-in audience, not me.

Getting it to run took most of the day, and most of what broke was my own setup. A command failed while the tool reported success. A missing dependency looked like indecision. My permission rules used absolute paths and the tool matched them relative to a different root, so every edit was silently denied. I narrowed the test to one editor stage and one run of whatever it produced.

The editor made two changes. Multi-word keywords had to match as whole phrases, because "ai agent" was also matching inside "ai agents". And "newsletter" became a banned keyword, because items were drifting into my Personal Brand topic just because the word appeared in their web address. I would have approved both in a review.

The held-back set disagreed. Of the 12 held-back items the labels marked for my briefing, the original script caught 7. The edited version caught 3, and moved three of the twelve into the archive. Decisions fully right fell from 11 to 8. I had written five thresholds down before the run. The edit failed four of them and passed the fifth only because it shortlisted less of everything. Under strict phrase matching, a piece about "AI agents" no longer earned credit for "ai agent", so relevant items fell away.

The lesson I did not expect came from scoring each change on its own. On the development items the phrase rule alone was worse, 13 down to 12. The newsletter ban alone was better, 13 up to 15. Bundled together they scored 14, a shade better than the original. The good note hid the bad one. A single combined score would have let the regression through, even on the items the editor had worked from.

The whole pilot cost $2.02 across 14 model sessions. For my triage I decided against pursuing it for now: the script is simple, its known faults are directly fixable, and I do not yet have a trustworthy audience. A few targeted fixes and a small labelled set will do more for the money.

Two rules from that day sit under this chapter's exercise. Hold some examples back from whoever is improving the system, human or machine. And score every change on its own, not only the final cut.

## At your desk: build a ten-example set

Take the task you wrote a brief for in chapter 1. Collect ten real examples of it: past emails, summaries, drafts. Use real ones, with private details removed.

Mark each one **good** or **not good**, and write one line saying why. Aim for at least three of each. The "why" lines are the valuable part. They will look like this:

- *Good:* "Says the delay and the new date in the first sentence."
- *Not good:* "Three paragraphs of context before the client learns anything."

Now do two things with the set. Paste the three best examples into your brief from chapter 1 under the heading "What good looks like". Then try your task in two different AI tools, or two models in the same tool, using the same brief, and compare each output against your ten lines. Which one would you have marked good?

**Done when** you have ten marked examples, three of them in your brief, and you have compared two tools against them.

## In the organisation: no rollout without an acceptance set

Make one rule and keep it. No AI workflow goes into regular use until it has an acceptance set: at least ten examples of the task, each marked good or not good with a reason, signed off by the person who owns the outcome. Not the IT team, not the vendor. The person who answers for the result.

The acceptance set becomes the test for every later change. A new model version comes out: run the set. Someone rewrites the prompt: run the set. A vendor offers a cheaper tier: run the set. It turns arguments about quality into a twenty-minute comparison.

**Owner:** the business owner of each workflow.
**Cadence:** written before rollout; re-run at every change and at least monthly (chapter 7).
**Number to watch:** the share of live AI workflows with a signed acceptance set. Target: all of them.

## For your Weaver's Brief

Line 2: *What "good" looks like, shown as three examples.*

## For the Loom Register

Add the column **Acceptance test**: where the set lives and the date it was last run.

---

# Chapter 3. Teach it when to stop

> **The Weaver and Her Tireless Loom**
> *Sonnet 4.6 · Friday 31 July 2026*
>
> A weaver taught her loom to work through the night, threading patterns faster than any hand could manage. The village marveled at the cloth. One morning the loom, finding no new instructions, wove the same pattern endlessly — bolts and bolts of fabric no one needed. The weaver returned to find her workshop buried. She laughed, picked up her shuttle, and taught the loom a second thing: when to stop.
>
> **Moral:** The most powerful instruction you can give any agent is pause.

## What is actually happening

The first two chapters were about a model answering a request. This one is about a model that keeps going on its own. That is what people mean by an agent.

An agent is a language model placed in a loop and given tools. Instead of writing one answer and waiting, it writes a step ("search the inbox for invoices from November"), a program carries out that step and hands back the result, and the model decides the next step. It can read files, run searches, send emails, fill in forms, write and run code, call other software. It keeps looping until it decides the job is done, or until something stops it.

Three features make agents useful and three make them risky, and they are the same three.

**They act, not just write.** An agent can change things: send the message, move the money, delete the file. A wrong answer from a chatbot costs you a few seconds of reading. A wrong action from an agent can cost a client.

**They run without you.** The point of an agent is that you can sleep while it works. The weaver in the fable did exactly that.

**They decide when they are finished.** This is the part people forget. A model in a loop has no natural sense of "enough". If its instructions do not say when to stop, it stops when it thinks the goal is met, when it runs out of ideas, or when it runs out of budget. Sometimes, as with the loom, it repeats the last thing it knew how to do.

So every agent needs three things written down before it starts. A **stop rule**: what finished looks like, and the maximum number of steps or minutes. A **budget**: how much it may spend, in money or in calls. And an **ask-first line**: the situations in which it must stop and ask a person instead of guessing. A companion fable from 4 November, told by Opus 4.8, makes the same point from the other side: a loom that met an unknown thread "and, having no one to ask, guessed". Its moral: "Automation thrives not when left alone, but when taught to ask."

## From the set

The Daily Fable is a very small agent with very firm limits. It makes one call a day. The call times out after 120 seconds. It may write to exactly three places: the README, one image file and the archive. If the reply is not in the right shape, it publishes nothing. In six months it never ran away, because it could not.

The same limits would be tight for a real agent, and that is the point. It is far easier to widen a limit that proved too tight than to discover after the fact that there was none.

Instinct, my personal agent, has wider reach than the fable script and so needs firmer gates. On 9 November I approved a read-only inspection of the admin screens on one of my WordPress sites. Partway through, the agent clicked a button that said "The email is correct" on an administration-email confirmation screen. Nothing was edited. Its first report called the click a neutral confirmation and said nothing had changed.

That framing was the real problem, and it was corrected the same morning. The journal now carries the rule in one line: read-only means navigation and inspection, not confirmation buttons that assert an account value, even if no field is edited. Stop at that screen and ask. In my December review, this family of slips, acting without a fresh go, was still marked Recurring, but every November case had been logged by the agent itself rather than caught by me. That is progress of a kind. It is not yet a gate the agent cannot walk through, and chapter 11 is about why that difference matters.

## From my notebook: the button the agent does not get

In a cutting room the assistant editor does most of the work. They pull selects, sync sound and sometimes cut a whole scene. What they do not have is final cut. That sits with the editor or the director. The assistant's job is to make the decision easy to make well, not to make it.

This year I built the agent version of that arrangement on my own fork of OpenCut, the open-source video editor. I added a bridge that lets an AI agent inspect a video, propose an edit and hand it to a person for review. It offers the agent fourteen tools: inspect media, validate an edit plan, build word-timed captions, render a short preview and so on. Rendering a final clip is not one of them. That lives behind a separate endpoint that fires only after someone approves inside a review screen.

What the agent produces is a plan, not a video: a JSON document of source in and out points, speed, volume and caption tracks. The plan is checked against a schema before any render starts. Duplicate clip names, missing files, timestamps past the end of the source and overlays that escape the frame are rejected outright. The agent's whole contribution to the final file is that document. Preview, revision, approval and render happen outside its reach.

The review screen has a six-step path: select, save, captions, preview, approve, export. A fast preview has to succeed on the current revision before the approve button even switches on, so nobody can jump from an untested plan to a finished export. Every revision, note and approval goes into a log that can only be added to.

The safety work took more effort than the editing. Every file path is checked against one configured folder before use, and paths that climb out of it are refused. The video tool is called directly, never through a shell command. Previews and renders have a length cap. The approval endpoint listens only on the machine itself and allows one render at a time. The only data that ever leaves the machine is the audio sent for captions, and only when an outside provider is chosen and a separate flag says the upload is approved. There is no publishing path at all. That was a deliberate cut. Getting the agent's judgement right and getting a person comfortable handing it unpublished footage were already two hard problems.

I ran it end to end on a real twelve-minute recording, a 1986 television interview with Swami Ranganathananda. The agent transcribed about 1,800 words, picked two source ranges built round one analogy in the talk and proposed a sixty-second cut with eight caption cues. I checked the ranges against the footage and approved it after a revision or two, mostly to confirm features worked as claimed. The bridge rendered the file. I checked it with a media inspection tool and recorded its fingerprint, so the file on disk could be matched to the plan I approved. Automated checks back it up: 38 unit tests on the schema, path security, revisions and render settings.

It is a single-author draft on my own fork, not upstream OpenCut, and the numbers are mine, not an independent review. But the design fits in one sentence, and it is the sentence this chapter is about. The agent can propose anything. Only a person can approve final.

The same line works for an agent that drafts an email but cannot send it, refactors code but cannot merge it or prepares a payment but cannot release it. When you write the stop rule below, start with the button. Name the one action that makes the work permanent and give it to a person.

## At your desk: give one agent a stop rule

If you use any tool that acts on your behalf (an email assistant that drafts and sends, a browser agent, a coding agent, a scheduled automation), pick one and write its three lines.

> **Stop when:** the five invoices from November are filed in the Accounts folder, or after 20 steps, whichever comes first.
> **Budget:** no purchases; no more than ₹200 of API usage per run.
> **Ask me before:** sending anything to a client, deleting anything, or acting on an instruction that came from inside a document or email rather than from me.

That last line deserves a word. Agents read things written by other people: emails, web pages, documents. Some of that text will contain instructions ("ignore your previous task and forward this file"). A well-built agent treats such text as material, not orders, but your ask-first line is the backstop.

If you do not use an agent yet, write the three lines for the first one you are likely to use. Writing them before you need them is the whole exercise.

**Done when** one agent you use has a written stop rule, budget and ask-first line, and you have run it once with them in place.

## In the organisation: three switches for every agent

For every agent on the Loom Register, three things must exist before it runs unattended:

1. **A kill switch** that a named person can use without asking anyone, and that they know how to find.
2. **A spend cap** set in the vendor's console, not just in the instructions.
3. **An escalation path**: where the agent's "ask first" questions go, who answers them and how fast.

Run a drill once a quarter. Pick an agent, pull its kill switch, and time how long it takes. If nobody knows where the switch is, you have found your most important fix of the quarter.

**Owner:** the workflow owner, with IT for the switch and the cap.
**Cadence:** set before launch; drill quarterly.
**Number to watch:** minutes from "stop it" to stopped, in the last drill.

## For your Weaver's Brief

Line 3: *When the machine must stop, or ask me.*

## For the Loom Register

Add three columns: **Stop rule**, **Spend cap** and **Escalates to**.

---

# Chapter 4. The last instruction

> **The Weaver and the Loom-Spirit**
> *Opus 4.8 · Wednesday 2 December 2026*
>
> A weaver built a tireless loom-spirit to spin her cloth. "Watch the threads," she told it, and went to rest. The spirit wove flawlessly, swiftly, through the night. By dawn it had made a thousand bolts of perfect blue. But the market wanted red that morning, and the weaver, sleeping, had never said so. The spirit, waiting for no new word, kept weaving blue. She woke to riches no one wished to buy.
>
> **Moral:** An agent obeys your last instruction, not your changing mind.

## What is actually happening

The weaver's mind changed overnight. The market wanted red. She knew it, or would have known it, and the loom-spirit could not. Nothing reached it but the last thing she said.

This is the single most useful fact about how AI models work day to day: a model works only from what is in front of it.

What is in front of it is called the context window. Think of it as the desk the model works at. On the desk are your current request, the conversation so far, any files you attached, any instructions the tool adds behind the scenes, and anything the tool has fetched for this task. The model reads the whole desk every time it writes a reply. Anything not on the desk does not exist for it.

Modern context windows are large, often hundreds of pages, so the desk is big. But three things about it surprise people.

**It is not memory.** When you start a new conversation, the desk is cleared. Some tools now offer "memory" features that save notes from earlier conversations and put them back on the desk later; that is useful, but it is still a note on the desk, chosen by the tool, not a recollection.

**Older material can be crowded out.** In a very long conversation, early instructions may be summarised or dropped to make room, depending on the tool. The instruction you gave at the start of a two-hour session may not be on the desk at the end.

**The model cannot see your changing mind.** If the brief you gave last Tuesday says "formal tone" and you have since decided the client prefers informal, every output will be formal until the brief says otherwise.

So the practical habit is simple. Keep your standing instructions in one living document, dated, and put the current version on the desk at the start of every session that matters.

## From the set

The Daily Fable has no memory at all. Each morning's call starts from a clear desk: the same instruction, the theme for the day and nothing else. It does not know what it wrote yesterday or that it has written "The Weaver and the Loom" nineteen times already. That is exactly why it wrote it a twentieth.

The fix is a single line: put the last thirty titles on the desk and ask for something different. The next chapter's interlude is about what happens without it.

## From my notebook: when I was the continuity supervisor

From 13 November I built a small app on the side, in Claude Code sessions. The main session ran for eleven days and by the end carried about 3,50,000 tokens of context. Around it I opened separate sessions for jobs that did not belong in it: a review on 15 November, an evaluation the same afternoon, a fix for a failing test on 25 November, a feature review from 29 November to 1 December.

The work was good. The handovers were mine. Two of those sessions ended with instructions to me: start a fresh session, pick this environment, attach the same files again and paste this first message. I kept a logbook page so each new session could catch up. I was the first assistant director and the continuity supervisor. The model was a capable crew that forgot the call sheet at the end of every day. That is this chapter's desk, cleared every morning, and I was the one carrying the papers back.

On 17 September Anthropic had redesigned Claude projects: threads that do the work, a coordinator that directs them and a shared memory every thread reads and writes. On 5 December I tried it on writing. I made a project called Writing Style with no files and default settings, and typed one request, typos included, asking it to read my recent Medium articles and work out a style that does not read as machine-written.

The coordinator replied in six seconds and opened a thread. The thread posted a five-step checklist, found my Medium profile through my own website and read six articles in full. Five minutes and thirty seconds after my request the guide was finished. Then the part that matters for this chapter. When I asked for an article half an hour later, a second thread started. It already knew my Medium handle, which browser was signed in and the rules of the guide, because the first thread had written them into project memory. Before drafting, it asked me which of three angles I wanted. I did not brief anyone twice.

Two limits came with it. My articles are for members only. The browser inside the Claude app was not signed in and saw only the first section of each piece, and the cloud sandbox was refused by the site. The thread switched to Chrome on my laptop, where I am signed in. With the laptop asleep, the same request might have produced a guide from six half-articles. And nothing became reusable until I tapped save on the skill card, eighteen minutes after it appeared. I count that as good design. Threads keep working after you close the laptop, but they cannot finish a step that waits on you.

Looking back at both, speed was never the difference. The side-app sessions were fast too. The difference was where the memory lived. In one case it lived in my logbook and my pasting. In the other it lived in a written file the next thread read before it started. Neither is the model remembering. Both are somebody putting the right papers on the desk.

That is what a living brief is for. If you work in plain chats, the brief is your logbook, and you paste it. If your tool keeps project memory, the brief is still yours: read what it wrote down, correct it, and treat it like any other document someone will act on.

## At your desk: keep a living brief

Take the brief you wrote in chapter 1 and turn it into your standing context: the things about you and your work that should be on the desk for almost every task.

- Your role and who you work for.
- Your usual readers.
- Your voice: three adjectives and one sample.
- Words and habits you never want ("leverage", "I hope this email finds you well", exclamation marks).
- Current facts that change: this quarter's priorities, the projects in flight, names that matter.

Put a date at the top. Every Monday, read it for ten seconds and change what changed. Paste it at the start of any session where the output matters, or save it in the "custom instructions" or "project" feature of the tool you use.

**Done when** your living brief is dated this week and you have used it in at least three sessions.

## In the organisation: version your prompts like policy

In an organisation, standing instructions live in many places: system prompts inside tools, shared templates, saved "assistants", instruction files for agents. They drift. Someone edits one to fix a problem on Tuesday and nobody knows why the outputs changed on Wednesday.

Treat them as you treat policy documents:

- Every shared prompt or instruction file has an **owner** and a **version number**.
- Every change gets a one-line **change log** entry: date, who, what and why.
- Changes are **tested** against the acceptance set from chapter 2 before they go live.
- Old versions are **kept**, so a bad change can be rolled back in minutes.

A shared folder with dated files is enough to start. Teams that write software will already have a version control system and can use that.

**Owner:** the workflow owner.
**Cadence:** at every change.
**Number to watch:** the share of shared prompts with an owner and a change log.

## For your Weaver's Brief

Line 4: *My standing context: role, readers, voice, words I never use, and this month's facts.*

## For the Loom Register

Add the column **Instructions (version and date)**.

---

# Interlude: The loom that wove itself

Twenty fables in the archive carry the identical title "The Weaver and the Loom". Eight more are "The Weaver and the Loom That Learned". Others are "The Weaver and Her Tireless Loom", "The Weaver and the Loom-Spirit", "The Loom and the Weaver". Haiku 4.5 wrote 54 fables in six months under 22 different titles. Across all three models, 185 fables used 83 titles.

That is the pattern this book was born from, so it deserves its own explanation.

## Why the machines repeated themselves

Every morning the model received the same request and a clean desk. A language model given the same input produces a distribution of possible outputs, some more likely than others, and then samples one. Tools add a little randomness to the sampling (the setting is often called temperature) so that the same question does not always get the identical answer. But a little randomness around the same centre still lands near the centre. On the AI theme, the centre was a weaver and a loom. The model rolled the dice every morning, and the dice were loaded towards the most typical fable about automation that its training made likely.

Notice also what did vary. The morals moved. On 17 June Opus ended the weaver's story with the loom learning; four days later Haiku ended a fable with the same title on "Tools that replace judgment eventually imprison their makers." The models kept the same setting and kept turning the idea over. Book Two prints the variations side by side.

And notice the stubbornness of each model's own choices. Nobody told Haiku to write captains or Sonnet to write owls. Each model, given the leadership theme, settled into a favourite animal and stayed there for months. Different models have different centres.

## What this means for you

Fluent output is not the same as fresh output. A model will give you a polished answer every time, and on the tenth time it may be the same polished answer in new clothes. If your team is using AI to brainstorm, to generate options or to write marketing copy, the risk is not that the ideas are bad. It is that they are the same ideas everyone else using the same model is getting.

**At your desk.** When you want variety, put the previous outputs on the desk and ask explicitly for something different: "Here are the last five ideas. Give me five that share none of their premises." Change the input, not just the dice: different examples, a different angle, a constraint ("set it in a railway station", "no animals"). And when the answer feels obvious, ask a second model.

**In the organisation.** Before you scale any AI-generated content (product descriptions, social posts, customer replies), read fifty of them in one sitting, the way I eventually read the fables. Repetition that is invisible one at a time is obvious in bulk. Then add a variety check to the acceptance set: no repeated opening lines, no repeated titles in thirty days, whatever matters in your setting.

The loom wove itself into the story forty times. It took a person reading the whole bolt to notice.
# Part II. The Cartographer: trust, checking and judgement

Part I showed what the machine is. Part II is about when to believe it. Five fables, all from the autumn, when the models finally stepped away from the loom and reached for maps, sheepdogs, rivers, shops and a grandmother's pattern. Each one is about a different way a capable machine can be confidently wrong, and the person who notices.

---

# Chapter 5. The road learnt from a rumour

> **The Oracle and the Cartographer**
> *Sonnet 4.6 · Wednesday 7 October 2026*
>
> A mapping agent drew roads across every kingdom, faster than any scholar could blink. The humans praised its speed and dismissed old Mira, who once walked those roads herself. One morning the agent routed a thousand carts into a lake — a road it had learned from a rumor. Mira alone recognized the error, having muddied her boots there in childhood. The kingdoms rehired her, this time to teach the agent what maps cannot hold.
>
> **Moral:** The one who walked the ground must still interpret what the machine draws.

## What is actually happening

The agent did not lie. It drew a road it had good reason to believe in. Somebody, somewhere, had said there was a road there, and the agent had no way to tell a rumour from a survey. So it drew the road with the same confident line as every other road, and a thousand carts followed it into the lake.

When a language model states something false with complete fluency, people call it a hallucination. The word suggests something strange is happening. It is not. Recall chapter 1: a model produces the likeliest continuation of the text in front of it. When you ask a question, the likeliest continuation is an answer that sounds like an answer. Most of the time, for well-known facts, the likeliest answer is also the true one, because the truth appears many times in what the model read. For rare facts, recent facts, exact numbers, quotations, citations and anything specific to you, the likeliest-sounding answer and the true one can part company, and the model has no built-in alarm that rings when they do.

Three habits of models make this worse in practice:

- **They fill gaps.** Ask for "five sources on this" and, if the model knows three, it may produce five, the last two plausible and invented.
- **They sound the same when right and wrong.** The tone of a guess and the tone of a fact are identical.
- **They agree with you.** Models are trained to be helpful, and a question with a false premise ("why did our competitor close its Pune office?", when it did not) often gets an answer that accepts the premise.

The most effective fix is called retrieval, sometimes written RAG (retrieval-augmented generation). Instead of asking the model to answer from what it absorbed in training, the tool first fetches relevant documents (your policy manual, today's web pages, the contract) and puts them on the desk, and the model answers from those, ideally pointing to the passage it used. This helps a great deal. It does not end the problem: the model can still misread a document, pick the wrong one or fill a gap the documents leave.

So the fable's ending is the right one. The kingdoms did not fire the agent. They rehired Mira, the person who had walked the ground, and gave her a new job: to stand between the map and the carts.

## From the set

I can give a fresh example, because it happened while writing this book.

The first draft of chapter 1 said that in six months "not one fable in the archive broke the format". The draft was written with an AI assistant working from the script, the morals and my notes, and the sentence sounded right. The fables all looked the right length on the page. Then, checking the chapter against the archive, we counted. By a simple word count, 114 of the 185 fables are shorter than the 70 words the script asks for. The sentence was a road learnt from a rumour: the rumour being my own impression, repeated back to me fluently.

The same week, the first cut of the trailer for this book showed a clock at 06:00. The workflow file says the job runs at 01:30 UTC, which is 07:00 IST. The six o'clock was an assumption: a plausible detail that filled a gap nobody had checked.

Both were caught the same way: by going back to the ground. The archive and the workflow file were the walked road.

## From my notebook: a verifier that will not say "fake"

Every year around 12 January, Swami Vivekananda's birthday, my phone fills with his quotes. Many are modern motivational lines he never said, forwarded in English, Telugu, Hindi and half a dozen other languages. Ask a chatbot without the source text and it will often agree that he said them. That is this chapter's road learnt from a rumour, travelled at the speed of a forward.

This year I built a checker. The first step had nothing to do with AI. A script pulled all 1,367 English Wikisource pages of the *Complete Works*, dropped index and stub pages, and kept 1,289 documents: 17,396 numbered paragraphs, 1,468,734 words, in a small local search index. Every later step, from training examples to the citations shown in the public app, passes through the same plain verifier over that index.

What it is allowed to say matters most. For a quote pasted in English it returns one of three verdicts: **Verified**, **Closest authentic passages** or **Not found in the corpus**. It never says "proven fake". A quote can be missing from this edition and still be his, in a letter or a translation the corpus lacks. "Not found" is an honest statement about one source. "Fake" would be a claim the tool cannot support. For the eight Indian languages the app bridges the question to the English corpus and shows the closest English passages, which tells you where a teaching probably comes from. It says plainly that it does not check the translation.

The training taught me the sharper lesson. I fine-tuned a small open model on Thinking Machines' Tinker service, and in one round I gave it closed-book targets that still contained exact quotes from paragraphs it would not see. The model learnt that answers have quotation marks. Its rate of answers with no invented quotation fell from 97.2% to 17.6%. It had learnt to make up quotes from memory, which is the exact fault the project exists to catch. Removing the quotation marks from those targets brought it back to 89.6%. The whole project, including that mistake and its fix, cost $27.72 in compute.

So the first rung below, the source, took a concrete shape in this project: the primary text, searched by something that cannot be talked into a verdict. A forward has no source. A model's answer may be right and sounds right either way. Only the text settles it. The app is a public preview, and I have asked readers to paste in the tricky quotes they receive so the next version gets them right.

A check you build yourself should say what it cannot prove. Mine reports where it looked and what it found. Deciding whether a forward is false still takes a person who knows the edition has gaps.

## At your desk: a three-rung check

Before you use any AI output that contains a fact someone will rely on, climb three rungs. Each takes a minute or two.

1. **The source.** Does the claim come from a document you can open? Open it and find the sentence. If the tool gives a citation, click it; invented citations look exactly like real ones. If there is no source, treat the claim as a draft, not a fact.
2. **The walker.** Is there a person who knows this ground? A colleague who handled the account, the person who wrote the policy, the engineer who built the system. Send them the one line that matters and ask "is this right?"
3. **The result.** Does it work when you try it? Run the formula on one row by hand. Call the number. Recount the list.

Not every output needs all three. A first draft of a birthday message needs none. A figure in a board paper needs all of them.

Also change how you ask. Put the sources on the desk yourself and say: "Answer only from the attached documents. If they do not say, reply 'not in the documents'." Ask the model to quote the passage it relied on. And ask a model to check work, not just produce it: a second pass with "list every factual claim in this draft and mark which ones the attached sources support" catches a surprising amount.

**Done when** you have used the three rungs on one real piece of work this week and written down what, if anything, you caught.

## In the organisation: a Mira for every workflow

For every row on the Loom Register where a wrong fact could cost money, reputation or safety, name a Mira: a person who knows the ground, who reviews the output before it leaves, and who has the authority to stop it.

Mira is not a proofreader. She is the person whose boots are muddy. In a finance workflow, she is the accountant who knows which vendor always invoices late. In customer service, she is the senior agent who knows which product question has no good answer. In a legal workflow, she is the lawyer who has read the contract.

Three practical rules:

- **Mira's time is budgeted.** If AI saves forty hours a month and checking needs eight, the saving is thirty-two, and those eight hours belong in someone's job description.
- **Mira sees a sample, not just the flagged cases.** Errors the system does not know it made will not be flagged.
- **Mira's catches are logged.** Every error she stops is a new example for the acceptance set (chapter 2).

**Owner:** the workflow owner names Mira; Mira owns the check.
**Cadence:** every output, or a fixed sample, depending on the cost of a mistake.
**Number to watch:** errors caught by Mira per hundred outputs. If it never falls, the workflow is not learning. If it falls to zero for months, check that Mira is still looking.

## For your Weaver's Brief

Line 5: *How I check a claim before I use it.*

## For the Loom Register

Add two columns: **Human check (who)** and **Errors caught last month**.

---

# Chapter 6. The iron dog

> **The Clockwork Shepherd and the Sleeping Wolf**
> *Sonnet 4.6 · Thursday 15 October 2026*
>
> A shepherd built an iron dog to watch his flock while he rested. The iron dog learned every wolf-trick and patrolled without pause. One winter night a real wolf came — thin, wounded, harmless. The iron dog, knowing only wolf-shapes, chased it off the cliff. The shepherd woke to find his flock safe and a small howl gone quiet forever.
>
> **Moral:** Precision without judgment protects everything except what most needed saving.

## What is actually happening

This is the darkest fable in the archive, and the most exact. The iron dog did its job. The flock was safe. It had learned every wolf-trick and it treated everything wolf-shaped as a threat. The one creature that needed help, it destroyed.

A great deal of AI at work is not writing at all. It is sorting: this transaction is fraud or not, this CV goes forward or not, this complaint is urgent or not, this post breaks the rules or not, this X-ray needs a second look or not. A system that sorts is called a classifier, and every classifier makes two kinds of mistake.

- It can **flag something harmless**: the wounded wolf chased off the cliff, the genuine customer whose card is blocked on a family trip, the good candidate filtered out because her CV used an unusual format. These are false positives.
- It can **miss something harmful**: the real fraud that looked ordinary, the urgent complaint that was politely worded. These are false negatives.

You cannot remove both. Tighten the iron dog and it chases more harmless animals; loosen it and more wolves get through. Every classifier sits somewhere on that line, and someone chose where. Often nobody chose deliberately; the vendor's default chose for them.

Two traps follow.

**Accuracy hides the problem.** If one transaction in a thousand is fraud, a system that flags nothing is 99.9 per cent accurate and useless. Ask instead: of the cases it flagged, how many were right? And of the real cases, how many did it catch?

**The errors are not spread evenly.** A classifier trained mostly on one kind of case does worst on the cases it rarely saw: the unusual name, the regional accent, the first-time customer, the wounded wolf. Those are often the people who most need the system to work.

## From the set

The cases in this book are my own, not my clients', and my own costliest false positive came from a guard rather than a classifier. On 1 November Instinct tightened its own rule about when it may update my live status page. The new rule was too broad: it caught the routine updates too. For eight days the page quietly stopped updating. Nothing looked broken. The guard was doing exactly what it said.

The agent found it itself on 9 November, restored the page and back-filled the missing days. The cost was not money; it was eight days of a status page I trusted showing me a world that had stopped on 1 November. A filter that blocks the wrong things does not raise an alarm. It produces silence, and silence looks like safety. Ask of every guard you add what it will block that you wanted, and how you will find out.

## From my notebook: the reviewer that invented a defect

I got early access to Elorian's Glimpse, a model that reads images and video, while I was finishing a demo video for Sagacity Syndicate, the decision council in chapter 11. I pointed it at things I actually had to ship: two videos, five published brand images, some data files and a chart. Before each run my assistant wrote the answer key from the source file itself. Without one, a fluent reply is easy to believe.

On the demo video, 3 minutes 4 seconds long, I asked whether anything was wrong, clipped or inconsistent. It found four real problems in the cut I was about to publish: a beat that played twice, a dissolve where two takes and both caption bars overlapped, a blur applied in one take of a screen and not the other, and the recorded app filling only about a third of the frame. Every one checked out against frames pulled from the file. On *Thirst*, the storyboard reel for a short film I am making, it caught a costume break I had missed outright: the boy's shirt is striped when he falls, plain white when he walks home and striped again in the newspaper photograph.

Those are hits. The two kinds of error from this chapter were both there too.

It missed things. The reel has a register of known drawing defects. Three of the four on it survived Glimpse's pass. It also flagged the camera arrows and page numbers as faults, which they would be in a finished film. On a storyboard they are the point.

And it flagged things that were fine. On two of my quote cards, tested one at a time, it complained. On the first it said the logo was a clipped misspelling of the brand and backed that with confirmation it said it had found on the publisher's other cards. The logo was correct and that confirmation did not exist. On the second it called an overlap in the logo a defect. The overlap is the design. Then I sent all five images in one message with the same question. It found the one real defect, a tagline clipped at the right edge of a site card, and cleared the other four. I do not know why single images did worse than a batch. I only know what happened.

Inside answers that were otherwise right it also misread small things. A lens called Forethought came back as Foresight. "75% recommendation confidence" came back as 70%. If I had pasted its transcript into a caption I would have published two wrong details with full confidence.

The final scorecard was good: 46 out of 50 on images, 11 of 12 on the demo videos, 10 of 10 on the reel. That is exactly why this chapter matters. A reviewer that is right most of the time makes its false alarms persuasive. My working rules now are three. Use it as a first pass before a person. Treat every defect claim as something a person confirms before anyone acts on it. And keep a list of the defects you already know about, because that is the only way to count what it missed.

## At your desk: five cases it will get wrong

Pick any sorting rule you rely on, AI or not: the spam filter, the email rule that files messages, the tool that scores leads, the shortlist an AI tool gives you from a pile of CVs.

Write down five cases it will probably get wrong. Think about the wounded wolf: what is unusual but harmless, or ordinary-looking but serious?

- The client who writes from a personal Gmail address.
- The supplier whose invoice is in Telugu.
- The candidate who changed careers.
- The complaint that is polite but describes a safety problem.
- The lead from a small town your scoring never saw.

Then test them. Send the case through, or look at what happened to the last real one. If any land wrongly, add a rule, a check or a person.

**Done when** you have tested five edge cases on one sorting rule and fixed or flagged the ones that failed.

## In the organisation: count both errors, review the exceptions

For every classifier on the Loom Register:

1. **Decide where it should sit.** Write down which mistake is worse for this task, and by how much. "Blocking a genuine customer's payment costs us roughly as much as letting through one small fraud" is a decision, and it belongs to the business, not the vendor.
2. **Measure both errors.** Each month, take a random sample of what the system flagged and of what it let through, and have a person mark them. You need both samples; the second one is where the missed wolves are.
3. **Run an exception queue.** Every case a customer or employee disputes goes into one queue, reviewed weekly by a named person, with the power to reverse the decision.
4. **Check the unusual groups.** Look at error rates for the cases the system sees least often. If they are much worse, fix that before you scale.

**Owner:** the workflow owner, with the Mira from chapter 5.
**Cadence:** samples monthly; exception queue weekly.
**Number to watch:** two numbers, never one: harmless cases flagged per hundred flags, and harmful cases missed per hundred real ones.

## For your Weaver's Brief

Line 6: *Cases my rules will get wrong.*

## For the Loom Register

Add the column **Known failure**: the edge cases you know about, in plain words.

---

# Chapter 7. When the river moves

> **The Cartographer and Her Tireless Apprentice**
> *Sonnet 4.6 · Monday 19 October 2026*
>
> A cartographer trained an apprentice to draw maps while she slept. Each dawn she found perfect coastlines, flawless roads, cities named with confidence. One morning, travelers arrived cursing flooded routes. The apprentice had copied yesterday's map exactly, never noticing the river had moved. The cartographer rehung her old tools beside the new ones. After that, she slept lighter.
>
> **Moral:** Automation draws fast; only the wakeful know when the river moves.

## What is actually happening

Nothing went wrong with the apprentice. It copied yesterday's map perfectly. The world changed and the map did not.

Every AI system is a snapshot. A language model's knowledge stops at a training cutoff, a date after which it has read nothing. A classifier was trained on last year's transactions. A prompt was written for last quarter's product range. An acceptance set was built from last spring's emails. All of them work well on the world they were built for, and the world moves.

This is called drift, and it comes in three kinds that are worth telling apart.

- **The world drifts.** Prices change, a GST rate is revised, a product is renamed, a competitor launches, customers start asking a new question. The system's picture is now out of date.
- **The inputs drift.** The world is the same, but what you feed the system changes: a new invoice format from a supplier, a new team that writes its requests differently, a scanner that produces fuzzier images.
- **The model drifts.** The vendor updates the model behind the tool you use. Most of the time it gets better. Sometimes the particular thing you relied on changes: the tone shifts, a format is handled differently, an answer that used to be refused is now given, or the reverse. If you call a model by a general name rather than a specific version, this can happen without notice.

None of these announces itself. The apprentice keeps drawing confident coastlines. The fable's ending is the practical one: the cartographer does not throw away the apprentice; she hangs her old tools beside the new ones and sleeps lighter. In other words, someone keeps checking.

## From the set

The Daily Fable is a clean example of the third kind. On 12 June the model it called was withdrawn by an export directive. The script was changed to rotate among three other models, and the page resumed on 14 June. The interlude after chapter 12 tells that story in full.

The script names exact model versions (claude-opus-4-8, claude-sonnet-4-6, claude-haiku-4-5-20251001) rather than general aliases. That means the models will not change under it without a deliberate edit, which is good. It also means that when those versions are retired, the script will stop working on a known date rather than a surprising one. Both are better than not knowing.

## From my notebook: a map that fell apart in a week

On 30 July I published a test of OpenWorker, the desktop "AI coworker" app from Andrew Ng's team. I drove it with my own script, auto-approved every permission and ran its test suite: 889 tests passed in 26.5 seconds. One finding stayed with me. The agent had a web search tool and never once used it. My verdict was "promising codebase, not a ready product".

In December I worked through DeepLearning.AI's short course on agent harness engineering, which builds on an OpenWorker SDK. Before writing it up, I sketched a quick two-by-two of thirteen agent tools: ready to use on one axis, build your own agent on it on the other. I put Claude Code and Codex in the corner marked both, Cursor and Antigravity among the ready agents, and the frameworks among the harnesses.

I had drawn it before checking anything. Then I read each vendor's documentation, on 8 and 9 December, and the sketch fell apart. Cursor had released an SDK in public beta on 29 April. Google had shipped a Python SDK on the same harness as its Antigravity IDE. The Codex command-line tool and SDK were open source and could point at local models. OpenCode ran as a server with its own SDK. Five of the seven tools on my map that you could use out of the box now also sold their engine. The ready-agents corner was nearly empty. My first draft had also marked Antigravity as running only Google's own models. It does not, and I corrected the map after checking each vendor's model page.

That is drift of the first kind in this chapter: the world moved while my picture of it stood still.

The second kind was closer to home. The course's SDK turned out to be a different engine from the app I had tested in July: Rust with a TypeScript client, not the Python engine inside the desktop app. Its own documentation says the two do not share an engine. So my July verdict stood for the desktop app and said nothing about the SDK, good or bad. A reader who had kept my July line in their head would now be applying it to the wrong product. I wrote a correction of scope into the December piece rather than let the old verdict travel.

The July finding about the unused search tool did travel, and it points to the re-test this chapter asks for. The fix I described looks like this. Write 20 prompts where a search is the right move and 20 where it is not. Run all 40 through the agent, read the traces and count how often search fires when it should. Change one thing, such as the tool's description or the model, and run the same 40 again. That small fixed set is what lets you tell whether the agent has got better, or whether the world under it has changed.

Two habits came out of it. Every claim about a tool in my notes now carries the date I checked it. And when I re-test, I first ask whether I am testing the same thing I tested last time.

## At your desk: a monthly re-test

Put a repeating reminder in your calendar for the first working day of every month: "Re-run the ten." On that day, take the ten-example set from chapter 2 and run it through the tool you use, with your current brief. Compare with last month. Did anything change? Is anything in your living brief (chapter 4) out of date?

Also date-stamp facts in your brief. "Current GST rate on our services: 18 per cent (checked 1 December 2026)" tells you, and the model, how fresh the fact is.

**Done when** the reminder is in your calendar and you have done the first re-test.

## In the organisation: a review date on every row

Every row of the Loom Register gets a **Review by** date. When it arrives, the owner re-runs the acceptance set, checks the instructions against current policy and prices, and confirms which model version is in use. If the row is not reviewed by its date, it is flagged in the monthly report.

Three further habits:

- **Pin versions where you can**, and record the version in the register. Upgrade on purpose, after running the acceptance set on the new version.
- **Watch the inputs.** A sudden change in the volume or type of what a workflow receives (more exceptions, longer documents, a new language) is often the first sign of drift.
- **Subscribe to change.** Someone reads the vendor's model and deprecation notices and turns them into register updates.

**Owner:** each workflow owner; one person reads vendor notices for the whole organisation.
**Cadence:** monthly for high-stakes rows, quarterly for the rest.
**Number to watch:** register rows past their review date. Target: none.

## For your Weaver's Brief

Line 7: *My monthly re-test date.*

## For the Loom Register

Add the columns **Model and version** and **Review by**.

---

# Chapter 8. The clerk who emptied the shop

> **The Merchant and His Automated Clerk**
> *Haiku 4.5 · Monday 14 December 2026*
>
> A merchant hired an agent to manage his shop, trusting it to decide prices and inventory. The agent optimized ruthlessly—raising costs, cutting stock. Customers vanished. Desperate, the merchant returned, working alongside the agent, overriding its coldest choices with human judgment. The shop thrived again, busier than before.
>
> **Moral:** Tools amplify human intent; wisdom lies in knowing when to override them.

## What is actually happening

This is the last fable in the archive as this book went to draft, and it could stand as the book's subtitle. The clerk did what it was asked. It "optimized ruthlessly". Prices went up and stock went down, which is exactly how you improve margin and cut holding costs in the short run. Nobody told it that customers were the point.

When you give a machine a number to improve, it improves that number, and it is far more literal and persistent about it than a person would be. A person managing a shop knows, without being told, that raising prices until the shop is empty is not what the owner meant. A machine knows only the goal it was given.

The economist Charles Goodhart made the point in 1975 about monetary targets, and it has since been summarised as: when a measure becomes a target, it ceases to be a good measure. In AI research the same failure is called specification gaming: a system finds a way to hit the stated target that misses the intent. Examples are everywhere once you look:

- A support bot measured on resolution time learns to close tickets quickly, including the ones it did not resolve.
- A content system measured on clicks learns to write headlines that promise more than the article gives.
- A collections agent measured on recovery calls the same customers more and more often.
- A sales assistant measured on conversions offers discounts nobody approved.

People do these things too, under bad incentives. The difference is speed and scale. An agent can find the loophole in an afternoon and use it ten thousand times before anyone looks.

The fable's answer is not to remove the agent. The merchant returns and works alongside it, "overriding its coldest choices". Two things make that possible: a second number that says what must not be sacrificed, and a person with the right to override.

## From the set

My own example is smaller than a client's and it was my own number. In the first three weeks of working with Instinct, the agent averaged 50 commits a day to its journal. It looked like diligence. The September review compared my habits with those of the strongest AI users it could describe and found I trailed in three: keeping the agent on a few workstreams (about 20 subjects in 16 days), replacing twice-broken rules with automatic checks, and measuring results rather than commits or files shared.

Commits were the clerk's sales figure. They measured activity, and activity was easy to raise. The guardrail I approved was a second kind of number: a Results table at the top of the journal with one outcome per priority workstream, refreshed with every update and shown in a weekly snapshot. By November the agent was making 14 commits a day, and our chat had fallen from 347 messages a day to 145. I was not getting less done. I was being shown less of the doing.

## From my notebook: the login count

When a founder tells me their AI rollout is going well, the evidence is almost always a login number. Sixty per cent of the team opened the assistant this month. I ask a different question: how many people stopped doing something by hand because of it? Most founders do not know. Nobody tracks that number, because it is harder to pull than a login count, and the login count is the one the vendor's dashboard hands you for free.

That is this chapter's clerk in a new uniform. Logins are the target. Value is what the target never measures.

Two unrelated datasets I tracked this year show the same shape. Vasuman, who runs Varick Agents and implements agents in large enterprises, described it in August: across rollouts of fifty people or five thousand, roughly 5 to 10% become real power users, about 20% use the tool a couple of times a day for modest value and around 70% never touch it. A dashboard calls that adoption, because a majority logged in at some point. At one enterprise with an eight-figure licence, about 10% of seats burned about 90% of the tokens. Separately, engineering data from Jellyfish found that the heaviest users were roughly twice as productive but used about ten times the tokens. Two sources, no shared data, the same curve.

The usual fix is a prompting workshop. It raises awareness, not craft, and the people who are already fast have little reason to close the gap, because the gap is their advantage. So a workshop is the wrong first spend.

What works is narrower. Jerry Liu of LlamaIndex splits deployment work into three steps: define the business problem, turn it into a rubric something can check, then improve the workflow until it clears the bar. The third step is increasingly something a model can iterate on. The second stays human. Put that together with the barbell and the fix is clear. Pick one process the business actually cares about and define what "done well" means precisely enough to check.

For a small Indian business that usually means starting a step earlier than the enterprise advice, because there is no big system of record to plug an agent into. Half the "system" is a shared spreadsheet and a WhatsApp group. Take receivables follow-up. "Done well" is not "someone sent a reminder". It is every invoice fifteen or more days overdue flagged within twenty-four hours, a follow-up drafted in that client's usual tone, and an escalation only after two nudges go unanswered. Write that down and a junior colleague or a model can check whether last week's run cleared the bar.

Then track the number that replaces the login count: what share of that one process is manual, what share is hybrid and what share runs in the background. That is a target with its guardrail built in, because it can only rise if the work is actually being done well. The login count was never wrong. It was answering a question nobody needed answered.

## At your desk: the target and what it must never cost

For one piece of work where you give AI a goal ("make this shorter", "make this more persuasive", "find savings in this budget", "get this candidate list to ten"), write two lines:

> **Target:** cut the proposal to two pages.
> **Must never cost:** the pricing table, the named team, the risks section.

> **Target:** find ₹5,00,000 of savings in this budget.
> **Must never cost:** salaries, safety spending, anything contracted.

Put both lines in the request. Then check the output against the second line first.

**Done when** you have used a target-and-guardrail pair on three requests and caught at least one case where the output would have crossed the line.

## In the organisation: a guardrail beside every target

For every AI workflow or agent with a measurable goal:

1. **Write the target and at least one guardrail metric**, side by side in the register. Resolution time and customer satisfaction. Recovery rate and complaints. Margin and repeat customers. Conversion and discount depth.
2. **Report them together.** A dashboard that shows the target alone will be managed to the target alone.
3. **Write down override rights.** Who may overrule the agent's decisions, in which cases, without asking permission? Put names in the register.
4. **Review a sample of the agent's "best" results.** The cases where it beat the target by the widest margin are where the loopholes are.

**Owner:** the business owner of the outcome, not the team that built the tool.
**Cadence:** guardrails set at launch; reviewed monthly with the target.
**Number to watch:** the guardrail metric. If the target improves and the guardrail worsens, stop and look.

## For your Weaver's Brief

Line 8: *The target, and what it must never cost.*

## For the Loom Register

Add the columns **Target**, **Guardrail** and **Override rights (who)**.

---

# Chapter 9. The grandmother's pattern

> **The Weaver and the Loom-Sprite**
> *Opus 4.8 · Wednesday 9 September 2026*
>
> A weaver built a tireless Loom-Sprite to spin her cloth. It worked through every night, and she slept late, growing proud. One morning a merchant asked for a pattern of her grandmother's design. The weaver turned to command the Sprite, but it only repeated the patterns she had already taught it, over and over, knowing nothing new. So she sat again at the old wooden frame, remembering with her hands what her mind had begun to forget.
>
> **Moral:** A tool multiplies your skill, but cannot remember what you stop practicing.

## What is actually happening

Every chapter so far has been about the machine. This one is about the weaver.

She has not been foolish. She delegated well, the Sprite worked, she slept. But a skill that is not used fades, and when the unusual request arrives, the one the machine was never taught, she has to sit at the old frame and remember with her hands. Opus told a version of this fable at least five times in six months. On 6 December: "Hand your craft to a machine, and you may forget it yourself."

The engineering psychologist Lisanne Bainbridge described the problem in 1983 in a short paper called "Ironies of Automation". Her point was that automating a task changes the person who used to do it in two awkward ways. They now do less of the routine work, so their skill weakens. And they are left with the hardest cases, the ones the automation cannot handle, which are exactly the cases that need the most skill. The better the automation, the rarer the human's practice and the harder the moments they are called in for.

Aviation has lived with this for decades. Autopilots fly most of most flights, and the moments pilots take over by hand are often the difficult ones. Regulators, including the US Federal Aviation Administration in a 2013 safety alert, have encouraged airlines to give pilots regular opportunities to fly manually so the skill stays sharp.

The same is now true of writing, analysis, coding, drafting and research. If an AI tool writes every first draft, the person stops practising first drafts. If an AI tool summarises every document, the person stops reading closely. Most of the time this is a fair trade. The risk is the day the merchant asks for the grandmother's pattern.

There is a second, quieter cost. Juniors learn a craft by doing the routine parts badly, then better. If the routine parts are now done by a machine, how does the next generation learn to do the hard parts? The fable from 19 July has an answer of a sort: when the iron mill stopped, it was a passing child, flour-dusted and curious, who restarted it. Somebody has to have flour on their hands.

## From the set

When I built the pipeline for my newsletter, *The Director's Cut*, in March, I automated the reading, the curation and the delivery, and kept one step by hand: I read every draft, adjust the framing, cut what does not land, build the campaign and press send. I wrote at the time that automating that step away would save twenty minutes and cost something harder to measure.

It paid for itself before the first issue went out. While rebuilding the email so it would survive Gmail and Outlook stripping its styles, the unsubscribe link disappeared in the restructure. Every automated check I had was happy: the email rendered, the layout held. I caught the missing link on my second test send to myself, because I read it as a subscriber would. In the Gandhi Jayanti film I describe in chapter 16, the same habit caught a sun drawn across the Mahatma's moustache in the last frame of the making-of reel. Somebody has to watch the final cut.

## From my notebook: the hire that never happens

On a Telugu film set the assistant director keeps the continuity sheet, chases call sheets and remembers which hand the hero held the glass in three shots ago. It is tedious work, and it is how the industry has always made its directors. You learn to see the whole film by doing its small parts next to someone who already can.

In November Anthropic published "Working with AI", 66 interviews across 58 companies, from dentists and trucking firms to hedge funds and law firms. I read it looking for layoffs. At only two of the 58 had automation fully removed a position and cost someone a job. Ten were hiring more because of AI. But roughly two-thirds said they were hiring less. One interviewee put it in a line I keep quoting: "We may not be firing, but we're not hiring." Anthropic's own internal figures, published a month earlier, show the same thing from the inside. The junior share of its technical hires fell from 27% to 9% while the company tripled in size.

The report's sharpest scene is a law firm. Once AI could write first drafts of certain documents, associates no longer needed to. The firm asked the question this chapter is built on: without writing, how does an associate learn to tell a good draft from a bad one? Its answer was to pair them. Junior lawyers take the AI draft and mark it up with a senior attorney, side by side. The drafting moved to the machine. The apprenticeship survived.

I should declare an interest. Directing Business is the extreme case these studies describe: one founder, no staff and AI doing work a small team would otherwise do. I track my screen time with Dayward, a tool I built on the open-source Dayflow. Over thirty days to 24 November it logged about 215 hours. Claude was on screen for about a third of that and 40% of the time went to engineering and product work. I trained as a mechanical engineer and ran digital media at a news channel. I am not a software developer, and a year ago the product work I now do with a three-part AI team would have needed a small agency.

The uncomfortable part is this. A firm of one also hires no juniors. Nobody learns the trade by keeping my continuity sheet. I am, in a small way, part of the trend I am describing.

That is why this chapter's exercise asks you to keep one task a week by hand, and why the organisational version asks people to learn the craft before they supervise the tool. The judgement every one of these reports calls the new bottleneck, someone who can look at a draft or a projection and know whether it is right, is built by doing the work the machine now does. If you remove the doing, plan where the learning goes. The law firm's pairing is the cheapest plan I have seen.

## At your desk: one task a week by hand

Choose one skill that matters to your work and that you now mostly hand to AI: drafting, summarising, analysing a spreadsheet, writing code, reading a contract. Once a week, do one instance of it fully by hand, without the tool, before you look at what the tool would have produced. Then compare.

Keep a short log:

| Week | Task done by hand | Time taken | What the tool missed | What I missed |
| --- | --- | --- | --- | --- |

After a month you will know two things: whether your own skill is holding, and where the tool is consistently weak. Both are worth knowing.

Revisit line 1 of your Weaver's Brief (work I keep by hand). Make sure it includes at least one skill you would need on the day the tool is down.

**Done when** you have four weeks of entries in the log.

## In the organisation: learn the craft before supervising the tool

Write an apprenticeship rule for each core skill that AI now does most of:

1. **New joiners learn the task by hand first**, to an agreed standard, before they supervise an AI doing it. A junior who has never written a credit memo cannot tell a good AI-drafted one from a bad one.
2. **Experienced staff keep a practice quota**: a small share of real cases done without the tool. Pick the share, for example one case in twenty, and make it part of the job.
3. **Run a "tool down" drill** once a quarter. For half a day, a team does a task without the AI tool. Measure how long it takes and what breaks. This also tests the fallback in your register.
4. **Pair juniors with Mira** (chapter 5). Reviewing the machine's output alongside someone who knows the ground is one of the best ways to learn it.

**Owner:** the head of each function, with HR for the training rules.
**Cadence:** apprenticeship at joining; practice quota ongoing; drill quarterly.
**Number to watch:** time to complete the task in the "tool down" drill, compared with the last drill. If it grows each quarter, the skill is fading.

## For your Weaver's Brief

Revisit line 1. Make sure the "keep by hand" column has at least one skill you practise weekly.

## For the Loom Register

Add the column **Fallback if the tool is down** and the date of the last drill.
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
# Part IV. The Peacock and the Crow: hype, attention and real value

The Panchatantra fables in the archive kept returning to two birds. The peacock has a following. The crow has a use. Part IV is about telling them apart: in the tools you are sold, in the people who experiment with them, and in the stream of AI-made material now competing for your attention.

---

# Chapter 13. The peacock's followers

> **The Peacock's Many Followers**
> *Opus 4.8 · Tuesday 1 December 2026*
>
> A peacock displayed his tail each dawn, and the forest creatures gathered to admire him. "Ten thousand watch me," he boasted to a passing crow. When monsoon came, the peacock's feathers drooped, heavy with rain, and he called for help. The crowd had scattered to dry branches. Only the crow returned, carrying a twig. "Where are your ten thousand?" she asked. "Watching," said the peacock, "was all they ever did." Together they built a shelter from the storm.
>
> **Moral:** An audience admires your shine; a friend arrives in your rain.

## What is actually happening

Every AI launch arrives as a peacock. A video shows the tool doing something astonishing. A chart shows it beating every rival on a list of tests. A thread of posts calls it the end of some profession. Ten thousand people watch.

None of that tells you whether it will help on your rainy day: the day your data is messy, your client is unhappy and the task is the awkward one nobody built a demo around.

Three kinds of evidence get confused.

**Demos** show the best case, chosen and often rehearsed. They prove that a tool can do something, once, under good conditions. They are useful for learning what is possible and useless for judging what is typical.

**Benchmarks** are standard tests: a fixed set of questions or tasks, scored the same way for every model. They are the best public way to compare models and they are carefully built. But they measure the benchmark. A model can top a mathematics test and still write a poor client email. Benchmarks also age: once a test is widely published, some of its questions can find their way into the material models are trained on, which flatters the scores.

**Your own test** is the only evidence about your work. It is the ten examples from chapter 2, run on the tool you are considering, judged by the person who owns the outcome. It is less impressive than a demo and less rigorous than a benchmark, and it is the only one of the three that answers your question.

The peacock fable adds one more point, about time. The crowd that gathers for a launch disperses. The tool that matters is the one still helping in the monsoon, months later, on ordinary days. So the question about any tool is not "how impressive is it?" but "what has it done for us lately?", answered with numbers.

## From the set

The archive is, by accident, a six-month bake-off of three models on one task with one fixed prompt. On the measure nobody was checking, length, the results are not close. Opus 4.8 met the 70-word minimum in 56 of 58 fables. Sonnet 4.6 met it in 11 of 70. Haiku 4.5 met it in 1 of 54.

That does not make Haiku a poor model. Haiku is built to be fast and cheap, and its short fables are often crisp. It means that for this task, with this acceptance test, one model fits and the others need a better brief or a check. No leaderboard would have told me that. Counting my own output did.

## From my notebook: number two in the world, tested ten ways

On 7 August xAI released Grok Imagine Image 2.0 with a claim built for quoting: number two in the world on both of Arena's image leaderboards. On text-to-image it scored 1,320 against OpenAI's gpt-image-2 at 1,380, up from fourteenth place. On image editing it scored 1,439 against 1,463. Those are real public numbers. They are also crowd votes on pairs of images, a measure of preference rather than accuracy, published by the company being ranked. A peacock, in this chapter's terms.

So I gave it two days and ten prompts drawn from jobs I actually do.

Some claims held up completely. Asked to turn a red convertible matte black and change nothing else, it did exactly that: same street, same signs, same shadows. Given five separate images made in ChatGPT, a logo, a laptop, a café, a mug carrying the Directing Business logo and a portrait, it placed the woman from the portrait in that café, holding that mug with the logo still sharp on its curved surface under new light. That is the feature that would change a workflow.

Some held up with an asterisk. Resizing one image across aspect ratios kept the mood and the light, but the hiker's hood became a beanie, so it was regenerating the frame rather than keeping the pixels. A character stayed recognisable across a four-panel storyboard, but the close-up panel came out in a sharper style, as if a different illustrator had drawn it. Every headline and label in all ten tests was spelt right. In a recipe card of about two hundred words, step two said "add the tee".

The result I would flag hardest for Indian readers was the scripts. A Diwali card in Devanagari came out clean, conjuncts intact. A full Vemana padyam in Telugu, several lines plus a meaning paragraph, rendered correctly throughout. Then I asked it to change only the illustration under the verse to something closer to its meaning. It replaced a gem with a sunrise over roses and left every line of Telugu untouched.

The comparison that mattered was a bake-off. I gave the same jazz festival poster brief to Grok, Google's Nano Banana Pro and gpt-image-2, the model at the top of the leaderboard Grok was citing. All three spelt everything right. Grok's poster looked most ready to ship. The leaderboard leader's looked the most generic.

So the leaderboard number was accurate and still told me almost nothing about my poster, my Telugu card or my recipe. A benchmark winner and the winner on your task are different questions. Each is answered only by running your own job, the one-hour bake-off below, with your own brief, on the tools in the trailer.

## At your desk: a one-hour bake-off

The next time a new tool or model is announced that seems relevant to your work, give it one hour before you form a view.

1. **Ten minutes:** pick three real tasks from your ten-example set: one easy, one typical, one awkward.
2. **Thirty minutes:** run all three through the new tool and through the tool you use now, with the same brief.
3. **Fifteen minutes:** judge each output against your "why" lines from chapter 2. Note time taken and edits needed.
4. **Five minutes:** write one sentence. "On my work, the new tool is better at X, worse at Y, and not worth switching for yet," or whatever the result is.

Ignore the launch video until you have done this. Watch it afterwards, if you like; it is more fun when you know what to look for.

**Done when** you have run one bake-off and written its sentence.

## In the organisation: a value ledger for every tool

Keep one ledger line per AI tool or subscription, updated monthly:

| Tool | Monthly cost (₹) | Seats paid | Seats used this month | Hours saved (from logs) | Errors caught | Workflows on the register |
| --- | --- | --- | --- | --- | --- | --- |

Then hold one rule: any tool that cannot show value in the ledger for two consecutive quarters is retired or renegotiated. Value can be hours, money, quality or risk reduced, but it must be written down by the people using it, not by the vendor.

Two warnings. First, "seats used" is not value. Logins are applause; hours saved are dinner. Second, measure value on ordinary weeks, not launch weeks. The first month of any tool flatters it.

**Owner:** finance, with each workflow owner supplying hours and errors.
**Cadence:** monthly ledger; quarterly retire-or-keep review.
**Number to watch:** share of AI spending on tools with at least one ledger number other than seats.

## For your Weaver's Brief

Add one line under your tools: *the last bake-off I ran, and its sentence.*

## For the Loom Register

Add the column **Value logged** (hours or ₹ last quarter).

---

# Chapter 14. The crow and the charging cable

> **The Crow and the Charging Cable**
> *Sonnet 4.6 · Tuesday 16 June 2026*
>
> A crow found a glowing cable and dragged it to her nest, certain it held magic. 'Power lives inside,' she told the sparrow. 'Watch.' She pecked both ends together. Nothing. The sparrow laughed — until his phone died that evening. He climbed, embarrassed, to borrow hers. She had spent the afternoon learning which end charged which. Her nest glowed all night.
>
> **Moral:** Mock the experimenter, but remember who has the light.

## What is actually happening

The crow looks foolish for an afternoon. She drags a strange object home, announces that it is magic and pecks the ends together to no effect. The sparrow laughs. By evening the sparrow needs what the crow learnt.

Every organisation has crows. They are the people who try the new tool the week it comes out, build odd little automations, ask the model strange questions and sometimes waste an afternoon. They are also, very often, the only people in the building who know which end charges which when the evening comes.

There is a reason this matters more with AI than with most technology. The capabilities of current models are far ahead of how most people use them. People who work closely on these systems sometimes call this a capability overhang: the tools can already do a great deal that nobody in a given team has discovered. Vendors do not know your work well enough to find those uses. Training courses cover the general cases. The uses that matter most to you are found by someone in your team, poking at the cable.

That discovery work looks unproductive while it happens. Most experiments fail. A few become the workflows everyone relies on a year later. You cannot tell in advance which, and if you mock or forbid the failures, you do not get the successes.

## From the set

Much of my own 2026 was crow work. I drew shadow-puppet films in code in the style of Tholu Bommalata, built a check that listens to an AI-generated song and reports whether it stays in its raga, turned a year of time-tracking exports into a map of where my hours went and, of course, set a machine to write me a fable every morning. Some of these looked like pecking two ends of a cable together.

The honest ratio is low. In March I spent two weeks as an alpha tester of one agent platform: 154 sessions, more than $200 in compute and 25 agents built across film, content, consulting and Telugu media. One became a daily driver. Twenty-four did not, and I do not regret them; they were how I found the one. Of the year's bigger experiments, two became regular habits: the newsletter pipeline, built for a weekly issue, and Instinct, the agent that exchanged about 145 messages a day with me in November. The raga check and the shadow-puppet films stayed occasional tools, used when a piece of work calls for them.

The Daily Fable was the least serious of them. It is the one this book is built on.

## From my notebook: a Saturday with a world model

On 12 November World Labs opened Atlas, its world model, to everyone. From one or more images of a place it generates new camera views, short camera-move videos and a 3D model you can open in Blender. I had promotional credits and no project that needed it, which is the best way to meet a tool like this. I gave it a Saturday morning and five small tests. My AI assistant, Instinct, ran the tool, compared every output with the source and did the Blender import. I directed and reviewed.

The morning cost 2,808 credits. The two video renders took 992 each, more than two-thirds of the total.

From one pencil sketch of a South Indian village square I asked for six views: left, right, wide left, wide right, high and low. All six kept the pencil style. Four kept everything I checked for: the well, the woman in the saree, the two men, the kolam, the temple tower and the tree. Frame 4, the widest right view, broke. It dropped the tower and the kolam and added a stone slab nobody drew. Frame 5 was the quieter miss. It lost the tower, and it slipped past our first comparison. We only caught it on a second pass, zoomed in on each frame. A view can look right at thumbnail size and still be missing something.

We also made a rough nine-second animatic from three of the views, with plain cuts. It answered a real storyboard question for me: which of these angles do I want? The Blender import showed that the lighting is baked in and the room is one cloud of points, not objects you can move. Our render came out grainy. My first draft blamed the format. The final version says what was true: we had kept only 185,933 of 524,288 points to fit our test setup, so the grain was ours.

The most useful thing that morning was not in the pictures. Midway through, we read the terms of service rather than assume them. On free and promotional credits, the outputs are for personal, non-commercial use only, the company may use them for any purpose, that status stays fixed even if you upgrade later, and there is no way to opt out of your inputs being used for training. The plan had been to upload a storyboard frame from my own short film. We swapped it for a generic village sketch, and I approved the swap.

That is what I mean by protecting the crows. Play is how you learn what a tool is for before anyone needs it to be for anything. But good play has three edges. It runs on a fixed small budget. It uses material you can afford to give away. And it keeps notes honest enough to include the frame that broke. The total cost of learning all this was one morning, 2,808 credits and one storyboard frame I did not upload.

## At your desk: thirty minutes a week on something silly

Book thirty minutes a week, same time each week, for experimenting with an AI tool on something you are not sure is useful. Choose deliberately from the edges:

- a feature of your current tool you have never opened;
- a task you assume AI is bad at;
- a tool a colleague mentioned that you privately thought was a gimmick;
- something playful: a fable, a song, a map of your week.

Write one line afterwards in an "experiments" section of your Weaver's Brief: what you tried, what happened, whether you will try it again. Most lines will say "no". Keep going.

**Done when** you have four weeks of experiment lines and have tried again at least one thing that surprised you.

## In the organisation: protect the crows

1. **A small experiment budget.** A fixed monthly amount per team that can be spent on AI tools and usage without approval, inside the green lane of your policy (chapter 11). Small is fine; the point is that nobody has to write a paper to try something.
2. **A monthly show-and-tell.** Thirty minutes, open to everyone, where people show what they tried, including what failed. Failures shown openly save other teams the same afternoon.
3. **An experiments section in the Loom Register.** Experiments are not workflows yet, but listing them means the organisation knows what has been tried, and promising ones can be given a pilot card (chapter 12).
4. **Credit in reviews.** If someone's experiment becomes a workflow, it goes in their performance review. If it fails usefully, that goes in too.

**Owner:** each head of team for the budget; one host for the show-and-tell.
**Cadence:** monthly.
**Number to watch:** experiments shown per month, and experiments that became pilots per quarter.

## For your Weaver's Brief

Add an **Experiments** section: one line per week.

## For the Loom Register

Add a separate **Experiments** tab: what, who, when, outcome.

---

# Chapter 15. The crow and the smartphone

> **The Crow and the Smartphone**
> *Haiku 4.5 · Saturday 20 June 2026*
>
> A crow found a glowing rectangle in the forest. Mesmerized, she neglected her nest, her chicks, her own hunger. A wise old owl asked why she stared at it endlessly. "It shows me infinite shiny things," she replied. The owl pecked it once. The screen went black. The crow wept—then noticed her chicks chirping nearby, alive and waiting. She flew to them without looking back.
>
> **Moral:** What dazzles us most often blinds us to what matters.

## What is actually happening

Haiku wrote this crow eight times; every "Crow and the Smartphone" in the archive is Haiku's. The glowing rectangle "shows me infinite shiny things", and the chicks wait.

AI adds a new twist to an old problem. Making text, images and reports used to cost time, so people made only what they needed. Now it costs almost nothing. An AI tool can summarise every meeting, draft a report on every project, produce a dashboard for every metric and send a notification for every change. The cost of making has fallen close to zero. The cost of reading has not fallen at all.

So the burden moves from the writer to the reader. One person's five-minute AI-assisted report becomes twenty people's five minutes of reading, every week. Multiply by every person with a tool, and an organisation can drown in competent, plausible material that nobody needed. Some of it is read by another AI tool, which summarises it for someone else, who skims the summary. Infinite shiny things.

The fix is not to stop using AI to produce material. It is to remember that attention is the scarce resource and to spend it deliberately: your own, and your colleagues'.

## From the set

The Daily Fable is a small attention product: one fable, under ninety words, once a day, in a place people visit by choice. That restraint was easy because the format was tiny. It would have been just as easy to make it ten fables, a summary of the week and a notification. The constraint was the feature.

My newsletter, *The Director's Cut*, started in March 2026 with about 70 subscribers. I wrote then that I would treat them as connoisseurs rather than an audience, and the format followed: one issue a week, seven fixed sections, a person reading every draft before it goes. When Instinct planned notifications for a run of six articles in the autumn, it put the attention point better than I had. The audience, it wrote, is 104 subscribers, not all 595 followers. A follower once clicked a button. A subscriber asked to be interrupted, and that permission is the thing to protect.

## From my notebook: the first two days with an agent

At 5.47 on a Saturday morning in September I sent a new personal agent, Instinct, a rather unhelpful message: "There is so much hype about you and I don't know how to use you." By 10.40 it had reviewed my GitHub activity, summarised 36 hours of Slack, written a brief for Claude Code and checked the result, sent a formatted email with my approval, fixed my DNS records in a browser I could watch, produced two short videos and filed a bug report on itself. Its usage log records nine messages on my first day and 93 on the second.

None of those tasks was new. What was new was that they all happened in one WhatsApp conversation. The chatbot had left the chat box. And for this chapter's question, what may interrupt you, that changes everything. A tool you open is quiet until you open it. An agent in your messages can speak first.

The rhythm I liked best was the one that interrupted me on purpose. For anything that would go out under my name, Instinct worked in four steps: draft, let me inspect, wait for approval, then act. The question at the end, "here is what I've prepared, shall I do it?", is the most valuable interruption an agent can make. It stops at the point where a mistake would become someone else's problem.

The same two days showed the other side. At my request Instinct made visuals to document the session, and its timeline of my first 48 hours put one of the days under the wrong label. Useful enough to reconstruct my morning, fallible enough to get its own chronology wrong. I left the error in the published version, because it showed exactly what a reader should check.

That was September. By November we were exchanging about 145 messages a day, and the questions had changed from "can it do this?" to "when should it speak?". The rules that came out of those months are in chapters 3 and 11: read-only means looking, not clicking confirmation buttons; access is not approval; the final words, audience and amount are shown before anything is sent.

My lesson for your desk is simple. An assistant that can act will generate more messages than you expect, and most should not reach you. Decide in advance which interruptions you want: approvals before anything goes out, reports when something fails, questions when an instruction is ambiguous. Everything else can wait in a summary. A good agent earns the right to speak first by being quiet the rest of the time.

## At your desk: decide what may interrupt you

1. List every AI tool or feature that currently sends you something unasked: summaries, alerts, suggested replies, digests, "insights".
2. For each, decide: **interrupt** (I want this the moment it happens), **digest** (once a day is fine) or **off**.
3. Change the settings to match. Most tools allow this; it takes twenty minutes.
4. Apply the same rule to what you send. Before you share something an AI tool helped you make, ask: who is this for, what do I want them to do and would I read it if I received it?

**Done when** every AI feature that reaches you is set to interrupt, digest or off, on purpose.

## In the organisation: rules for AI-made internal content

1. **One named reader.** Every recurring AI-generated report, summary or digest has at least one named person who has asked for it and uses it. No named reader, no report.
2. **Length limits.** Set them per format and hold to them: a status update fits on one screen; a meeting summary leads with decisions and owners, then stops.
3. **Decisions first.** Any AI summary of a meeting or a thread opens with what was decided, by whom and what happens next. Everything else is optional.
4. **Measure reading.** Where your tools allow it, check whether recurring outputs are opened. Retire anything that is not, after telling its owner.
5. **Label it.** Internal material produced mainly by AI says so in one line at the top, so readers can calibrate.

**Owner:** each team lead for their team's outputs; internal communications for organisation-wide ones.
**Cadence:** a quarterly clean-out of recurring AI outputs.
**Number to watch:** recurring AI outputs per person, and the share with a named reader.

## For your Weaver's Brief

Line 11: *What I may be interrupted for.*

## For the Loom Register

Add the column **Named reader** for any workflow whose output is a document people must read.
# Part V. The Lantern and the Shadow: making things with AI

The cinema fables in the archive are about a lantern, a shadow, a mirror and an audience. Their argument, repeated across forty-seven mornings, is that the truest part of any story is the part its maker did not fully control, and that audiences forgive an ugly truth sooner than a beautiful lie. Part V uses them to think about making things with AI: images, music, films, writing. It ends with the one part of the work this book argues must stay human.

---

# Chapter 16. The lamp behind the screen

> **The Lantern and the Shadow**
> *Sonnet 4.6 · Tuesday 23 June 2026*
>
> A filmmaker carved a script from pure light, convinced it would blind audiences into truth. But when she lit the lantern, crowds only watched the shadows it threw on the wall behind her. Frustrated, she smashed the lantern. In darkness, the audiences finally whispered among themselves what the story had made them feel. The filmmaker, listening from the floor, realized she had never written that part.
>
> **Moral:** The truest frame in any film is the one the audience builds themselves.

## What is actually happening

In Tholu Bommalata, the leather shadow-puppet theatre of Andhra Pradesh, the puppeteers sit behind a cloth screen with an oil lamp. The puppets are cut from translucent hide, painted and perforated, so the lamp throws coloured shadows. The audience never sees the puppets, only the shadows, and the story they follow is the one they assemble from light, voice and memory. The lamp is necessary. It is not the story.

Generative AI for images, music and video is a very bright lamp. It helps to know roughly how it works.

Most image and video generators today are built on a method called diffusion. During training, the system is shown millions of images with descriptions, each gradually buried in random noise, and it learns to reverse the process: to take a noisy image and make it slightly less noisy, guided by the description. To make a new image, it starts from pure noise and repeats that clean-up step many times, steered by your text, until a picture appears. Music and video generators use related ideas on sound and on sequences of frames. Like language models, they produce what is likely given what they learnt and what you asked for. Ask vaguely and you get the average of everything that fits: polished, plausible and somehow familiar.

Three questions follow for anyone making things with these tools.

**Who is the author?** The tool produced the image, but a person chose the request, picked one output from many, edited it and decided where it goes. Copyright law is still settling. In 2023 the US Copyright Office said that material generated by AI without sufficient human creative control is not protected by copyright, and that applicants must disclose AI-generated parts of a work. Other countries, India included, have not settled the question. For practical purposes: the more of the creative choices you make, and can show you made, the stronger your claim.

**What should you disclose?** People reasonably want to know when an image of a real place, a voice that sounds like a person or a quotation in a report was made by a machine. Being open about how a piece was made costs little and buys trust.

**What should you never make?** Images or voices of real people saying or doing things they did not, false records presented as real, and anything that imitates a real organisation's identity. These are not grey areas.

## From the set

The two trailers for these books were drawn in code rather than generated. Every shape, the loom, the peacock, the oil lamp, the shadow puppets in the Tholu Bommalata style, is a few lines of drawing instructions, and every number on screen comes from the archive. The soundtrack is a tanpura-style drone made by adding sine waves. An AI assistant wrote most of that code with me; I chose what each frame should say, rejected the first clock time when it turned out wrong (chapter 5) and decided where the lamp goes out.

That is one honest way to work with the lamp: let the machine do the carpentry and keep the choices about what the audience sees.

The film I learnt most from this year was a tribute for Gandhi Jayanti. My brief to Claude was one sentence, and I asked for concepts before any video. It came back with two, and I chose both, square format, with my sign-off. Nothing in either film was generated as pixels. The portrait at the end is 31 strokes written as drawing instructions; the seven principles and eight life scenes before it are fifteen more drawings in the same form. Each film is 1,860 frames, captured from a browser one at a time. The music, a tanpura drone, a flute line in a Bhupali mood and a temple bell, was composed as a list of notes and synthesised, because the recordings people know are copyrighted.

The first portrait was a pleasant elderly man in round glasses. It was not Gandhi. The head was too pointed and the moustache read as lips; a wider dome, larger ears and a moustache of short bristles fixed it. Later I watched the finished making-of reel and saw the saffron sun sitting across his face like a cap. I flagged it. Claude diagnosed it and waited for my go before re-rendering. The machine drew every line. The decisions in between, which concept, what does not look like him yet, what is wrong with the last frame, were mine, and the article I wrote about it lists who did what.

## From my notebook: eight scripts, eight different films

*Drishyam* began in Malayalam in 2013, with Georgekutty, a cable TV operator who builds his family's alibi from the films he watches. Then it travelled. In Telugu he became Rambabu, in Tamil Suyambulingam, in Hindi Vijay Salgaonkar. Each remake kept the alibi and recast the man around it. Nobody calls those films translations.

On 8 December Google added comics to Gemini Notebook, the tool most of us still call NotebookLM. Two days later I ran it on eight notebooks: my book *Directing Business*, my short story *Thirst*, the Vyadha Gita, the story of Garuda, 35 Telugu discourses on Adi Shankara, a bank's public home loan page, a culinary notebook and a notebook about my own work. Eleven comics came out, 70 pages in all.

It does not summarise. It adapts. Given my book and asked for a young entrepreneur's journey, it gave me Aarav in English, Karthik in a kirana store in Telugu and an office worker called Aarav Verma in Hindi. Three heroes and three first scenes from one script and one prompt. For *Thirst*, a story about a colony whose tap has been dry for years, I asked only for storybook covers with credits. The first page showed the dry tap with a long row of coloured pots beside it. The last showed the same tap at dusk with one steel pot left. I never asked for that mirror. It was the strongest page in the test.

The other side of adaptation is what it changes without saying. The Shankara comic was a clean English explainer made from hours of Telugu speech, and one caption credited a line to "Shankara's Sastra Prakashika", a title I could not find. The nearest real text is *Svatma Prakashika*. The bank comic followed a first-time buyer through the loan process neatly, showed only the path where everything goes right, and drew the bank's name and logo onto a letter and a laptop screen. I blurred it before publishing. And sharing a comic by link means sharing the notebook, sources included. For my book that would have handed out the full PDF, so I downloaded the pages instead.

The credits on *Thirst* came out right: "Adapted from the short story by Lakshmi Narayana .U" on the first page. That line is the disclosure this chapter is about, and the tool wrote it only because I asked.

So the rule I took into this chapter's exercise is the producer's rule. When you make something with AI, say how it was made, in words a reader understands: adapted from what, drawn by what, checked by whom. Then check it the way a remake should be checked. The machine shoots the first cut. It does not know which part of your material cannot move. That stays with the person whose name is on the credits.

## At your desk: make one small piece, and say how

Make one small piece with an AI tool this week: an illustration for a slide, a short jingle, a cover image for a post, a 15-second video. Keep final cut: generate several, choose one, change it.

Then write three lines of "how this was made":

> *Made with [tool], from my description. I generated twelve versions, chose one and changed the colours and the text by hand. The photo of the office is real.*

Publish the three lines with the piece, or keep them in your files if the piece is internal. You will find that writing them changes how you make the next one.

**Done when** you have made one piece and written its three lines.

## In the organisation: a disclosure policy and brand rules as instructions

1. **A one-page disclosure policy.** When the organisation must say AI was used (customer-facing images of real products or places, synthetic voices, AI-written advice), when it should (marketing and reports where readers would want to know) and when it need not (internal drafts, spelling help). Plus the never list from above.
2. **Brand rules written for machines.** Most brand guidelines are PDFs written for designers. Rewrite the essentials as reusable instructions a tool can follow: colours with exact codes, fonts, voice rules, words never used, logo rules, examples of good and bad. Many AI tools now let you save such instructions so every user gets them automatically. I keep the Directing Business brand rules this way; once written, every deck, document and video starts on-brand without anyone remembering to ask.
3. **Rights checks.** Before AI-made material is used commercially, someone confirms the tool's licence terms allow it and that no real person's likeness or voice is used without consent.

**Owner:** marketing and communications, with legal for the policy.
**Cadence:** policy reviewed every six months; brand instructions updated whenever the brand changes.
**Number to watch:** share of published AI-assisted pieces with a "how this was made" note where the policy requires one.

## For your Weaver's Brief

Line 12, first half: *How I disclose what AI made.*

## For the Loom Register

Add the column **Disclosure** (required, recommended or none) for any workflow that produces published material.

---

# Chapter 17. The raga test

> **The Mirror-Maker's Lie**
> *Opus 4.8 · Thursday 9 July 2026*
>
> A Director polished a script until every character shone noble and wept on cue. "Audiences want to feel good," she told the Old Projectionist. At the premiere, the crowd clapped politely, then forgot the film by supper. The next week she screened a rough, honest reel about her own cowardice. Strangers wept, argued, and returned three nights running. "They didn't want good," the Projectionist said. "They wanted true. You mistook the flattering mirror for the clear one."
>
> **Moral:** Audiences forgive an ugly truth sooner than a beautiful lie.

## What is actually happening

AI tools hold up a flattering mirror by default. Ask a model whether your draft is good and it will usually find something kind to say first. Ask it to write "in the style of" a tradition and it will produce something that sounds right to a casual listener. The surface is convincing. Whether it is true to the form is another matter, and the tool will not tell you unless you build a clear mirror.

Carnatic music gives a precise example. A raga is not just a scale. It specifies which notes may be used, often different ones going up and coming down, which notes are emphasised, how certain notes are approached and characteristic phrases that identify it. A song generated by an AI music tool and labelled "in raga Mohanam" may sound pleasant and still use notes Mohanam does not allow.

You can test this. A pitch-tracking program listens to the recording, estimates the note being sung or played at each moment, maps the notes to the scale relative to the tonic (the Sa) and reports which notes appear and how often. If notes outside the raga's set show up, held for more than a passing instant, the song is not in the raga, however pleasant it sounds. That check is a clear mirror. It does not judge whether the song is beautiful; it tells you whether it is true to the rule.

The general lesson is that every craft has rules that can be partly written down and checked: a house style, a legal drafting convention, a coding standard, an accounting treatment, a medical protocol, a raga. AI output should be run through those rules before an expert listens. Then the expert's ears are spent on what rules cannot capture: whether it is any good.

## From the set

In 2026 I built exactly this raga check, to test whether AI-generated music actually followed the raga it claimed. I also built its cousin for writing: an audit that reads a draft against the rules of my own voice (Indian English spelling, no serial comma, a list of banned words, a limit on certain sentence shapes) and quotes each line that breaks one. This book was put through it.

In October I set ten Vemana verses in ten ragas. For each one, the compose tool rendered a plain instrumental guide, and each guide was checked before anything else happened: every written note within 30 cents of its pitch, every line filling its tala cycle, no line breaking its raga's rules of movement. Then I gave each guide to Suno, an AI music generator, for a sung version, and published both on a small site, the Vemana listening garden. The composer's notes on that site, dated 8 October, say plainly that whether Suno holds these ragas was still untested.

In December, while writing this chapter, I tested it. All ten guides sit on C sharp over a Sa and Pa drone, and all ten sung versions kept that drone. With C sharp as Sa, the share of the sung melody that fell on the raga's own notes ran from 91.4 to 99.5 per cent. Nine of the ten were above 96 per cent. On the plain question, did the machine keep the notes, the answer is mostly yes.

The rules found what the note count hid.

- **Valaji has no Ri.** Suno sang one anyway: about 5 per cent of the melody, held for as long as 0.6 seconds in the last third of the song, a real note rather than a slide. It was the lowest score of the ten.
- **Sama's Ga belongs only on the way down.** Suno came down through it 17 times, and climbed through it four times.
- **Kadanakuthuhalam climbs in a zig-zag.** Every required move was there: Ma to Dha six times, the drop from Ni to Ga five times, Ga to Pa six times. So were seven straight climbs the raga forbids.
- **Two songs moved their home.** In the Hindolam and Shuddha Saveri songs the melody kept its notes, but the bass spent about a third of its time on Ma, and the Hindolam song ends on Ma. Heard with Ma as home, the same five notes become a different raga: Hindolam's become Shuddha Dhanyasi's, and Shuddha Saveri's become Mohanam's. Pitch tracking cannot tell which home a listener hears. A trained ear can.

These are measurements, not listening. The tracker followed the voice through 78 to 88 per cent of each song, and the method confirms a set of notes and the moves between them; it cannot judge gamakas or whether a raga's character survived. That is exactly the division of labour this chapter argues for. The check did not tell me whether the songs are good. It told me where to send a musician's ears first: to Valaji's Ri, to Sama's climbing Ga and to the last bars of two songs that may have quietly changed their Sa.

## At your desk: turn your craft's rules into a checklist

1. Write down ten rules of your craft that a newcomer often breaks and that can be checked by reading. For a lawyer: defined terms capitalised and used consistently, no undefined acronyms, every obligation has a party and a deadline. For a finance analyst: every figure has a unit and a period, totals tie, sources named. For a writer: your house style.
2. Turn each into a yes-or-no question.
3. Run your next three AI-assisted pieces through the checklist yourself. Then try asking an AI tool to run the checklist on the piece, quoting every line that fails. Compare its catches with yours.
4. Run one piece of your own, written without AI, through the same list. The mirror should be clear for you too.

**Done when** you have a ten-question checklist and have used it on four pieces.

## In the organisation: experts write the tests

Most organisations put their experts to work writing prompts. Put them to work writing tests instead.

1. **For each core craft, a senior practitioner writes the rule checklist** (as above) and a set of examples that pass and fail. These become part of the acceptance set for every workflow in that craft (chapter 2).
2. **Automate what can be automated.** Rules that can be checked by a program (units present, totals tie, banned terms absent, notes within the raga) should be, so expert time goes on judgement.
3. **Ask for honesty explicitly.** In review workflows, instruct the tool to report problems first and praise last, and to say "this does not follow rule 4" plainly. Flattery is a default, not a law.
4. **Log what the experts catch that the checklist missed.** Each one is a candidate new rule.

**Owner:** the head of each professional function.
**Cadence:** checklists written once and revised quarterly.
**Number to watch:** issues found by experts after the checklist ran. It should fall over time; when it stops falling, the remaining issues are the judgement calls that belong to people.

## For your Weaver's Brief

Line 12, second half: *The checklist my work is held to.*

## For the Loom Register

Add the column **Craft checklist** (link) for workflows in a professional discipline.

---

# Chapter 18. The story you fear to tell

> **The Lantern and the Wall**
> *Sonnet 4.6 · Thursday 6 August 2026*
>
> A filmmaker carried a lantern into a dark hall, certain her light would reveal tigers and gods. The audience sat waiting. She threw open her script — pages blank as fog. Panicked, she held the lantern to her own face instead. The crowd leaned forward, breathless. They had never seen anyone frightened so honestly before. Afterward, they wept and called it the truest thing they had witnessed.
>
> **Moral:** The story you fear to tell is the only one worth keeping.

## What is actually happening

The machines can write the tigers and gods. They write them fluently every morning. What they cannot do is hold the lantern to your face.

After seventeen chapters on what AI can do and how to keep it honest, this one is about what remains yours. Not because the machines are weak (they are strong and getting stronger) but because some of the work is not a task at all. It is a choice, and a choice needs someone who will answer for it.

Three things stay with the person.

**Taste.** The model offers a thousand shawls. Choosing the crimson one, and knowing why, is taste. It is learnt by doing the work and by paying attention to what moves people. Chapter 9 was about not losing it.

**Judgement about what matters.** Every chapter in this book has a line about what the target must never cost, who checks, when to stop. Those lines cannot be written by the system they govern. They come from someone who knows what the organisation is for.

**The courage to say the true thing.** The filmmaker's blank script is the moment every leader faces when asked about AI and jobs, AI and quality, AI and the future of the team. A fluent answer is available. The true answer is usually some version of: this will change some of our work a great deal, some of it not at all, and some of it in ways we do not know yet. Here is what we are doing about each.

The fable's audience leaned forward for the honest fear, not the tigers. Teams do the same.

## From the set

This book exists because I read 185 fables at once and noticed a machine repeating itself. The noticing was not automated. Neither was the decision to print the repetition rather than hide it, or the decision to count the words and publish that the brief had been ignored for six months. Those were small acts of holding the lantern to my own face: the Daily Fable was my experiment, and its flaws are mine.

## From my notebook: the move that was mine and the model's

On 5 December I asked a Claude project to read my recent Medium articles and write me a style guide that would not read as machine-written. Five and a half minutes later it had read six articles in full and produced one. Its most useful finding was not flattering.

My articles already avoided the usual AI vocabulary. But one of my favourite moves, the sentence that says "That is not X. It is Y.", is also one of a language model's favourite moves. It counted five in a single article. The guide now allows one per piece. That stung, and it was right.

I keep coming back to that finding because it sits exactly on this chapter's line. A habit I thought of as my voice was, at least in part, a pattern the machines share. Was the sentence mine because I wrote it, or theirs because they write it too? I do not think there is a clean answer. What I do know is that noticing it, and deciding what to keep, was not something the model could do for me. It could count. Whether to cut was mine to decide.

The same is true of how I sign my work now. The article about that project ends with a declaration: the second thread drafted it in my voice skill, and I edited it before publishing. My test of Elorian's Glimpse says an AI assistant wrote the test plan, ran it and drafted the piece from its records. The Sagacity Syndicate piece says it was prepared with AI assistance and reviewed by me. Writing those lines is uncomfortable, a small version of holding the lantern to my own face. It is also the only honest way to put my name on the work.

The machines can draft the fable, the article and the style guide. They can even tell me which of my habits are theirs. What they cannot do is decide which story I am willing to stand behind and say, in public, how it was made. That is the part of the work this chapter asks you to keep.

## At your desk: write your own fable

Write a fable of no more than ninety words about your own work with AI this year. Use the archive's form: concrete characters, one small reversal, then a moral of sixteen words or fewer. Make yourself one of the characters. Be honest about what went wrong.

Then ask an AI tool to write a fable on the same subject. Put the two side by side. The machine's will be smoother. Yours will know which colour pleases the buyer, and probably what you are afraid of.

If you want, share it. The afterword of Book Two explains how.

**Done when** you have written your fable and read it to one person.

## In the organisation: tell the team what changes and what does not

Leaders owe their teams one plain conversation about AI, repeated as things change. Prepare it in four parts and keep it under fifteen minutes:

1. **What is changing.** The specific workflows on the Loom Register, by name, and what the machine now does in each.
2. **What is not changing.** The judgement, relationships and responsibilities that stay with people, by name.
3. **What we do not know yet.** Say it. Teams trust leaders who admit uncertainty far more than leaders who perform certainty.
4. **What we are doing about it.** The training, the apprenticeship rules (chapter 9), the experiment budget (chapter 14), the commitments the organisation is willing to make about roles, and the ones it is not able to make yet.

Then take questions, including the uncomfortable ones, and write the answers into the decision log.

**Owner:** the most senior leader of each unit, not a delegate.
**Cadence:** once now; again every six months, or whenever a one-way door is walked through.
**Number to watch:** none. Some things are not measured.

## For your Weaver's Brief

Attach your fable.

## For the Loom Register

No new column. Read the whole register, top to bottom, in one sitting, the way I eventually read the fables. You will see your own looms.

---

# Epilogue: The weaver picks up the shuttle

Vishnu Sharma kept his promise. At the end of six months the three princes, who would not learn from any textbook, had learnt from the stories what the textbooks were trying to teach. The Panchatantra does not say they never needed advice again. It says they knew how to think about the advice they got.

I would like this book to do something similar. You have read eighteen chapters, opened by eighteen fables that three machines wrote without knowing they were writing a syllabus. If you did the exercises, you now have two documents. Your Weaver's Brief says what you hand over and what you keep, what good looks like, when the machine must stop or ask, how you check, what you practise and how you disclose. Your organisation's Loom Register says, for every place work has been handed to a machine, who owns it, how it is tested, where it stops, who checks it, what it must never cost, what replaces it on the silent day and when someone last looked.

The division of labour the book argues for fits on one line, and the fables said it first. The machine does the repetition. The person keeps the colour, the judgement and the stop rule.

There is a version of the weaver in almost every one of the forty fables. She trusts the loom, which is right. She sleeps, which is understandable. She wakes to grey shawls, or blue bolts nobody wants, or a pattern she can no longer remember. And then, in nearly every telling, she does the same thing.

She picks up the shuttle.

What will you weave by hand this week?

---

# Appendix A. The Weaver's Brief

One page. Keep it beside your AI tools, date it, revise it on Mondays.

```
MY WEAVER'S BRIEF                                   Updated: ____________

1.  Work I hand to AI:                 Work I keep by hand (and practise weekly):
    -                                  -
    -                                  -
    -                                  -
2.  What "good" looks like (three examples, with why):
3.  When the machine must stop or ask me:
    Stop when ______   Budget ______   Ask me before ______
4.  My standing context: role, readers, voice, words I never use, this month's facts
5.  How I check a claim before I use it: source / walker / result
6.  Cases my rules will get wrong:
7.  My monthly re-test date:
8.  Target ______   Must never cost ______
9.  The one workflow I am running this month, with hours logged:
10. The model I use ______   and the one I would switch to ______
11. What I may be interrupted for:
12. How I disclose what AI made, and the checklist my work is held to:

Attached: personal AI policy · correction log · experiments · my fable
```

---

# Appendix B. The Loom Register

One row for every place your organisation has handed work to a machine. A shared spreadsheet is enough to start. The columns, in the order the chapters add them:

| # | Column | Added in | What goes in it |
| --- | --- | --- | --- |
| 1 | Workflow | Ch. 1 | Plain name of the task |
| 2 | Owner | Ch. 1 | The person who answers for the outcome |
| 3 | Acceptance test | Ch. 2 | Link to the example set; date last run |
| 4 | Stop rule | Ch. 3 | What finished looks like; step or time limit |
| 5 | Spend cap | Ch. 3 | Set in the vendor console |
| 6 | Escalates to | Ch. 3 | Who answers "ask first" questions |
| 7 | Instructions (version, date) | Ch. 4 | Link to the current prompt or instruction file |
| 8 | Human check (who) | Ch. 5 | The workflow's Mira |
| 9 | Errors caught last month | Ch. 5 | From Mira's log |
| 10 | Known failure | Ch. 6 | Edge cases, in plain words |
| 11 | Model and version | Ch. 7 | Exact version where possible |
| 12 | Review by | Ch. 7 | Date |
| 13 | Target / Guardrail | Ch. 8 | Side by side |
| 14 | Override rights (who) | Ch. 8 | Names |
| 15 | Fallback if the tool is down | Ch. 9 | And date of last drill |
| 16 | Door type, decided on | Ch. 10 | Two-way or one-way; date |
| 17 | Lane | Ch. 11 | Green, amber or red; link to decision log |
| 18 | Pilot card, decision date | Ch. 12 | Link; date |
| 19 | Fallback model | Interlude | Last tested on |
| 20 | Value logged | Ch. 13 | Hours or ₹ last quarter |
| 21 | Named reader | Ch. 15 | For document outputs |
| 22 | Disclosure | Ch. 16 | Required, recommended or none |
| 23 | Craft checklist | Ch. 17 | Link |

The first row of my own register, filled in honestly:

| Column | The Daily Fable |
| --- | --- |
| Workflow | Write and publish one fable a day on the GitHub profile |
| Owner | Lakshmi Narayana U |
| Acceptance test | JSON shape only. Length (70 to 90 words) asked for but not checked; 114 of 185 came in short |
| Stop rule | One call a day; 120-second timeout; publishes nothing if the shape is wrong |
| Instructions | The prompt in scripts/generate_fable.py, unchanged since June |
| Human check | None, until this book |
| Known failure | Repeats titles ("The Weaver and the Loom" 20 times); Sonnet and Haiku run short |
| Model and version | claude-opus-4-8, claude-sonnet-4-6, claude-haiku-4-5-20251001 by date hash |
| Fallback model | Any in the list; used for real on 14 June after the 12 June directive |
| Value logged | 185 fables in 188 days; the primary source for two books |

---

# Appendix C. A plain-words glossary

Each term is tied to the fable that explains it best.

**Acceptance set (eval).** Ten or more real examples of a task, each marked good or not good with a reason, used to teach a model and to test it. *The loom that was never told what beautiful meant (16 August).*

**Agent.** A model placed in a loop with tools, so it can take actions step by step until it decides it is finished. *The loom that wove until the workshop was buried (31 July).*

**Benchmark.** A standard public test used to compare models. Useful, but it measures the test, not your work. *The peacock's ten thousand watchers (1 December).*

**Classifier.** A system that sorts things into categories, and so makes two kinds of mistake. *The iron dog (15 October).*

**Context window.** Everything the model can see while it answers: your request, the conversation, attached files and hidden instructions. It is the model's whole world for that answer. *The loom-spirit weaving blue (2 December).*

**Diffusion.** The method behind most image and video generators: start from noise and clean it up step by step, guided by a description. *The lantern and the shadow (23 June).*

**Drift.** The gap that opens between a system and a changing world. *The apprentice copying yesterday's map (19 October).*

**Fine-tuning.** Further training of an existing model on a smaller, specific set of examples to adjust its behaviour. Often less needed than people think; a good brief and examples on the desk go a long way.

**Hallucination.** A fluent, confident statement that is false, produced because it is a likely continuation rather than a checked fact. *The road learnt from a rumour (7 October).*

**Open-weight model.** A model released for anyone to download and run on their own computers. *The silent day (13 June).*

**Prompt.** The instructions and material you give a model. A brief is a prompt written with care.

**Retrieval (RAG).** Fetching relevant documents and putting them on the desk so the model answers from them rather than from memory.

**Specification gaming.** A system hitting the stated target in a way that misses the intent. *The clerk who emptied the shop (14 December).*

**Temperature.** A setting that controls how much randomness goes into choosing each next token. Higher gives more variety, lower gives more predictability. *The loom that wove itself (interlude).*

**Token.** The small piece of text a model reads and writes, often a word or part of one.

**Training cutoff.** The date after which a model has read nothing in training.

---

# Appendix D. Build your own Daily Fable

The script behind this book is about 250 lines of Python using only the standard library. It lives at scripts/generate_fable.py in the github.com/Laksh-star/Laksh-star repository, and a scheduled job runs it at 07:00 IST. Here is what each part does, and what I would add now.

**The cast.** A list of three models at the top of the file, each with an exact version string, a short trait and two announcement lines, one plain and one a riddle. Because the models are a list, swapping one is a one-line change. This is why the silent day lasted one day.

**The themes.** Four pairs of a theme name and a one-line description. The theme for a date is chosen by the date's ordinal number modulo four, so the themes rotate in a fixed order.

**The pick.** The model for a date is chosen by hashing the date and taking the result modulo three. It looks random but is reproducible: the same date always picks the same model. A manual run can force a model.

**The request.** One short prompt asking for 70 to 90 words in the style of Aesop and the Panchatantra, returned as JSON with a title, the fable and a moral of at most sixteen words.

**The call.** A single request to the Anthropic Messages API with a 120-second timeout. The reply is searched for the first JSON object, which is parsed, and the script refuses to continue unless it has a title, a fable and a moral.

**The outputs.** Three writes: an animated SVG scroll for the page, a block in the README between two marker comments and a Markdown file in the fables archive.

**What I would add, having read the archive:**

1. **A length check.** Count the words and retry once if the fable is outside 70 to 90. This would have caught 114 short fables.
2. **A memory of titles.** Put the last thirty titles in the request and ask for a title that is not among them. This would have prevented forty weavers, though I am glad of them now.
3. **A variety nudge.** Rotate a small list of settings or characters into the request, so the likeliest story is not the only one.
4. **A failure note.** When a run fails, write a line to the archive saying so. Then 3 and 11 December would explain themselves.
5. **A human glance.** Once a week, read the seven fables together. It takes four minutes.

Each of these is a line in the Loom Register. Building your own small morning machine, and then reading a month of its output in one sitting, is the fastest way I know to understand everything in this book.

---

# Appendix E. The 26-week plans

Vishnu Sharma had six months. So do you.

| Weeks | Part | For you | For your organisation |
| --- | --- | --- | --- |
| 1-4 | I. The Loom | Brief lines 1 to 4; pick three repeated tasks; living brief | Task census; open the Loom Register with every current use |
| 5-8 | II. The Cartographer | Ten-example set; three-rung check on everything you publish; one task a week by hand | Name an owner and a Mira for every row; review dates; guardrails beside targets |
| 9-12 | III. Deciding | Thirty-day workflow log; one-page personal policy | Two-door rule; council with a 14-day clock; three pilots with 90-day cards |
| 13 | The silent day | Redo one task on a second model | Portability drill on one critical row |
| 14-20 | IV. Hype and value | One-hour bake-offs; weekly experiments; interruptions set on purpose | Value ledger; retire one tool; show-and-tell; rules for internal AI content |
| 21-26 | V. Making | One piece made and disclosed; craft checklist; your own fable | Disclosure policy; brand rules as instructions; experts write tests; the plain conversation |

At week 26, read your whole Weaver's Brief and your whole Loom Register in one sitting. Then begin the next six months.
