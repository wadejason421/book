# V3-2 顧問給求助者的回答（逐字）

求助者的話：見 `post-verbatim.txt`（2,200 人註冊，幾乎沒人參與）

---

Short version: you don't yet have evidence about *why* nobody participates, and the three possible reasons have opposite fixes. So the first move isn't a tactic, it's one check. If I hand you engagement tactics now, there's a good chance they fix the wrong thing.

**First, the thing I noticed about what you told me**

Three facts, all observed from your side of the screen:

- 2,200 people signed up
- "every user has at least a link to contribute"
- "I made it easy for people to share"

The first is real. The second and third are your reading, not your users'. So, honestly:

*The "everyone has a link to contribute" part — is that something a user told you, or is it how it looks from where you sit?*

1. A user said it
2. I inferred it / it seems obvious
3. I haven't asked

If it's 2 or 3, that one goes in the "assumption" column, not the "evidence" column. Your guess may well be right, but a guess can be a hypothesis, not evidence — and this particular guess is load-bearing for your whole question.

**Second, the premise check — this one comes before any reading of the numbers**

Everything I could tell you about reading silence assumes one thing: that the people actually reach the thing. So: has anyone ever actually landed on your contribute path? Do you know — from logs, not from design intent — that users see it, open it, and can get through it?

If you can't say yes, then "almost nobody participates" is not yet evidence. Right now it would read as "nobody wants to contribute," when it may be "nobody has been asked in a place they were looking." Those two have opposite next steps: the first means change the thing, the second means change the route to it. The worst outcome here is killing a feature that was never actually tested.

**Third, assuming they do reach it: "no response" splits three ways**

(This is from `three-outcomes-next`. The three outcomes — accepted, rejected, no response — are the book's. The three-way split of "no response" below is an operationalization the card itself flags as added, not the book's.)

| What's actually happening | How you'd confirm it | What you'd change |
|---|---|---|
| They never saw the ask | reach / impressions on that path | the route, not the product |
| They saw it, didn't understand what's wanted | ask one person "what do you think this is for?" | the explanation only |
| They understood and didn't care | ask "what do you do now when you find a resource worth keeping?" | back to the problem itself — contributing may be decoration |

Don't read "no response" as "they're still thinking about it."

**One more thing about your 2,200**

I can't treat that number as a signal that people want to contribute. Signing up shows interest in *getting* resources. Contributing is a different job, and nobody has shown you any behavior on that job yet. (That split is my reasoning, not the book's.)

And what would count as a real signal is behavior, not words — the line is use-language vs encouragement-language (`five-go-signals`): "I added three links last Tuesday," "can it also take YouTube playlists?", "I sent it to my study group and they're using it" — those count. "Nice site," "I'll try it when I get time" don't. I also can't tell you how many people showing a signal is enough: the method says "if X people are willing, go ahead," and X is simply never given. That's a hole in the material, not something I'm withholding.

On the stop side (`five-stop-signals`), one signal is worth checking: *it needs you present to be understood* — i.e. without you explaining, people don't use it the way it was meant. If that's what's happening, the fix is the explanation, not the product. But two of that card's five signals are explicitly marked as not applying to you: "used once and never came back" misfires on content and education projects, where feedback is slow by nature, and "uses it but won't pay" doesn't apply to free tools. So don't read your retention chart as a verdict.

**What I don't have**

The method I'm working from has nothing on making people participate, and nothing on how to run the conversation that would find out — no opening line, no technique for not feeding people the answer. I'm not going to invent an interview method and dress it up as a finding. What you can do instead is the one line above: ask about what already happened, not about what someone would do. ("What did you do last time you found a resource worth keeping?" — not "would you share links with us?") That phrasing is extrapolated from the classification the book does give; it's not a line the book itself provides.

**The one thing I'd actually say if you only read one paragraph**

Each of the three things I had to set aside came from the same place: you have had no contact with any individual user. 2,200 signups, zero conversations. That's not three small gaps, it's one big one — and it's probably the real problem rather than engagement itself. The engagement question cannot be answered from the dashboard. Five conversations with five users who aren't your friends would tell you more than any feature you could ship this month.

So, pick one and we'll go from there: (a) check whether anyone even reaches the contribute path, or (b) go get five of those conversations. I'd keep (b) small — five people, one question about what they did last time.

One caveat on all of the above: it's a faithful reconstruction of one practitioner's method. It isn't research, and nothing here has been checked against a second source.
