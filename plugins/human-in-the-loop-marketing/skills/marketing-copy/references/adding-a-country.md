# Adding a country

Do this before anyone writes a text for that country, so that no text is written for a closed channel. When you are done, add one row to `countries.md` and a folder for the country in the project.

## 1. What may be sent without consent

Answer these seven questions. Give each answer a link and the date you read it.

1. May you email a company that has not asked for it?
2. Does a one-person firm count as a company or as a private person?
3. Is `info@firm` treated differently from `name.surname@firm`?
4. Does the rule apply to a sender in another country?
5. What must the message contain: sender, postal address, a note that it is an advertisement, a way out?
6. What about LinkedIn messages, phone, WhatsApp and post?
7. What does a mistake cost, who enforces it, and has anyone really been fined for this?

Read in this order: the text of the law, then the regulator's own guide, then two law firms that explain it for business senders, then real cases. A blog that sells email software is not a source.

Then look at practice: how do firms in that country write to each other, and what happens to them? For Germany the answer for cold email stayed no, but the question led us to what is open: press, partners, fairs, your own posts, and a personal request to connect that sells nothing.

Give every channel one of three words:

| Word | Meaning |
|---|---|
| Open | A text or a regulator says so |
| Closed | A text says so. Nobody writes copy for this channel |
| Unclear | You found neither. Write down what you did find, and let the owner decide with that in front of them |

## 2. Who the readers are

- Which trades do this job there, and under which name? "Mortgage broker" and "loan officer" are different jobs in some countries.
- Is there a public register of licensed firms? It gives you names and shows who has stopped trading.
- Where do they read, meet and complain? Trade press, associations, fairs, forums.

## 3. How they speak

- The trade's own word for the thing you help with, taken from their own sites and not from a dictionary.
- The language of business messages. It is not always the official one.
- Form of address, and whether names show gender. If you are not sure, use the full name.
- Currency, date format, and first names for examples that belong to that country.

## 4. Whether the product works there

Check step 3 of the skill again for this country: which features are switched on, in which language the customer's page appears, what is free, and which page the link in the signature opens. A feature that is not open there is not mentioned there.

## 5. When

Working days, public holidays, the reader's morning in your time zone, and the weeks when that trade has no time. In the United Arab Emirates the weekend is Saturday and Sunday and Friday is short, and Ramadan moves every year.

## 6. Write it down

- Add the row to `countries.md`: channel, what the message needs, link, date.
- If the language is new, add its banned words, weak openings and opt-out line to `BANNED`, `OPENING` and `OPT_OUT` in `scripts/check.py`.
- Give the jury two or three people from that country and that trade in `ownGraders`.
- Write two messages and take them through the whole process before you prepare the rest.

Check the row again before every batch. If it is older than three months, read the official page once more.

To share a country, open a pull request with the row, the links and the date. Rows without an official link are not accepted.

## Example: United Arab Emirates

What we found on 29 December 2026, in the shape you should end up with:

| Channel | Result | Why |
|---|---|---|
| One email to a firm's general address | Unclear, usable with care | We found no law that forbids or fines it. The telecom regulator's [2009 policy](https://tdra.gov.ae/-/media/About/regulations-and-ruling/EN/Unsolicited-Elrctronic-Commuincations--pdf.ashx) calls advertising without consent spam and makes no exception for firms, but puts the duty on telecom companies |
| Email to `name.surname@firm` | Closed for us | It is personal data, and the [data protection law](https://u.ae/en/about-the-uae/digital-uae/data/data-protection-laws) asks for consent |
| Phone | Closed for us | The 2024 telemarketing decisions ask for a local licence, a local number and prior approval |
| WhatsApp first message | Closed | WhatsApp itself asks for consent |
| Press | Open | Several outlets accept releases |

What we did with it: one message to the address the firm shows on its own site, no reminder, a line that says how to stop, and nobody in the DIFC and ADGM free zones, which have data rules of their own.
