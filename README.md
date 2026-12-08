<p align="center"><img src="assets/logo.png" width="88" alt="data-story logo"></p>
<h1 align="center">data-story</h1>
<p align="center">Turns a CSV into a one-page data story: a question, the answer with its number, one chart, caveats.</p>
<p align="center"><a href="https://github.com/mrigankad/data-story/releases"><img src="https://img.shields.io/github/v/release/mrigankad/data-story?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="data-story"></p>
## What it does
Turns a CSV into a one-page data story: one question, the answer as a headline with the number, one chart chosen by the shape of the data, three supporting points, caveats and the method. Profiles the CSV with a dependency-free script (types, nulls, min and max) and lints the story before it is shared. Use when someone says "data story", "what does this CSV say", "one-page analysis", "summarise this data", "findings from this file" or hands over a CSV and asks for the takeaway.

## How it works
1. **Read the CSV's shape.** Run `python -I scripts/check_story.py data.csv --profile-only`. Note each column's type, nulls, min and max. Note the data shape the script reports.
2. **Pick one question.** Write it as a single sentence ending in a question mark. Use the column names in the question, so the reader knows what is being asked.
3. **Find the answer.** Compute it from the file with a short script or a spreadsheet, not from memory. Note the exact row or cell that gives the number you will use in the headline.
4. **Write the headline.** Put the answer and its number in one line, under 15 words. Use `references/story-template.md` for wording.
5. **Choose the chart.** Use the shape table in `references/chart-by-shape.md`. Name the chart type in the Chart section, and say what goes on each axis.
6. **Write three supporting points.** Each one is a fact from the data that supports the headline. Give the number in each point.
7. **Write the caveats and method.** Use `references/caveats-and-method.md` for the checklist. Name the file, the row count and any rows you dropped.
8. **Check and fix.** Save the story as `story.md` and run `python -I scripts/check_story.py data.csv story.md`. Fix every FAIL. Decide each WARN. Run again until there are no FAILs and the score is at least 90.
9. **Read the headline alone.** Check the headline still makes sense without the rest of the page, and that its number is the one in the data.

## Install
```sh
git clone https://github.com/mrigankad/data-story ~/.claude/skills/data-story
```
Restart Claude Code, then ask for it by name or run `/data-story`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_story.py scripts/examples/orders.sample.csv
```

## The rules (18)
| # | Rule |
|---|---|
| 1 | One question, written as a sentence |
| 2 | The headline is the answer |
| 3 | The headline number is in the file |
| 4 | Derived numbers show their working |
| 5 | Chart from the data shape |
| 6 | Name the chart type |
| 7 | Say what each axis shows |
| 8 | Exactly three supporting points |
| 9 | Supporting points give numbers |
| 10 | Supporting points do not repeat the headline |
| 11 | Caveats name a limit of the data |
| 12 | Caveats come from the profile |
| 13 | Method names the file and the row count |
| 14 | Say what was dropped |
| 15 | Dates and ranges are explicit |
| 16 | Plain words, short sentences |
| 17 | One chart, one page |
| 18 | Keep the script next to the story |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/caveats-and-method.md` | caveats and method |
| `references/chart-by-shape.md` | chart by shape |
| `references/story-template.md` | story template |
| `scripts/check_story.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
