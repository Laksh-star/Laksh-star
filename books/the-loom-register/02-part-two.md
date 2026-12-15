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
