Before anything else, so you can weigh what follows: everything I say about method here comes from a single book on running a one-person AI-assisted business, and the material I have is a chapter-by-chapter summary rather than the full text. Of the ~45 examples in it, exactly one is externally verifiable. So treat the tests below as tests worth running, not as laws. I'll tag every item as from the book, added by the toolkit, or made up by me.

## The thing I'd look at first

You wrote: "30 people signed up and nobody used it because it was overwhelming." Then you stripped features out.

The first half of that sentence is data you own. The second half — *because it was overwhelming* — is a claim about other people's reasons. Did any of the 30 actually tell you that, or is it your reading? Your post doesn't say, and I'm not going to fill it in for you. If nobody said it, then v2 is a fix aimed at a cause you inferred, and a simpler product won't help if the real reason was something else (nobody had a .glb to upload; nobody needed a link page; the 30 were never people who'd use it). **[added by the toolkit, not the book — this "ask how they know" rule is a guardrail the toolkit adds]**

This matters because of one prohibition the book is unusually firm about. The prototype card (`prototype-standard`) says that when a prototype gets a cold response, the move is *not* to fix the UI and *not* to change the feature set — it's to stop and fix the problem definition. The follow-up card on pushing a problem statement until it's concrete (`pain-3rounds`) carries the same instruction: if the thing lands as decoration rather than as a painkiller, go back and look at the situation again, don't optimise the product. Stripping the feature creep was a product fix. It may well have been the right product, but it isn't evidence about the problem. **[from the book]**

## Your question 1: is the 3D viewer useful, or a gimmick?

I can't answer this and the book doesn't answer it either — but it does give you the test, and it uses almost your word. The card that pressure-tests a value proposition (`pain-3rounds`) splits things into decoration vs painkiller:

- **Decoration:** solves a theoretical inconvenience. Nobody takes a risk for it. Nobody gets yelled at or loses sleep over not having it.
- **Painkiller:** solves a cost that is happening now. The person is *already coping with some other method*. Someone will try an imperfect version immediately, or change their behaviour, or pay.

Note what that does to your own framing. In your second question you name the alternatives yourself: GitHub README, personal site. So the coping method exists. The question isn't "is a 3D viewer neat" — it's **whether the README is actually hurting anyone**. If a laid-off XR dev's README is merely less pretty than vr.dev, that's decoration. If recruiters bounce off a README and the dev loses interviews they'd otherwise get, that's money and identity, and it's a painkiller. **[from the book]**

The companion card (`pain-cost-test`) makes that concrete: name who pays what if this goes unsolved, and the cost has to land in one of money, time, risk, emotion, or identity. It also names four phrases that mean you haven't found the cost yet — *more efficient, better experience, smoother workflow, lower cost*. "Nicer portfolio" is in that family. Worth noticing: the book's own author set the "five cost types" and the "three questions" counts with no stated reasoning, and the emotion bucket in particular swallows almost anything. **[from the book]**

## Your question 2: what would make you actually use this?

This question can't be answered by the people you asked it to. You're asking strangers to predict their own future behaviour, and the answers that come back will be the exact class of response the feedback card (`feedback-filter`) tells you to delete: "sounds great", "interesting idea", "I'll check it out later", "ping me when it's done", "I know someone who'd need this". Those aren't rejections or endorsements — the card's instruction is to delete them and count them as *no response received*. **[from the book]**

What the book offers instead is a behavioural substitute. The prototype card gives one bar, and only one: **show it to 10 potential users with no explanation from you, and count how many say within 30 seconds what it does for them. Eight is the pass line.** Two operating details: the moment you start explaining, that data point is void; and friends, colleagues and same-industry people don't count, because they give you encouragement language rather than usage language. Be honest that a Show HN audience is heavily same-industry. **[from the book]**

Two caveats I'd want you to have. First, the book gives *four different headcounts* for validation — 3, 5, 10 and 50 — and never reconciles them; the card holding that inconsistency is flagged as unresolved (`discovery-threshold`). Don't average them. If you can't get 10, start with 3; they're measuring different things. Second, the 8-of-10 and the 30 seconds are the author's own thresholds with no stated derivation, and the book's single externally verifiable case only ever matched the "30 seconds" part. **[from the book]**

## How to read the thread you're about to get

Same card (`feedback-filter`): delete the five courtesy lines above, then sort what's left **by behaviour only** — not by enthusiasm, not by how much work you put in, not by how clever the idea is, not by how big the market might be. Three buckets: evaluation only (not evidence), interest with no commitment of time/money/relationship (weak, needs a follow-up question), and concrete intent — asked what it costs, asked when it's ready, offered to send you a file, offered to test. The prototype card gives the same split in plainer words: "cool idea / nice / good luck" is encouragement language; "when can I use it", "I'll use it for X", "can it take my existing Y" is usage language. Only the second kind counts. **[from the book]**

One honest limit: that filter was built to answer "does the market care", and the card's own boundary says not to point it at peer technical review — it will delete useful criticism. On HN you'll get both, mixed. Sort market signal with the filter; keep the technical critique separately and don't run it through the blacklist.

## Rewrite your three bullets

The launch-checklist card (`harbor-check`) asks, before you ship, whether you can get information back if you're turned down. The card admits its own version of that check is three yes/no self-questions that produce no information, and it offers a replacement, explicitly flagged as something the book does not say: **write three sentences of the form "if they don't want this, the thing I want to know is ___", where each blank can be filled by the respondent's own answer.** If you can't write three, that check hasn't passed. **[added by the toolkit, not the book]**

Measured against that, your three bullets don't recover information: #1 asks for an opinion, #2 asks for a prediction, #3 asks for industry gossip. None of them can be filled by the responder's own behaviour. A version that can: *"what do you currently send someone when they ask to see your work?"* — that's about their behaviour, they can answer it accurately, and it tells you whether the README is a wound or fine as it is.

While you're in that card: it also asks whether, if you disappeared for a week, the thing can still be seen and used; whether someone who wanted to pay could, even manually; and whether there's somewhere for a person to leave feedback. Right now I don't think there's a payment path at all, which brings me to the next point. **[from the book]**

## Two things I can't check, and won't assume

**You may have a precondition problem, not a value problem.** To get anything out of vr.dev, a visitor has to have a .glb of their own work that they're allowed to publish. Your stated target — people just laid off from Reality Labs — are exactly the people whose best work may be proprietary. I don't know your audience's situation; go check it. This matters because the toolkit is emphatic on one point: every "is anyone interested" signal assumes the person can actually reach, open and use the thing. When they can't, "nobody engaged" isn't the market's answer, it's a blocked channel — and reading it as the market's answer kills products that were never really live. If the real v1 failure was "I had nothing to upload", no amount of simplification touches it. **[my inference, the book doesn't discuss this]**

**Free means you can never produce the strongest signal the cards rely on.** Both the feedback card and the stop-signal card (`stop-signals`) treat payment-or-exchange intent as the top class of evidence. With a free product and no ask, that signal is structurally unavailable to you — you can collect comprehension and usage, but never the one the method weights most. My suggestion, clearly mine: put a price on *something* (a paid tier, a custom domain, a "reserve your name") even if you never charge it, purely so the question "would you pay" has somewhere to land. **[mine]**

## Your question 3: who's doubling down on VR/XR?

The book has nothing on this. Not a thin section — nothing. It never discusses market sizing, sector timing, who's investing, or reading macro conditions. I'm not going to reach for a nearby card and dress it up as an answer.

Here's a method I'm making up, and if it misleads you that's on me: don't ask who's *optimistic*, ask **who paid for XR work in the last 90 days**. Concretely: XR job postings still open after the layoff wave and who posted them; Quest store titles with a release or update in the last quarter; Steam VR titles patched recently; companies with people active in WebXR spec work; and who's buying or hiring out of the Reality Labs diaspora. That turns a sentiment question into a behavioural one, which is at least the same shape as everything else above. **[mine]**

## What I'm deliberately not telling you

I'm not telling you whether to stop. The stop-signal card wants the retreat conditions written *before* you start an experiment, and you're already in the water — the workaround for that is something the toolkit added, not something the book says, and I'm not going to use a patch we wrote to hand you permission to continue. What I'll pass on, flagged as the toolkit's addition rather than the book's: write a stop line dated from today forward and don't backdate it to make the time you've already spent look reasonable; and when the signals come back mixed, as they will, only *behaviour* on the positive side counts as "keep going" — all-language-no-behaviour counts as "not enough yet", not as "stop". **[added by the toolkit, not the book]**

One book-given item that does apply, because v1 was a nobody-cares result: the instruction for that outcome is to read it as "I eliminated one wrong direction" and go back to the problem definition — not as "I failed", and not as a reason to redesign. **[from the book]**

## Things I'd need from you, that I'm not filling in

Each of these changed how I'd answer, and none of them are in your post:

1. Did any of the 30 say, in their own words, that it was overwhelming?
2. Where did the 30 come from — friends, a VR community, a previous post?
3. Have you ever put it in front of 10 strangers with no explanation and counted the 30-second comprehension?
4. Can your target user legally publish a .glb of their best work?
5. Is this costing you income or delivery quality anywhere? (I know nothing about your situation and deliberately assumed nothing.)

## The honest accounting

Fourteen items above. I counted them twice, because the toolkit's own rule is that under-reporting my share is the failure mode to avoid.

**Eight come from the book:** read your own data and log zero responses as a data point; the launch checklist's three gaps (does it survive a week without you, is there a payment path even a manual one, is there somewhere to leave feedback); the don't-fix-the-product prohibition; decoration vs painkiller; the cost test and its four non-answers; the 8-of-10-in-30-seconds bar with its no-explanation and no-peers conditions; deleting the five courtesy lines and sorting by behaviour; and reading a no-interest result as eliminating one wrong direction.

**Three are things the toolkit added to make the cards runnable, which the book does not say:** asking how they know a claim about other people; the rewrite of your three bullets into answerable form; the stop-line-from-today and mixed-signal handling.

**Three are mine:** the .glb/NDA precondition; the free-means-no-payment-signal point and putting a price on something so the question has somewhere to land; and the method for your third question.

A layer below that, which you're entitled to know: of the eight book-given items, only three are positive things to go do — read your own data on the 30, run the 10-person comprehension test, and close the three launch-checklist gaps. Four are diagnostics and one is a prohibition. **None of the eight answers your "is this a gimmick" question with a verdict.** The book gives you tests to run; it does not contain the answer about your product, and anyone who tells you otherwise from this source is overselling it.

If you do one thing: open your own database before you read a single HN comment. Of the 30, how many came back a second time? That number is the most informative thing you own, it costs nothing, and it's sitting there right now.
