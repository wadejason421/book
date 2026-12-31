Before the advice, two things about where it comes from, because they change how much weight you should give it.

My method here comes from **one book** — a single Chinese-language book on running a one-person business with AI — and I am working from a chapter-by-chapter summary of it, not the full text, with pages missing in every chapter. It contains exactly one externally verifiable case; the rest are the author's own projects or worked examples. So treat what follows as a checklist that is internally coherent, not as evidence that any of it works. I will label every item below as **from the book** or **mine**, and give you the tally at the end.

And the honest answer to the question you actually asked: **the book has nothing on how to get users to engage.** No community mechanics, no incentives, no onboarding, no contribution loops, no growth tactics — it does not even cover which channel to post in. That is a hole in my source, not a boundary I am drawing, and I am not going to paper over it with something adjacent. What I do have is a set of tests for the question sitting underneath yours, plus four concrete things I would do, which are my own invention and marked as such.

## 1. Your numbers are not evidence yet

Everything I could say in the shape of "2,200 people saw it and didn't act, therefore ___" rests on one premise: that those people can actually reach, open and use the thing you are measuring. You have 2,200 people who reached a **signup**. You do not yet have a number saying they reached the **contribute** path.

"I made it easy for people to share their resources" is your assessment of your own product, not a measurement. I am not saying it is wrong. I am saying it is the input to every conclusion below, and right now it is unverified.

The other half of the same problem: before "nobody contributes" can tell you anything about people, you have to have actually asked. If you have never sent an individual, direct request for one link to a named user, then what you have measured is your ask, not their willingness. A submit button is not an ask.

So nothing below should be read as "the market has answered." It hasn't been asked yet.

## 2. The test the book does have

The book's one real instrument is a definition swap (`pain-cost-test`): a pain is not a need, a pain is **the cost someone pays if nobody solves it**. Three questions — if this goes unsolved, does someone (a) lose money, (b) get blamed, complained about, or carry risk, (c) lie awake, panic, lose their temper? If all three can only be answered with "kind of" or "in principle, yes", it is not a pain; it is an idea that language made look solid. The cost then has to land in one of five buckets: money, time, risk, emotion, identity. And the book names four phrases that specifically do **not** count as a cost, because they create no pressure to act: more efficient, better experience, smoother, cheaper.

Now point that at the behaviour you want, which is not "use the site" — it is "a user contributes a link."

If no user ever contributes a link, who pays what? Not the user: they already have their link, in their bookmarks, where it works fine. Nothing gets worse for them. For most link directories the honest answer is that the cost of not contributing is zero, and a zero-cost behaviour cannot be engineered into existence with better UX or a nicer prompt. Your sentence "I'm sure every user has at least a link to contribute" is almost certainly true — and it is also beside the point, because having a link and bearing a cost for withholding it are different things.

**One discount you need to know about.** This test carries its own exclusion: problems whose cost is long-term, diffuse and impossible to pin on a particular person at a particular moment. It names education explicitly as one of those, and says the test will systematically misjudge them as imaginary. You are in education. So when the learner-side version of this test comes back "no real cost," discount it — that may be the instrument misfiring rather than your idea failing. I do not think the exclusion covers the contributor-side version of the test, which is the one I ran above, but that distinction is **mine**, not the book's.

To get from a vague cost to a usable one, the book's drill (`pain-3rounds`) is a single sentence you write before talking to anyone: *"I only care about one thing: what does ⟨one specific group⟩ bear at ⟨one specific moment⟩?"* If the sentence still fits two different groups, it isn't cut finely enough. Its binary is useful and blunt: is what you offer a **decoration** (fixes a theoretical inconvenience, nobody takes a risk over it) or a **painkiller** (people are already coping some worse way, and will change behaviour for it)? Caveat the card states itself: if you have not actually met the group you cut out, the cut is your imagination, and AI will happily write it up beautifully. This drill cannot replace talking to real people.

## 3. What the book says to do about a cold response

This is the part that points straight at your instinct. The rule (`prototype-standard`) is explicit: when the response is cold, **do not fix the UI and do not add features — stop and fix the problem definition.** The reasoning is that at this stage the market only answers three questions — do I need this, do I get it, do I want to try it — and it never answers "is the sharing flow good enough." Reading its silence as a UX problem is answering a question it was not asked. "How do I get users to engage more?" is aimed at that presentation layer. The book's rule is to aim upstream instead.

Its pass line, if you want one: show it to 10 potential users (not friends, not colleagues, not peers in your field) and count how many, **with no explanation from you**, can say within 30 seconds what this does for them. Eight of ten passes. The moment you start explaining, that data point is void. Three caveats you should have: the 20%/30-second/8-of-10 numbers are the author's own thresholds and the book never says where they came from; the book gives conflicting sample sizes elsewhere (go talk to 3 people today, 5 non-friends, 10 for a prototype, 50 before a direction is validated) and never reconciles them, which is why I keep that card flagged as unresolved (`discovery-threshold`) — if you cannot find 10, start with 3, they are not measuring the same thing; and understanding is not wanting, so passing this tells you nothing about whether anyone needs it.

When you do get replies, sort them by behaviour only (`feedback-filter`). Encouragement language — "sounds great", "nice idea", "I'll try it when it's ready", "I know someone who'd need this" — is deleted, not counted as weak positive. Usage language counts: "when can I use it", "I'd use it for X", "does it connect to my Y". And three things are explicitly barred from the input: how hard you worked, how clever the idea is, and how big the market might be. I would put "2,200 signups" in that barred third category rather than in the evidence pile — it is the number that makes this feel like a traction problem instead of a definition problem. I could not actually run this sorter for you, because you quoted no responses at all; the card also says that with only a handful of replies its verdict is meaningless.

I am deliberately **not** running the stop-or-continue card (`stop-signals`) on you. Its own boundary says its signals assume you have already talked to real users, and you have not told me you have. Killing a thing on numbers whose premise isn't established is the single worst mistake available here.

And when you do read the silence, the framing the book gives (`harbor-check`) is: no response does not mean "I failed", it means "I have ruled out one wrong direction" — and the reflex it bans is the one people skip anyway, which is asking why.

## 4. What I would actually do this week

1. **(mine)** Pull three numbers that already exist in your back end: of the 2,200, how many ever returned a second time; how many ever opened a single resource; how many ever started the submit flow and abandoned it. That last one settles the "it's already easy" question in an afternoon, for free, without asking anyone.
2. **(mine)** Email 10 signed-up users individually and ask what they did the **last time** they needed a learning resource. Not "why don't you contribute" — that only buys you politeness. You want their actual current workaround.
3. **(mine)** Ask 20 users by name, directly, for one specific link each. Until that has happened, you do not have a participation result, you have an un-run experiment.
4. **(mine)** Treat consuming and contributing as two different jobs and verify the consuming side first. A directory can be valuable with zero contributors and worthless with a thousand; you currently do not know which side is broken.
5. **(ours, a patch — the book gives the question but not the method)** Before the next ask, write three sentences of the form "if they say no, what I want to know is ___", each one answerable by something they say. If you can't write three, the next ask is a gamble rather than a test.
6. **(book — `pain-cost-test`)** Run the three-question cost test on the contribute behaviour, and force the answer into money/time/risk/emotion/identity. If it won't go in, stop designing engagement.
7. **(book — `pain-3rounds`)** Write the one-group-one-moment sentence, then go check it against a real person.
8. **(book — `prototype-standard`)** Run the 8-of-10-in-30-seconds comprehension test with 10 non-friends.
9. **(book — `harbor-check`)** Make sure there is somewhere to reply, and state plainly what this is, what it costs, and how to start.
10. **(book — `prototype-standard`)** Do not touch the UI or add features in response to these numbers.

**The tally, since you have a right to it.** Ten items: **five are from the book, four are mine, one is a patch** we added to make a card runnable. Within the five from the book, one is a prohibition, two are diagnostics, and two are things you can actually go do. And none of those five answers the question you asked — the four that aim at your question are the ones I made up. That is the real state of my source on this topic, and you should weight my four accordingly: if you follow them and it goes wrong, that is on me, not on anything I can cite.

If one thing survives this reply, make it item 1. You are asking a strategy question while sitting on three unread numbers that would tell you whether this is a motivation problem or a plumbing problem, and those are opposite prescriptions.
