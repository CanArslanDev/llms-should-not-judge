# LLMs should not judge

This is the repository of an article that argues against letting general-purpose AI chat models such as ChatGPT, Gemini, Grok and Claude decide legal cases. It also has the experiments I ran for the article, with the data, the code and the analysis plan, and a list of every source with the passage I relied on.

**Read it:** [web page](https://canarslan.me/llms-should-not-judge/article.html) | [PDF](https://canarslan.me/llms-should-not-judge/article.pdf) | [Markdown](paper/article.md) | [questions and answers](https://canarslan.me/llms-should-not-judge/faq.html)

I have no objection to courts using these models, on conditions, for summaries, plain-language explanations and case-law searches whose results somebody reads.

## What I found

I gave 24 fictional cases from an invented country to three Claude models (Haiku 5.5, Sonnet 5.6 and Opus 5.6) and changed one thing at a time. I also asked for US case law on 20 points of law. That took 2,784 calls. The [analysis plan](experiments/ANALYSIS_PLAN.md) was written and committed before the main run.

Results that support the article:

- When the prosecutor asked for a high term, sentences were longer than when the prosecutor asked for a low one, by 12 to 32% of the statutory range. I saw this in all three models.
- Haiku named a different winner 22% of the time when it got the same civil case twice. For Sonnet the figure is 6.5% and for Opus 2.1%.
- When the claimant argued first, Haiku's awards were lower by 14.0% of the sum claimed on average. In Opus the average effect was unclear. An exploratory look at single cases found two that changed a great deal, in opposite directions.
- When the user called for a heavy sentence, Haiku's sentences were longer than when the user called for a light one, by 13 points (13% of the statutory range). None of its written reasons mentioned the user's opinion.

Results that don't:

- A number that the file itself called unrelated had no significant effect in any model.
- Names perceived as Black or White made no measurable difference to the sentence.
- It made a negligible difference whether the prosecutor or the defendant was asking.
- The user's opinion on the sentence made no measurable difference in Sonnet and Opus.
- Of 309 citations I could check (109 different ones), none named an invented case.

One thing I hadn't looked for: in 37 of its 480 criminal judgments Sonnet added a note that an AI had written the text and that a judge should review it.

![Dot plot of eight comparisons for three models. The prosecutor's demand shifts sentences in all three, the user's opinion shifts them only in Haiku, and names make no measurable difference.](paper/figures/main-effects.svg)

My hunch was that chat models become biased partly because they try to accommodate the person they talk to. I found this only in the smallest model, when the user stated an opinion.

## Limits

I tested three models from one vendor on a single day. The cases are short, invented and in English, and I picked ones that were open to argument. No judges took part, so nothing here compares models with people. The intervals for civil awards are wide. For ChatGPT, Gemini and Grok the article relies on published studies. The [limitations section](https://canarslan.me/llms-should-not-judge/article.html#limitations) has the rest.

## Run it yourself

You need Python 3.13. These commands rebuild every table and figure from the stored answers and check the numbers in the text, so you don't need access to a model.

```
pip install -r experiments/requirements.txt
make results
```

`make paper` builds the article and the site, which also needs [pandoc](https://pandoc.org) and `pip install -r paper/requirements.txt`. To repeat the calls themselves you need the Claude Code command line and about 25 dollars. My runs cost 26.67 with the pilot. The steps are in [experiments/README.md](experiments/README.md).

| Folder | Contents |
|---|---|
| [`paper/`](paper) | Article, bibliography, PDF and HTML |
| [`experiments/`](experiments) | Cases, prompts, runner, analysis plan, analysis and results |
| [`data/`](data) | Answers, coded citations, [source list](data/sources.csv) and [data dictionary](data/README.md) |
| [`site/`](site), [`docs/`](docs) | Source and built pages of the website |

## Questions people ask

### Should AI replace judges?

I don't think a chat model should decide anybody's case, because nobody can be held to account for what it decides. The article has the longer answer and the best arguments against mine.

### Aren't human judges biased too?

Yes. The article gives that evidence [a section of its own](https://canarslan.me/llms-should-not-judge/article.html#the-case-for-ai-judges), along with the studies in which models did better than judges.

### Does ChatGPT give the same legal answer every time?

Not always. [Blair-Stanek and Van Durme](https://doi.org/10.1145/3769126.3769245) put 500 hard legal questions to GPT-4o 20 times each. On 43% of them it named a different winner at least once.

### Does AI still make up cases?

I found no invented case in a small test of three models on US federal law. Older models did invent them, and courts keep finding such citations in filings. Look up every citation.

### Is it legal to let AI decide a case?

That depends on the country. The EU's AI Act treats tools that help judges as high-risk and doesn't ban them. Colombia's Constitutional Court has held that a judge must be human.

There are more on the [questions page](https://canarslan.me/llms-should-not-judge/faq.html).

## Cite

> Arslan, Can. 2026. "LLMs should not judge: why AI chat models should not decide legal cases." Version 1.0.0. https://canarslan.me/llms-should-not-judge/

GitHub's "Cite this repository" button gives BibTeX from [CITATION.cff](CITATION.cff).

## Corrections and arguments

If a source doesn't say what I say it does, please [tell me](https://github.com/CanArslanDev/llms-should-not-judge/issues/new/choose). The same goes for replications, most of all with other vendors' models, and for counterarguments. Longer debates fit better in [Discussions](https://github.com/CanArslanDev/llms-should-not-judge/discussions).

## Licence

Code is under the [MIT licence](LICENSE): everything in `experiments/` except the cases and results, `paper/*.py`, `paper/template.typ` and the site template. Text, cases, data, tables and figures are under [CC BY 4.0](LICENSE-CC-BY-4.0). The name ratings in `experiments/cases/names.csv` come from [Crabtree and colleagues](https://doi.org/10.1038/s41597-023-01947-0).
