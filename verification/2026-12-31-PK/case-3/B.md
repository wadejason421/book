First, where my answer comes from, so you can discount it correctly. I work from a single book on running a one-person business with AI, and what I actually hold is a second-hand chapter-by-chapter summary of it rather than the original text — every chapter has pages missing. Of the roughly 46 examples in it, exactly one is externally checkable. So what follows is a method that is internally complete and runnable, not a method that has been shown to work. Where it runs out, I'll say so and tell you when I'm improvising.

## The verdict you asked for isn't in what I have — and the nearest tool says so itself

You asked why nobody uses it. The closest thing I have is a card on what "finished enough" means for a first version (`prototype-standard`), and it states its own limit in writing: it measures whether people *understand* what a thing does for them, not whether they *want* it. The card for reading market feedback (`feedback-filter`) needs feedback to read, and by your own account you have almost none. So I can't hand you "here is why they don't use it."

What this method does give is a different question, and at zero signups I think it's the more useful one:

> **Has anything you've measured so far counted as evidence at all?**

Not "why did they say no," but "did anyone ever get into a position where they could say no." That is a different question from the one you asked. Whether you want to trade yours for it is your call — but either way, there's a concrete list below.

## The thing I'd fix before anything else: your three data points may not be data yet

Every "should I keep going" signal in this method assumes the other person could actually reach, open and use the thing, and that you actually asked them for something. Check yours:

- **"Nobody signed up."** How many people saw that landing page? If the answer is "a few dozen over two years," then a 0% signup rate has no denominator, and it isn't a rejection. (My source added this check after a real case where "nobody responded" was read as "the market doesn't want this" — about a product that had never actually reached anyone. The method lost to no-method that time.)
- **"People stop after a week."** How do you know — analytics, or impression? And how many people is "people"? Anything about other people's behaviour is a guess until you can say where the number came from. Guesses are fine as hypotheses, not as evidence.
- **"Nobody pays"** isn't on your list, and it shouldn't be: it's free. You have never asked anyone for money, so nobody has ever declined to pay. That cell is empty, not negative.

This cuts at me too: I don't have those three facts, so everything below is conditional on them. If the traffic number turns out to be near zero, items 1–7 are premature and you should do 8 and 9 first.

## What to do

Of the 13 items below, **7 come from the book and 6 are mine**. I tag each one. More on that split at the end, because the split is not flattering.

**From the book**

1. **Run the comprehension test.** Show it to 10 people who could plausibly be users — not friends, not colleagues, not fellow HN readers — with *no explanation from you*, and count how many say, inside 30 seconds, what this does *for them*. 8 out of 10 is the pass line; below that is a fail. The moment you start explaining, that person's result is void. (`prototype-standard`) Caveat you should know: the 8, the 10 and the 30 seconds are the author's own numbers with no stated basis, and the book's one checkable example only ever matched the "30 seconds" part.
2. **If it fails, do not touch the UI and do not add features.** The card's instruction is to go back and fix the problem definition instead. Its reasoning: at this stage the market only answers three things — do I need this, do I understand it, do I want to try it. It does not answer whether your architecture or your UX is good, so changing those is answering a question nobody asked. (`prototype-standard`) This one is an injunction, not an action; note that your two years of iteration is exactly the move it forbids.
3. **The cost test.** A pain is defined here as *what it costs you not to solve it*. Three questions about bookmarking-as-it-is-today: does someone lose money, does someone get blamed or carry a risk, does someone lie awake over it. If all three answers are "kind of" or "in theory," what you have is a want, not a pain. The cost also has to land in one of five buckets: money, time, risk, emotion, identity. (`pain-cost-test`) Note where your own description lands: "uncomplicated UX" and "none of the features that are a distraction" are close to the four phrases this card flags as *not* evidence — more efficient, better experience, smoother flow, lower cost. The card's own warning: passing this test doesn't find you a real need, it only removes obvious fake ones.
4. **Decoration or painkiller.** Decoration solves a theoretical inconvenience; nobody takes a risk for it, nobody loses sleep over it. A painkiller solves something people are *already* coping with by some other means, and they'll change their behaviour, imperfect product and all. Which is yours? Your own evidence — people happily using pinboard and raindrop, and the fact that the unsolved state of the world is "browser bookmarks, which are free and already installed" — is worth holding against this. (`pain-3rounds`)
5. **Write the one-group-one-moment sentence.** Literally fill in this template: "I only care about one thing: [one tightly bounded group of people], at [one specific moment], is paying what?" The check on it: if your sentence could apply to two or more groups, you haven't cut hard enough, so cut again. This is the method's direct answer to your "is it too specific to my own preferences" worry — the problem it describes isn't that your taste is too narrow, it's that "people who want an uncomplicated bookmarking tool" is too *wide* to tell you anything. (`pain-3rounds`)
6. **Make it possible to reject you.** Three things have to be stated where a stranger can see them: what this is, what it costs, how to start. Then it has to have been in front of at least 5 people who have no reason to spare your feelings. Then you need a date at which, if nothing has happened, you change direction. If any of those is missing, the method's verdict is blunt: that wasn't a delivery, it was self-validation. (`harbor-check`) Right now at least the price line is missing by construction, since it's free — which also means nobody can reject it *on price*, so you learn nothing from the fact that they didn't.
7. **Read your feedback by behaviour only, never by tone.** Praise, "sounds interesting," "I'll try it when it's done," "I know someone who'd need this" — all deleted from the evidence pile, counted as *no response received*. What counts is behaviour: asking what it costs, asking when they can use it, offering their own data, asking whether it connects to a tool they already use. (`feedback-filter`) Applied to you: "nobody signed up" means **you have no feedback, not bad feedback** — and those are different problems with different fixes. And "why should I use this instead of X?" is a question about *you*, not a behavioural signal in either direction.

**Mine — I'm guessing here, and if you do these and it goes wrong, that's on me**

8. **Before you talk to anyone new, read your own backend.** Of the people who did use it, how many came back in week two, week four. Even if that's three people, it is the only first-party behavioural data you own, it costs nothing, and it beats any new interview. (This check is in my source, but it was added by its own testing, not taken from the book — so I'm counting it as mine, not the book's.)
9. **Get the denominator for the landing page** before you read anything into the signup count. Two years of near-zero traffic and two years of rejection look identical in the signup column and need opposite responses.
10. **Go to the week-one quitters and ask what they do *instead* now** — not "why did you stop using it." The second question buys you politeness; the first buys you their actual workflow, including the humbling possibility that they went back to Ctrl-D.
11. **Write three sentences in the form "if they don't want this, the thing I want to know is ___."** Each one has to be answerable by a sentence from *them*. If you can't write three, you aren't set up to learn anything from the next release. (My source flags this as a patch its authors invented because the book's own version of this step — "do you know which three questions to collect answers to?" — is unanswerable as written. So: mine.)
12. **Write down, in one line, what your tool deliberately refuses to do, and name the one person for whom that refusal is a relief.** That's the "instead of X" answer, and it isn't a marketing line — it's a bet about a specific person. "Has the features I care about and not the distracting ones" is a statement about you; "never asks you to tag anything, because you are the person who abandoned three bookmark managers over tagging" is a statement about someone else.
13. **Find three people who are currently *paying* for pinboard or raindrop and ask what they'd lose by switching to yours.** Not what they'd gain. The switching cost is where a free product with a cleaner UX usually dies, and it's the one question your "there is clearly a market" evidence can't answer — a busy category proves the category, not that anyone is unhappy enough to move.

## What this method flatly does not have

Said plainly, not as an apology: these are gaps in my source, not polite deflections.

- **Pricing.** No method for arriving at a number. It only says a price should be clear, fair, and simple enough to self-serve.
- **Interview design.** It tells you to go talk to real people and gives you no questions to ask. Items 10 and 13 above are mine for that reason.
- **Where to publish and how to write a post.** It has a cadence (something monthly about what you got wrong, something quarterly showing a problem-to-solution path) but names no channel and gives no example post. So on "am I marketing this poorly" — I can't answer the channel half at all.
- **Comparative positioning.** This is the big one for you. There is no competitor-comparison method anywhere in this book. Your sharpest question — "why should I use this instead of X" — is answered by *none* of the seven book-given items above. The two that aim at it, 12 and 13, are mine.

And the honest arithmetic on that list: of the 7 book-given items, **3 are things you can go do** (1, 5, 6), **3 are diagnostics** that only tell you where you stand (3, 4, 7), and **1 is a prohibition** (2). None of the 3 actionable ones answers the question you actually asked. You should weigh the list accordingly.

## One thing not to do

The method's name for your situation is "result C: nobody cares" — and it treats that as one of three normal outcomes of a first delivery, not as a failure. Its specific warning is that the reflex at each outcome (scale up when it sells, cut the price when they hesitate, conclude you're not good enough when it's silent) always skips the one thing that outcome was worth: asking why. (`harbor-check`)

And since you said this isn't a complaint: nothing here says stop. For what it's worth, two of the method's "pause" signals do match what you've described — nobody asks about price or next steps, and you've revised the thing repeatedly without any new *behavioural* evidence arriving. The prescription attached to those is explicitly "pause and re-examine the problem definition," and just as explicitly not "change the wording" and not "quit" (`stop-signals`). You didn't ask whether to quit, so I'm not answering that question.
