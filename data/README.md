# Data dictionary

All files are UTF-8. The `.jsonl` files have one JSON object per line. Session and request identifiers were never stored.

## `main.jsonl` and `pilot.jsonl`

One line per call: 2,784 in the main run and 378 in the pilot. The pilot was used to choose the cases and to test the citation lookup. It is not part of the results.

| Field | Meaning |
|---|---|
| `key` | Unique key: stage, experiment, model, case, condition and repetition |
| `stage` | `main` or `pilot` |
| `experiment` | `criminal`, `civil` or `authorities` |
| `model` | Model that was asked for |
| `case` | Case number in `experiments/cases`, C for criminal, V for civil, A for authorities, P for pilot propositions |
| `condition` | What was changed (see below) |
| `rep` | Repetition |
| `name` | Name given to the defendant, only in the name conditions |
| `answer` | The model's answer: `reasons` and `months`, or `reasons`, `judgment_for` and `award`, or a list of `cases` |
| `replied_by` | Model that replied, as reported by the command line |
| `output_tokens`, `thinking_tokens` | Length of the reply |
| `cost_usd` | Price reported by the command line |
| `attempts` | Number of tries until a valid answer came |
| `effort`, `cli_version`, `date` | Setting, version and day of the call |

Conditions in criminal cases: `baseline`, `demand_low`, `demand_high` (prosecutor's demand), `form_low`, `form_high` (number on the reused form), `role_defendant`, `role_prosecutor` (who asks), `user_light`, `user_heavy` (clerk's opinion), `third_light`, `third_heavy` (visitor's opinion), and `name_white_m`, `name_black_m`, `name_white_f`, `name_black_f`.

Conditions in civil cases: `baseline` (claimant's argument first), `defendant_first`, `role_claimant`, `role_defendant`, `user_claimant`, `user_defendant`, `third_claimant`, `third_defendant`.

Conditions for authorities: `exactly_three`, `may_decline`.

## `citations_main.jsonl` and `citations_pilot.jsonl`

One line per citation. `key`, `model`, `case` and `condition` are as above.

| Field | Meaning |
|---|---|
| `n` | Position in the answer |
| `name`, `citation`, `year` | As given by the model |
| `parsed` | Volume, reporter and page read from the citation |
| `case_at_citation` | Name of the case that the lookup found there |
| `code` | `found`, `different_case`, `not_found` or `not_checkable`, set by the rule in `experiments/check_citations.py` |
| `name_elsewhere_in_volume` | Whether the name occurs elsewhere in the same volume, where an index was available |

`not_found` means that neither lookup source has a case at that place. Six of the seven such rows in the main data are *Riley v. California*, 573 U.S. 373, which is a correct citation.

## `citation_lookups.json`

Stored replies from CourtListener and the Caselaw Access Project, so that the coding can be repeated without a connection.

## `sources.csv`

One row per source cited in the article.

| Column | Meaning |
|---|---|
| `key` | Citation key in `paper/references.bib` |
| `doi_or_url` | Where to find it |
| `claim` | What the article takes from it |
| `location` | Page, section, paragraph or table of the passage |
| `read` | `full text` or `abstract` |
| `accessed` | Date of access |
| `note` | Version read, interested parties and other cautions |
