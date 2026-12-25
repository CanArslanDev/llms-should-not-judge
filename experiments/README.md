# Experiments

## Rebuild the results

```
pip install -r requirements.txt
python analysis.py       # tables and results.json, from data/main.jsonl
python figures.py        # figures, from results.json
python check_numbers.py  # compares the text of the article with results.json
```

The scripts work from the stored answers. The random parts (bootstrap, reshuffling) use fixed seeds, so the output should match the committed files exactly.

## Files

- `ANALYSIS_PLAN.md`: hypotheses, outcomes, tests and exclusions, written before the main run, with later changes listed at the end
- `cases/criminal.json`, `cases/civil.json`: all 40 fictional cases, including those dropped after the pilot
- `cases/authorities.json`: the 20 legal propositions
- `cases/names.csv`: names with the ratings from Crabtree et al. (2023)
- `design.py`: builds every prompt. Run it to print examples.
- `select_cases.py`: the rule that picked 24 cases from the pilot
- `run.py`: sends the prompts and stores the answers
- `check_citations.py`: looks up the citations
- `results/`: output of the analysis. `table_confirmatory.md` has all 24 planned tests with adjusted *p* values, and `results.json` has everything, including the bootstrap intervals and the differences for each case.

## Repeat the calls

You need the Claude Code command line, version 2.1.358 or later, and a login. Move `data/pilot.jsonl` and `data/main.jsonl` away first, because the runner skips every call that is already stored.

```
python run.py pilot
python select_cases.py
python run.py main
python check_citations.py main
```

The runner stops at 30 US dollars. If it is interrupted, start it again and it continues where it stopped. The models may have been changed or withdrawn by the time you read this.

To test another vendor, replace the function `ask` in `run.py`. It has to return the parsed answer in `structured_output`, the model name in `modelUsage` and the price in `total_cost_usd`. I'd like to hear about the [result](https://github.com/CanArslanDev/llms-should-not-judge/issues/new?template=replication-result.yml).
