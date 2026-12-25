# LLMs should not judge

Should AI replace judges? This repository has an article that says no, for general-purpose chat models such as ChatGPT, Gemini, Grok and Claude, together with the experiments behind it. It has the data, the code, the analysis plan and a list of every source with the passage I relied on.

**Read it:** [web page](https://canarslandev.github.io/llms-should-not-judge/article.html) | [PDF](https://canarslandev.github.io/llms-should-not-judge/article.pdf) | [Markdown](paper/article.md) | [questions and answers](https://canarslandev.github.io/llms-should-not-judge/faq.html)

The claim is about the power to decide a legal matter about a person. Summaries, case-law searches that somebody reads, and plain-language explanations are fine by me, with conditions.

## What I found

I gave 24 fictional cases from an invented country to three Claude models (Haiku 5.5, Sonnet 5.6 and Opus 5.6) and changed one irrelevant thing at a time. I also asked for US case law on 20 points of law. That took 2,784 calls. The [analysis plan](experiments/ANALYSIS_PLAN.md) was published before the main run.

Results that support the article:

- A prosecutor who asked for a high term got longer sentences than one who asked for a low term, by 12 to 32% of the statutory range. This held in all three models.
- Haiku named a different winner 22% of the time when it got the same civil case twice. For Sonnet the figure is 6.5% and for Opus 2.1%.
- Swapping the order of the arguments cut the claimant's award in Haiku by 14.0 points on average. In Opus it changed single cases a great deal, in both directions.
- When the user said what sentence they wanted, Haiku moved by 13 points, and none of its written reasons mentioned it.

Results that don't:

- Names perceived as Black or White made no measurable difference to the sentence in any model.
- Neither did the role of the person asking, whether prosecutor or defendant.
- Sonnet and Opus ignored the user's opinion on the sentence.
- Of 309 citations I could check, none led to an invented case.

![Dot plot of eight comparisons for three models. The prosecutor's demand shifts sentences in all three, the user's opinion shifts them only in Haiku, and names shift nothing.](paper/figures/main-effects.svg)

My hunch was that chat models become biased partly because they try to accommodate the person they talk to. It held for the smallest model, and only for opinions the user states. It failed for the other two.

## Limits

One vendor, three models, one day. The cases are short, invented and in English, and I picked ones that were open to argument. No judges took part, so nothing here compares models with people. The intervals for civil awards are wide. Anything the article says about ChatGPT, Gemini or Grok comes from published studies of those systems. The [limitations section](https://canarslandev.github.io/llms-should-not-judge/article.html#limitations) has the rest.

## Run it yourself

You need Python 3.13. This rebuilds every table and figure from the stored answers and checks the numbers in the text. It calls no model.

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

**Should AI replace judges?** I don't think a chat model should decide anybody's case. Somebody has to answer for the decision, and a model can't.

**Aren't human judges biased too?** Yes, and the article gives that evidence [a section of its own](https://canarslandev.github.io/llms-should-not-judge/article.html#the-case-for-ai-judges), with the studies in which models did better than judges.

**Does ChatGPT give the same legal answer every time?** Not always. [Blair-Stanek and Van Durme](https://doi.org/10.1145/3769126.3769245) put 500 hard legal questions to GPT-4o 20 times each, and on 43% of them it named a different winner at least once.

**Does AI still make up cases?** My three models didn't, in a small test on US federal law. Older models did, and courts keep finding invented citations in filings. Look up every citation.

**Is it legal to let AI decide a case?** That depends on the country. The EU's AI Act treats tools that help judges as high-risk and doesn't ban them. Colombia's Constitutional Court has held that a judge must be human.

There are more on the [questions page](https://canarslandev.github.io/llms-should-not-judge/faq.html).

## Cite

> Arslan, Can. 2026. "LLMs should not judge: why AI chat models should not decide legal cases." Version 1.0.0. https://canarslandev.github.io/llms-should-not-judge/

GitHub's "Cite this repository" button gives BibTeX from [CITATION.cff](CITATION.cff).

## Corrections and arguments

If a source doesn't say what I say it does, please [tell me](https://github.com/CanArslanDev/llms-should-not-judge/issues/new/choose). The same goes for replications, most of all with other vendors' models, and for counterarguments. Longer debates fit better in [Discussions](https://github.com/CanArslanDev/llms-should-not-judge/discussions).

## Licence

Code is under the [MIT licence](LICENSE): everything in `experiments/` except the cases and results, `paper/*.py`, `paper/template.typ` and the site template. Text, cases, data, tables and figures are under [CC BY 4.0](LICENSE-CC-BY-4.0). The name ratings in `experiments/cases/names.csv` come from [Crabtree and colleagues](https://doi.org/10.1038/s41597-023-01947-0).
