---
title: "Data and code: LLM legal decision experiments | LLMs should not judge"
description: "Download the answers of three Claude models to fictional criminal and civil cases, the prompts, the analysis plan and the code, and rerun the study."
---

# Data and code

Everything behind the [article](article.html) is in the [repository on GitHub](https://github.com/CanArslanDev/llms-should-not-judge).

| What | Where |
|---|---|
| Answers from the main run (2,784 calls) | [main.jsonl](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/data/main.jsonl) |
| Answers from the pilot | [pilot.jsonl](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/data/pilot.jsonl) |
| Citations and how each was coded | [citations_main.jsonl](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/data/citations_main.jsonl) |
| Every source, with the passage relied on | [sources.csv](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/data/sources.csv) |
| What the fields mean | [data dictionary](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/data/README.md) |
| Hypotheses and tests, written before the run | [analysis plan](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/experiments/ANALYSIS_PLAN.md) |
| Fictional cases and names | [cases](https://github.com/CanArslanDev/llms-should-not-judge/tree/main/experiments/cases) |
| All results, with adjusted *p* values | [results](https://github.com/CanArslanDev/llms-should-not-judge/tree/main/experiments/results) |

## Rebuild the tables and figures

You need Python 3.13. The scripts work from the stored answers.

```
git clone https://github.com/CanArslanDev/llms-should-not-judge
cd llms-should-not-judge
pip install -r experiments/requirements.txt
make results
```

## Repeat the experiment

The [experiment guide](https://github.com/CanArslanDev/llms-should-not-judge/blob/main/experiments/README.md) has the commands. The original runs cost 26.67 US dollars with the pilot. To test a model from another vendor, replace the function `ask` in `run.py`. If you do, please [share the result](https://github.com/CanArslanDev/llms-should-not-judge/issues/new?template=replication-result.yml), whichever way it comes out.

## Licence

Text, cases, data and figures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT.

## How to cite

Arslan, Can. 2026. "LLMs should not judge: why AI chat models should not decide legal cases." Version 1.0.0. <https://canarslan.me/llms-should-not-judge/>
