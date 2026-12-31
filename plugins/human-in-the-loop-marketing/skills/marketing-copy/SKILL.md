---
name: marketing-copy
description: Prepares marketing copy from research to approval with separate writer and jury agents - cold emails, LinkedIn messages, press pitches, landing pages, social posts, app store and event text, ads. Use it whenever someone asks who to write to, what to write, to write, rewrite or score a text that goes out to customers or the press, or to prepare a country's campaign, even if they do not name the skill. Not for in-app labels, legal text or technical documentation.
---

# Marketing copy, from research to approval

Marketing copy speaks for real people. Once a hundred readers have seen a wrong sentence it cannot be taken back, so the order matters: the reader and the evidence, then the text, then the checks, then the owner's yes, then the schedule. Agents write and judge; a human decides. This skill was written after one batch of emails had to be rewritten four times. Each time, one of these steps had been skipped.

The owner decides. Your job is to bring the best text you can and say in a few short sentences why it is the best one.

Answer in the owner's language. Write the copy in the reader's language.

## Before you start

Read these when you reach the step that needs them:

- `references/research.md`: before anything else about a reader. No dossier, no text. This includes a one-line answer.
- `references/writing-rules.md`: before writing any text, every time.
- `references/countries.md`: before choosing a channel. `references/adding-a-country.md` when the country is not in it.
- `references/human-approval.md`: every time the owner answers.
- `references/adding-skills.md`: before the first text, and whenever the owner names a skill.
- `references/sending.md`: before scheduling, changing or stopping mail.
- `product.md` in the project: what the product does, for whom, what is free, what is paid. If it does not exist, write it first from the code or the live product and let the owner correct it. A writer who does not know the product invents one.
- `rules.md`, `rules.json` and `skills.md` in the project: what the owner has ruled out, and which skills they added. Create them with the first rule or skill.
- The project's own log of who has been written to. Nobody gets the same first message twice.

## What changes with the kind of text

| Text | Before writing | The jury asks | Goes out |
|---|---|---|---|
| Email, LinkedIn message, press pitch | Law, person, role (step 1) | Does this person answer? | Step 7, one by one |
| Landing page, store or event text | Where the reader comes from and what they already know | Do they do the one thing the text asks? | The owner publishes, or says yes to a named place |
| Social post, ad | Rules of the platform, and which claims need proof there | Do they stop, and do they understand it? | Same |

Steps 2 to 6 are the same for all of them.

## 1. Channel and person

For messages to a person or a firm. For a page, a post or an ad, describe the reader instead: their job, where they come from, what they know already.

Check which channels the law leaves open without prior consent in that country. Do not write text for a closed channel; it ends up in the bin.

Fill in the dossier from `references/research.md` for each recipient: their own site, their other firms, what customers say about them, what they have said themselves, and how a case runs at their desk. A profile headline is not enough. Write "not found" when you cannot find something. Leave out personal mailboxes and addresses the site hides from robots.

## 2. Evidence

Three questions, three separate agents, at the same time:

- How does this trade give a customer the answer today, in which words, and what do they complain about? Use their own words from forums and trade press.
- Which tool do they use now, and what does it not do?
- What has the trade press published about tools like this, and under what kind of headline?

A feature that rivals lack is not an opening line by itself. Look for evidence that someone wants it.

## 3. Does the product really do it

Check every promise against the product's code or live version, for that country: does it exist, what does the customer see, in which language, free or paid. If something is not live yet, mark the message as waiting and say what it waits for.

An offer is a promise too. If the text says "shall I make you an example?", make one before the text goes out, with the real product, and check every figure with a second, independent calculation. If you cannot make it, take the offer out. Write down what the real one needs (inputs, sources, languages), so a yes can be answered the same day. The owner sees the example before the reader does.

## 4. Write and score with a panel

One writer who reviews their own work keeps polishing the same bad idea. Use a panel instead:

- Many writers with different trades write the text from scratch, without seeing each other.
- A script drops texts that break a hard limit: length, banned words, more questions than allowed. Read its log: when it drops every text, the limit is wrong, not the writers.
- The text in use today goes into the pile without a label.
- Separate graders, some with the recipient's own job, score every text without knowing who wrote it. For each text they also say whether it may go out as it is and, if not, what must change.
- An agent who wrote and scored nothing checks the winner against the dossier and the product facts.
- Every objection goes back to a few writers, who rewrite the best texts. The jury scores again, and this repeats until it lets a text go out.

`workflows/write-and-score.js` does this with the Workflow tool; its header explains the input. It starts one agent per writer, reviser and grader, and the jury can sit up to four times, so tell the owner the number and check the remaining usage before a large round. With no Workflow tool, run the same steps with fewer subagents.

Give the writers the owner's own description of the job, word for word, and the facts from steps 1 to 3. The dossier goes into `research` for each recipient; the workflow refuses to start without it. Graders read it too, because the recipient knows these things and will notice a wrong word at once. Do not give them old drafts. Drafts that were corrected again and again became more twisted each time; starting from the facts worked better.

A score above the threshold does not make a text ready. It is ready when the jury has stopped objecting, by default at most a quarter of it, and the checker finds nothing that must change. We used to show the owner a winner with a good score together with the objection that was still open. Their answer: "If the jury objects, why does it come to me?" An open objection is work for the writers.

Some objections cannot be written away, because the answer needs a fact nobody gave you or a decision only the owner can make. The workflow returns those texts with `ready: false` and `stuckOn`. Look for the fact yourself first. If it cannot be found, ask the owner for that one thing in one sentence, and do not present the text for approval.

Never write the opening into the brief. Before the first round, answer one question in plain words: why is this person writing to this reader? If there is no true answer, there is no message to write. When most writers come back with the same first sentence, the brief wrote it, and the jury's score says nothing about whether it was a good idea.

When a round fails, do not repeat it at the same size: double the panel. `doubling: true` sends the objections to twice as many writers and lets twice as many graders score (40 and 40, then 80 and 80, then 160 and 160). Tell the owner the size before each step, because each costs twice the one before. If you work with a smaller panel than the owner agreed to, say so before you start, and never loosen the length limit to let a text through.

If the best score stays under the owner's threshold, start again with new writers and the graders' objections. Never raise a score by asking the same grader again, and never clear an objection by raising `maxObjecting`.

Scores are the opinion of AI readers. They are good at finding a sentence that nobody understands. They cannot tell you the reply or click rate: in our tests the same graders put the same texts in the opposite order one round later. Say this when you show a score.

If marketing skills are installed, let the writers read the ones that fit, for example `cold-email`, `copywriting`, `customer-research` or `offers` from coreyhaines31/marketingskills. Say which ones the writers read when you show the text. `references/adding-skills.md` explains how to choose, connect and test one.

Then run a humanizer pass on the winner. "I looked at it myself" does not count.

## 5. Check

1. For messages: `python3 scripts/check.py messages.json --lang en`. It looks for banned words, length, repeats and a missing opt-out line. Add `--rules rules.json` when the owner has ruled something out.
2. Read what the workflow's checker says about the winner, including `worthKnowing`. Then check it yourself against the person's own site and the product's code. Remove what is wrong or cannot be shown.
3. One agent who has seen nothing reads it once, as someone in that job, tired, on a phone, in a second language. It must be able to say what is offered and what is being asked. If it had to read a sentence twice, rewrite the sentence.

## 6. Show

Only a text with `ready: true` is shown for approval. Changing a word afterwards sends it back to the jury: put the new text in `candidates`.

Do not make the owner read a hundred messages. Show one example per group, why it was chosen, who gets it and when. List separately those you advise against sending. Show the text itself, with the number of agents who saw it, the real score and how many of the jury still objected. Then ask one clear question that names the texts, who sees them, where, and on which dates.

The answer is rarely a plain yes. The owner corrects a sentence, asks for something to be added, rules something out for good, names a skill to use, or holds a group back. Each of these goes back to a different step, and `references/human-approval.md` says which. Two things hold for all of them: a change goes back through writers and jury with the old text in the pile, and nothing is sent until the new text has been shown and approved.

## 7. Send or publish

Only after a clear yes, and exactly the text that was approved. For messages follow `references/sending.md`. Afterwards read the whole outbox and compare it with the data: recipient, subject, date, time, count. Then update the log.

## 8. Afterwards

Count replies, sign-ups or clicks; do not guess. An answer to a reply goes through steps 4 to 6 again, however short it is. A reminder, a second message or a new recipient needs its own yes. Stop the batch and tell the owner if mail bounces or is marked as spam. Move cancelled mail to drafts instead of deleting it.

## Message format

One object per recipient:

```json
{"to": "", "firm": "", "person": "", "role": "", "group": "",
 "subject": "", "body": ["Hello X,", "what they gain", "the product", "the offer", "the question", "opt-out line"],
 "why": ["why this opening", "why this feature"],
 "uses_now": "", "advice": "send | drop", "confidence": "high | medium | low", "waits_for": ""}
```

Write the `why` lines in the owner's language. They are often read more than the message.
