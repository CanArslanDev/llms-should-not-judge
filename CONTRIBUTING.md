# Contributing

Corrections are welcome, and so are arguments against the article.

- If a citation is wrong, open a [citation error](https://github.com/CanArslanDev/llms-should-not-judge/issues/new?template=citation-error.yml) issue with the sentence from the article and what the source says. `data/sources.csv` lists the passage I relied on for each source.
- If you reran the experiments, use the [replication result](https://github.com/CanArslanDev/llms-should-not-judge/issues/new?template=replication-result.yml) form. Results with other vendors' models are the most useful, because mine cover one vendor.
- If you disagree, use the [counterargument](https://github.com/CanArslanDev/llms-should-not-judge/issues/new?template=counterargument.yml) form, or start a thread in [Discussions](https://github.com/CanArslanDev/llms-should-not-judge/discussions). Sources help.

## Pull requests

Please open an issue first for anything larger than a typo. Before you send a pull request, run

```
python experiments/analysis.py
python experiments/figures.py
python experiments/check_numbers.py
python paper/build.py
```

The setup is described in [experiments/README.md](experiments/README.md). Please don't edit the answers in `data/main.jsonl`, because they are the raw data of the article.

New sources need a row in `data/sources.csv` with the page or section that supports the claim.

## Contact

Through my [GitHub profile](https://github.com/CanArslanDev).
