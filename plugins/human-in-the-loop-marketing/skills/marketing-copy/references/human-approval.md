# When the owner answers

The answer is rarely a plain yes or no. Find the kind of answer you got in this table before you touch anything.

| The owner says | What you do | Where it goes back to |
|---|---|---|
| Yes | Send or schedule exactly the text that was shown, to the people and on the days that were named | Step 7 |
| "Change this sentence", "shorter", "add that we also…" | Run a revision round | Step 4 |
| A new fact, offer or promise | Check it against the product and the country first, then run a revision round | Steps 1 and 3 |
| "Never write that again" | Save it as a rule, then check every text that is waiting or scheduled | All open texts |
| "Use this skill", or a link to one | Follow `adding-skills.md`, then run the round again | Step 4 |
| "Is this a good opening?" | Answer the question with the reason. A question is not an order to change the text | Nowhere |
| "Not now", "leave this group out" | Mark it as waiting or dropped, with the reason. Keep the text | The log |
| Something unclear, or yes to one of two things you asked | Do the part that is certain, send nothing, and ask about the rest | Step 6 |

Silence is not a yes. A yes covers one text, one group of people and one set of dates.

## A revision round

1. Write the request down in the owner's own words. Do not translate it into marketing language.
2. Say whether you agree, and why, before you start. Then carry it out either way. Change your opinion when you learn something new, and say what it was.
3. If the owner writes again while a round is running, stop the round and start it with the new words. A round that answers yesterday's request costs the same.
4. Do not patch the sentence in by hand. Give the request to the panel: put it in `requests` and the text in use today in `current`, and run `workflows/write-and-score.js` again. Writers carry the request out and the jury scores the new texts next to the old one without knowing which is which.
5. Repeat until the jury lets the text go out. If it does not, ask the owner for the fact or decision that is missing, not for approval.
6. A sentence the owner wrote stays word for word. Tell the jury that it is fixed, so that they judge the text around it. If the score drops, show the real number and say what you think of the change.
7. If the old text wins, say so and show both: the best text that carries out the request, and the old one with its score. The owner chooses.
8. Owners add sentences one at a time and the text grows with each. When it has grown, put a shorter version that keeps their points next to it and let the jury compare. Show the winner and say what was left out.
9. A score belongs to the text that was scored. If anything changed since, say that the jury has not seen this version, and do not answer "is it good?" with your own opinion alone.
10. Humanizer, checks, show again. Name what changed in one line, so that the owner does not have to compare two texts.

## A rule that lasts

One objection from the owner often applies to every text you have. "No launch dates" was said about one email, and the same words stood in a hundred others.

- Write the rule and the reason in the project's `rules.md`, in the owner's words, with the date.
- If a script can find it, add it to `rules.json`: `[{"pattern": "\\blaunch", "why": "the reader gains nothing"}]`, and run `scripts/check.py messages.json --rules rules.json` over everything that is waiting or scheduled.
- Changing a text that is already scheduled needs its own yes. Afterwards read it back from the outbox.

## What the owner sees

Keep one page with every text that is waiting, scheduled or sent, and update it with every change. When the page is older than the texts, the owner approves the wrong thing.

The owner is not the reader. "I would not open this" is information worth checking with the jury. It does not decide alone whether an estate agent would open it. What goes out, to whom and when is always the owner's decision.

## Replies

A reply from a recipient starts a new, smaller round: their message becomes the evidence, the owner's wish becomes the brief, and the answer goes through writers, jury and approval like any other text. The rule holds for a one-line answer too. If they ask something you left out of the first message, such as the price or where you found the address, tell the truth.

An answer that offers something needs the next step ready before it goes out: what you will make if they say yes, from which sources, in which languages, and who checks the figures. A trial run proves that you can make it. The real one waits for their yes, and the owner sees it before they do.

When the reader answers with a link or the name of another product, they are usually asking "are you like this?". Look at it before you write, on a phone as well, say plainly what is the same and what is different, and do not talk the other product down. The first sentence answers the question.

A reply does not have to end with a question. When the reader asked something, answer it and leave the door open ("if something keeps getting in your way, tell me"). A question added only because messages usually end with one reads as a sales trick.
