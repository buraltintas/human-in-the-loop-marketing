# Sending

Scheduling is sending. Do it only after the owner has seen who gets which message on which day and said yes. A yes to "update the text" does not cover new recipients, and a yes to the first message does not cover the second.

- Keep it slow. We send at most four a day for all countries together, each written for one person. A new domain has no reputation to spend.
- Set up SPF, DKIM and DMARC before the first message, and send one test to a Gmail and an Outlook address you own.
- Use a separate service from the one that sends login codes and receipts. Most of those services forbid cold outreach, and a complaint there would stop your users' mail.
- Send on working days, in the reader's own morning.
- No open tracking. No attachment in the first message.
- Try two messages first, look at them on screen, then schedule the rest.
- Compare before and after. Read recipient, subject, body, date and time back from the outbox. Check that "send later" really has the custom date; some mail apps default to a few minutes.
- Stop on the first bounce or spam report and tell the owner.
- Use the mail provider's official API or import. Follow its terms.
