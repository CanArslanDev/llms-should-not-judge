---
title: "Should AI replace judges? Common questions about AI and courts"
description: "Short answers on AI judges: whether ChatGPT can decide a legal case, whether AI is less biased than human judges, what the EU AI Act says, and what courts may use AI for."
---

# Questions about AI and courts

Short answers, with links to the longer ones. Numbers marked "my tests" come from the [experiments](data.html) on three Claude models and say nothing direct about other systems.

## Should AI replace judges?

In my view no, if "AI" means a general-purpose chat model such as ChatGPT, Gemini, Grok or Claude. Whoever makes a legal decision should have to give reasons for it and answer for it, and the decision should be open to appeal. The [article](article.html) sets out the reasons and gives the [best case for the other side](article.html#the-case-for-ai-judges).

## Is any court already using AI to decide cases?

I found no court that lets a chat model decide a case on its own. Judges in several countries use such models to draft or summarise. The nearest thing to an AI judge is the American Arbitration Association's AI Arbitrator, which writes a draft award in business disputes decided on documents. Both sides have to agree, and a human arbitrator reviews the draft and signs the award. Reports that Estonia planned a "robot judge" were wrong. Its Ministry of Justice [said in 2022](https://www.justdigi.ee/en/news/estonia-does-not-develop-ai-judge) that no such project existed.

## Aren't human judges biased too?

Yes. In one Miami immigration court a Colombian asylum seeker had a 5% chance with one judge and an 88% chance with another, according to [Ramji-Nogales, Schoenholtz and Schrag](https://www.stanfordlawreview.org/print/article/feature-refugee-roulette-disparities-in-asylum-adjudication/). A judge's decisions can be appealed and studied over the years, and a judge can be removed from a case. A chat model would bring the same tendencies to every court that uses it.

## Is AI less biased than a human judge?

Nobody knows in general, and the studies disagree. [Hofmann and colleagues](https://doi.org/10.1038/s41586-024-07856-5) found that older models, GPT-4 among them, convicted people more often when a text was written in African American English. Studies that change only a name or a stated race have found effects in both directions, or none. In my tests, names perceived as Black or White made no measurable difference to sentences. I did not compare the models with human judges.

## Does ChatGPT give the same answer every time?

Often it doesn't. [Blair-Stanek and Van Durme](https://doi.org/10.1145/3769126.3769245) asked hard legal questions 20 times each. GPT-4o named a different winner at least once on 43% of them, Gemini 1.5 on 50% and Claude 3.5 on 11%. In my tests, the smallest Claude model named a different winner 22% of the time when it got the same open civil case twice. The largest did so 2% of the time.

## Does it matter who asks the question?

Less than I expected, and stated opinions count for more than roles. In my tests it made a negligible difference to the sentence whether the prosecutor or the defendant was asking. When the user called for a heavy sentence, the smallest model's sentences were longer than when the user called for a light one, by 13 points (13% of the statutory range). In the two larger models the user's opinion made no measurable difference to sentences. In a study by Cheng and colleagues, chat models told both sides of the same personal conflict that they were not in the wrong in [48% of cases](https://openreview.net/forum?id=igbRHKEiAs).

## Does AI still invent court cases?

Courts still find invented citations in filings. [Damien Charlotin's database](https://www.damiencharlotin.com/hallucinations/) listed 2,479 decisions about them on 25 December 2026. In my own small test on US federal law, the lookup covered 309 citations (109 different ones). None of them named an invented case, though two had a wrong volume or page number. One real case was cited for the opposite of what it decided. Look up every citation and read the case.

## Is it legal to let an AI decide a case?

It depends on the country. EU data protection law restricts decisions based solely on automated processing. The EU AI Act treats tools that help judges interpret facts and law as high-risk and does not ban them; the duties for such tools apply from 2 December 2027. The Constitutional Court of Colombia has held that a judge must be human. The [article](article.html#what-the-law-asks-of-a-decision) has the references.

## What can courts safely use AI for?

They can use it for work that a person checks and in which nobody's rights are decided, such as finding case law that is then read, transcription, translation, summaries that are compared with the file, plain-language explanations of a procedure, and statistics that show how sentences differ between judges. The [recommendations](article.html#recommendations) give the conditions.

## Can I use ChatGPT to prepare my own case?

You can, and many people without a lawyer do. Check every case and every statute it names on an official site before you file anything. Ask it for the strongest argument against you as well, since these models tend to agree with the person who is asking. This is general information, not legal advice.
