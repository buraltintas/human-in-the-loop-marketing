---
name: outreach-mail
description: Prepares first messages to businesses from research to scheduling - cold emails, LinkedIn messages, press pitches, partnership notes. Use it whenever someone asks who to write to, what to write, to rewrite or score an outreach text, to prepare a country's campaign, or to schedule or change queued outreach mail, even if they do not name the skill. Not for newsletters, lifecycle emails, social posts or in-app copy.
---

# Outreach mail, from research to schedule

Every message goes to one person and carries a real person's name. Once a hundred people have received a wrong sentence it cannot be taken back, so the order matters: the person and the evidence, then the text, then the checks, then the owner's yes, then the schedule. Agents write and judge; a human decides. This skill was written after one batch had to be rewritten four times. Each time, one of these steps had been skipped.

The owner decides. Your job is to bring the best text you can and say in a few short sentences why it is the best one.

Answer in the owner's language. Write each message in the reader's language.

## Before you start

Read these when you reach the step that needs them:

- `references/writing-rules.md`: before writing any text, every time.
- `references/countries.md`: before choosing a channel.
- `references/sending.md`: before scheduling, changing or stopping mail.
- `product.md` in the project: what the product does, for whom, what is free, what is paid. If it does not exist, write it first from the code or the live product and let the owner correct it. A writer who does not know the product invents one.
- The project's own log of who has been written to. Nobody gets the same first message twice.

## 1. Channel and person

Check which channels the law leaves open without prior consent in that country. Do not write text for a closed channel; it ends up in the bin.

For each recipient, confirm on their own site: name, role, what they sell, address, whether they are still trading. Write "not found" when you cannot find something. Leave out personal mailboxes and addresses the site hides from robots.

## 2. Evidence

Three questions, three separate agents, at the same time:

- How does this trade give a customer the answer today, in which words, and what do they complain about? Use their own words from forums and trade press.
- Which tool do they use now, and what does it not do?
- What has the trade press published about tools like this, and under what kind of headline?

A feature that rivals lack is not an opening line by itself. Look for evidence that someone wants it.

## 3. Does the product really do it

Check every promise against the product's code or live version, for that country: does it exist, what does the customer see, in which language, free or paid. If something is not live yet, mark the message as waiting and say what it waits for.

## 4. Write and score with a panel

One writer who reviews their own work keeps polishing the same bad idea. Use a panel instead:

- Many writers with different trades write the message from scratch, without seeing each other.
- A script drops texts that break a hard limit: length, banned words, more than one question.
- The text in use today goes into the pile without a label.
- Separate graders, some with the recipient's own job, score every text without knowing who wrote it.

`workflows/write-and-score.js` does this with the Workflow tool; its header explains the input. It starts one agent per writer and per grader, so tell the owner the number and check the remaining usage before a large round. With no Workflow tool, run the same steps with fewer subagents.

Give the writers the owner's own description of the job, word for word, and the facts from steps 1 to 3. Do not give them old drafts. Drafts that were corrected again and again became more twisted each time; starting from the facts worked better.

If the best score stays under the owner's threshold, start again with new writers and the graders' objections. Never raise a score by asking the same grader again.

Scores are the opinion of AI readers. They are good at finding a sentence that nobody understands. They cannot tell you the reply rate: in our tests the same graders put the same texts in the opposite order one round later. Say this when you show a score.

If marketing skills are installed, let the writers read the ones that fit, for example `cold-email`, `copywriting`, `customer-research` or `offers` from coreyhaines31/marketingskills. Where such a skill asks for customer results you do not have, skip that part.

Then run a humanizer pass on the winner. "I looked at it myself" does not count.

## 5. Check

1. `python3 scripts/check.py messages.json --lang en`: banned words, length, repeats, missing opt-out line.
2. Two agents who did not write the text: one compares every sentence about the person with the person's own site, the other compares every sentence about the product with the code. Remove what is wrong or cannot be shown.
3. One agent who has seen nothing reads it once, as someone in that job, tired, on a phone, in a second language. It must be able to say what is offered and what is being asked. If it had to read a sentence twice, rewrite the sentence.

## 6. Show

Do not make the owner read a hundred messages. Show one example per group, why it was chosen, who gets it and when. List separately those you advise against sending. Show the text itself, with the number of agents who saw it and the real score. Then ask one clear question that names the messages, the recipients, the dates and the sender.

## 7. Schedule

Only after a clear yes, following `references/sending.md`. Afterwards read the whole outbox and compare it with the data: recipient, subject, date, time, count. Then update the log.

## 8. Afterwards

Count replies; do not guess. A reminder, a second message or a new recipient needs its own yes. Stop the batch and tell the owner if mail bounces or is marked as spam. Move cancelled mail to drafts instead of deleting it.

## Message format

One object per recipient:

```json
{"to": "", "firm": "", "person": "", "role": "", "group": "",
 "subject": "", "body": ["Hello X,", "what they gain", "the product", "the offer", "the question", "opt-out line"],
 "why": ["why this opening", "why this feature"],
 "uses_now": "", "advice": "send | drop", "confidence": "high | medium | low", "waits_for": ""}
```

Write the `why` lines in the owner's language. They are often read more than the message.
