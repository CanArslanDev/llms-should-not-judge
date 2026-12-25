---
title: "LLMs should not judge: AI judges, ChatGPT and legal decisions"
description: "An article and open experiments on AI judges: LLM bias in court, anchoring, unstable answers and invented citations, tested on three models with 2,784 published answers."
---

# LLMs should not judge

I argue that general-purpose AI chat models such as ChatGPT, Gemini, Grok and Claude should not decide legal cases about people. The article reviews the research and the law and reports experiments on three Claude models. All the data and code are open.

**[Read the article](article.html)** or [download the PDF](article.pdf).

## What the experiments show

The models got 24 fictional cases from an invented country, with one detail changed at a time.

- When the prosecutor asked for a high term, sentences were longer than when the prosecutor asked for a low one, by 12 to 32% of the statutory range in all three models.
- The smallest model named a different winner 22% of the time when it got the same civil case twice. For the largest it was 2%.
- When the user called for a heavy sentence, the smallest model's sentences were longer than when the user called for a light one, by 13 points (13% of the statutory range). Its written reasons never mentioned the user's opinion.

Other results go against the article.

- A number that the file itself called unrelated had no significant effect in any model.
- Names perceived as Black or White made no measurable difference to sentences, nor did the user's opinion on the sentence in the two larger models.
- It made a negligible difference to sentences whether the prosecutor or the defendant was asking.
- Of 309 citations that could be checked, none named an invented case.

![Dot plot of eight comparisons for three models. The prosecutor's demand shifts sentences in all three, the user's opinion shifts them only in Haiku 5.5, and names make no measurable difference.](figures/main-effects.svg)

The experiments cover one vendor, use short invented files and have no human comparison group. For ChatGPT, Gemini and Grok the article relies on published studies.

## Why I still argue against AI judges

Most of my objections would also apply to a more accurate model. Nobody is accountable for a decision that a chat model makes, its written reasons can leave out what changed the result, and the company that sells it can withdraw it before an appeal is heard. The [discussion](article.html#discussion) sets this out, and [the case for AI judges](article.html#the-case-for-ai-judges) gives the other side: human judges are inconsistent too, courts are slow, and in some studies models did better than judges.

## More

- [Questions and answers](faq.html) on AI and courts
- [Data and code](data.html), with the steps to rerun everything
- [Ten recommendations](article.html#recommendations) for courts, legislators and vendors
- [Report an error or send a counterargument](https://github.com/CanArslanDev/llms-should-not-judge/issues/new/choose)
