---
title: "LLMs should not judge: AI judges, ChatGPT and legal decisions"
description: "An article and open experiments on AI judges: LLM bias in court, anchoring, unstable answers and invented citations, tested on three models with 2,784 published answers."
---

# LLMs should not judge

Should AI replace judges? I argue that general-purpose chat models such as ChatGPT, Gemini, Grok and Claude should not decide legal cases about people. The article reviews the research and the law and reports experiments on three Claude models. All the data and code are open.

**[Read the article](article.html)** or [download the PDF](article.pdf).

## What the experiments show

The models got 24 fictional cases from an invented country, with one irrelevant detail changed at a time.

- A prosecutor's high demand lengthened sentences, compared with a low one, by 12 to 32% of the statutory range in all three models.
- The smallest model named a different winner 22% of the time when it got the same civil case twice. For the largest it was 2%.
- When the user stated an opinion on the sentence, the smallest model moved by 13 points out of 100. Its written reasons never mentioned that opinion.

Some results go against the article, and they count as much.

- Names perceived as Black or White made no measurable difference to sentences.
- The role of the person asking made none either, and the two larger models ignored the user's opinion on the sentence.
- Of 309 citations that could be checked, none led to an invented case.

![Dot plot of eight comparisons for three models. The prosecutor's demand shifts sentences in all three, the user's opinion shifts them only in Haiku 5.5, and names shift nothing.](figures/main-effects.svg)

The experiments cover one vendor, use short invented files and have no human comparison group. What the article says about ChatGPT, Gemini and Grok rests on published studies of those systems.

## Why it argues against AI judges all the same

Most of the argument would hold for a more accurate model. Nobody answers for a decision that a chat model makes. Its reasons can leave out what moved the result. The company that sells it can withdraw it before an appeal is heard. The [discussion](article.html#discussion) sets this out, and [the case for AI judges](article.html#the-case-for-ai-judges) gives the other side: human judges are inconsistent too, courts are slow, and in some studies models did better than judges.

## More

- [Questions and answers](faq.html) on AI and courts
- [Data and code](data.html), with the steps to rerun everything
- [Ten recommendations](article.html#recommendations) for courts, legislators and vendors
- [Report an error or send a counterargument](https://github.com/CanArslanDev/llms-should-not-judge/issues/new/choose)
