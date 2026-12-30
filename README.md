<p align="center"><b>English</b> &nbsp;|&nbsp; <a href="README.tr.md">Türkçe</a></p>

# human-in-the-loop-marketing

Human-in-the-loop AI marketing. A Claude Code skill that prepares the marketing copy you send out, from research to approval: emails, LinkedIn messages, press pitches, landing pages, social posts and store text.

Writers write. A jury scores without knowing who wrote what and says what is missing. The text goes back to the writers until the jury lets it go out. The winner goes through a humanizer, and then it comes to you. Nothing is sent or published until you say yes.

```mermaid
flowchart TD
  P[You describe the job<br/>in your own words] --> A[Research<br/>reader, firm, customer reviews,<br/>country, product]
  A --> K{Dossier<br/>complete?}
  K -->|no| A
  K -->|yes| B[Writers<br/>work apart]
  B --> C[Jury<br/>scores blind and objects]
  C --> I{Does the jury<br/>let it go out?}
  I -->|no| H[Writers answer<br/>the objections]
  H --> C
  H -->|a fact or decision<br/>is missing| Q[You are asked<br/>that one thing]
  Q --> H
  I -->|yes| D[Humanizer<br/>and fact check]
  D --> F{You read it}
  F -->|change it, add this,<br/>never write that| R[Your words join the brief<br/>and the rules]
  F -->|use this skill| S[Skill is read, shown to you,<br/>installed]
  R --> B
  S --> B
  F -->|yes| G[Send or publish]
  G -->|a reply arrives| B
```

## Why we made it

We prepared emails to more than a hundred firms to introduce our own product in three countries. The first batch had to be rewritten four times, because each time we had skipped a step: confirming the person, checking that the product really does what the email says, having somebody else read it.

An AI that writes alone gets more twisted the more it corrects itself. In our latest round 40 writers rewrote two short messages from scratch and 40 other agents scored them. The versions one agent had written earlier were in the pile without a label. One came last of 41, the other 27th of 40.

Then the owner asked whether we had read the two readers' own sites and their customers' reviews. We had read only their profile headlines. One winning text gave the reader the wrong trade, and the other asked a beginner's question about work the reader had done for years. No grader had noticed, because nobody had told them either. Since then nothing is written without research, and the jury knows who the reader is.

## What it does

1. Reader and channel: for a page or a post it describes the reader and where they come from. For a message it checks whether you may write without consent in that country, then reads the person's own site, their other firms, what customers say about them and what they have said themselves. The result is a short dossier with sources, and the workflow refuses to write without it. [`research.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/research.md)
2. Evidence: how this trade works today, which tool it uses, and what the press has written about similar tools.
3. Product: checks every promise against the code or the live product.
4. Writers and jury: writers from different trades write the same text without seeing each other. Separate graders score the texts blind. The text you use today goes into the pile too.
5. Revision: every objection goes back to the writers, and the jury scores the new text next to the earlier winner. This repeats until the jury lets a text go out. A text with an open objection does not come to you for approval. When the answer needs something only you know, you are asked for that one thing.
6. Humanizer: removes the marks of machine writing from the winner.
7. Checks: a scan for banned words, length and repeats, verification of the claims, and one reading by an agent that has never seen the text.
8. Approval: who gets which text on which day. It asks one clear question and waits.
9. Your answer: a correction or a wish goes back to the writers in your own words, and the jury scores the new text next to the old one. "Never write that again" becomes a rule, and every waiting text is checked against it. [`human-approval.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/human-approval.md) lists every kind of answer and where it leads.
10. New skills: name one at any point. It is read first, you are told what it does and what it runs, and after your yes the writers use it in the next round. [`adding-skills.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/adding-skills.md)
11. Send or publish: messages go out a few a day, one by one. It stops when mail bounces or is marked as spam. The answer to a reply goes through the same steps, even when it is one line.

## What it uses

| Part | What it is for |
|---|---|
| [Claude Code](https://claude.com/claude-code) | Runs the skill and starts the writers and the jury as separate agents |
| [`write-and-score.js`](plugins/human-in-the-loop-marketing/skills/marketing-copy/workflows/write-and-score.js) | The workflow that writes, scores, revises and scores again |
| [`check.py`](plugins/human-in-the-loop-marketing/skills/marketing-copy/scripts/check.py) | Scans for banned words, length, repeats and missing fields. Needs only Python 3 |
| [humanizer](https://github.com/blader/humanizer) (Siqi Chen, MIT) | Finds the marks of AI writing. Installed separately |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) (Corey Haines, MIT) | The marketing knowledge the writers read: cold-email, copywriting, customer-research, offers. Optional, installed separately |

The writing rules are in [`writing-rules.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/writing-rules.md) and the country rules in [`countries.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/countries.md). They cover the United Kingdom, the United States, Germany, the United Arab Emirates and Türkiye.

## Adding a country

[`adding-a-country.md`](plugins/human-in-the-loop-marketing/skills/marketing-copy/references/adding-a-country.md) is the guide: seven questions about what may be sent without consent, where to look for the answers, how that trade speaks there, whether the product works there, and what to write down. It ends with the United Arab Emirates as a worked example. To share a country, open a pull request with the row, the official links and the date you read them.

## Install

In Claude Code:

```
/plugin marketplace add buraltintas/human-in-the-loop-marketing
/plugin install human-in-the-loop-marketing@human-in-the-loop-marketing
```

For the humanizer:

```
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Then ask in plain words inside your project: "I want to write to estate agents in Leeds. Who do we write to, and what?" The first thing it asks for is a `product.md` that describes your product. If you do not have one, you write it together.

## Good to know

- A score is the opinion of AI readers and says nothing certain about replies or clicks. The same jury once put the same texts in the opposite order one round later. It is good at finding a sentence nobody understands and unreliable at predicting which text gets more answers.
- We do not know the reply rate of our own messages yet, so there is no success figure here.
- A large round uses a lot of your plan. The round with 40 writers and 40 graders processed about 5.5 million tokens. The workflow starts with 10 writers by default, and the jury can sit up to four times.
- The country notes are not legal advice. Open the official page again before each batch.
- So far we have used it mostly for emails and LinkedIn messages. Pages, posts and store text go through the same steps, but we have tried those less.
- This is not a bulk mail tool. Each message is written for one person.

## License

[MIT](LICENSE)
