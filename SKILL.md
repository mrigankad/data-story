---
name: data-story
description: |
  Turns a CSV into a one-page data story: one question, the answer as a headline with the number, one chart chosen by the shape of the data, three supporting points, caveats and the method.
  Profiles the CSV with a dependency-free script (types, nulls, min and max) and lints the story before it is shared.
  Use when someone says "data story", "what does this CSV say", "one-page analysis", "summarise this data", "findings from this file" or hands over a CSV and asks for the takeaway.
metadata:
  version: "1.0.0"
---

# Data story

## Why it exists
A CSV rarely answers anything on its own. Most analyses that reach a reader fail in one of four places: the question is vague, so the answer wanders; the headline has no number, so nobody can check it; the chart does not fit the data, so the shape is hidden; or the caveats are missing, so the reader trusts a result the data cannot support. A one-page story with one question, one number in the headline, one chart and a caveats section is short enough to read and hard to misread.

Three things make the story hold up:
- **A headline with a number from the data.** The number can be found in the file, so the reader can check it.
- **A chart chosen by data shape.** A date column means a line or area chart. Two numbers with no date mean a scatter. The shape decides the chart, not taste.
- **Caveats and method written down.** The story names the file, the row count and the limits, so the next person can redo the work.

## Working rules
- One question per story. If the data supports three questions, write three stories.
- Profile the CSV before writing anything. Know the types, the nulls and the ranges first.
- The headline states the answer and carries one number that appears in the data. Derived numbers are allowed only with the calculation shown in Method.
- Say what the data cannot show. A caveat is a limit of the data, not a disclaimer.
- Keep the story to one page, about 400 words. Do not add a second chart.
- Plain words. No em or en dashes, and no filler praise or jargon.

## How to work
1. **Read the CSV's shape.** Run `python -I scripts/check_story.py data.csv --profile-only`. Note each column's type, nulls, min and max. Note the data shape the script reports.
2. **Pick one question.** Write it as a single sentence ending in a question mark. Use the column names in the question, so the reader knows what is being asked.
3. **Find the answer.** Compute it from the file with a short script or a spreadsheet, not from memory. Note the exact row or cell that gives the number you will use in the headline.
4. **Write the headline.** Put the answer and its number in one line, under 15 words. Use `references/story-template.md` for wording.
5. **Choose the chart.** Use the shape table in `references/chart-by-shape.md`. Name the chart type in the Chart section, and say what goes on each axis.
6. **Write three supporting points.** Each one is a fact from the data that supports the headline. Give the number in each point.
7. **Write the caveats and method.** Use `references/caveats-and-method.md` for the checklist. Name the file, the row count and any rows you dropped.
8. **Check and fix.** Save the story as `story.md` and run `python -I scripts/check_story.py data.csv story.md`. Fix every FAIL. Decide each WARN. Run again until there are no FAILs and the score is at least 90.
9. **Read the headline alone.** Check the headline still makes sense without the rest of the page, and that its number is the one in the data.

## Output spec
- `story.md` with these parts in order: a level 1 headline, then H2 sections named Question, Chart, Supporting points, Caveats and Method.
- The headline is one line, under 15 words, and contains one number that appears in the CSV.
- Question is one sentence ending in a question mark.
- Chart names one chart type from this list: line, area, column, bar, scatter, histogram, heatmap, box plot, dot plot, slope chart, pie, table. It also says what each axis shows.
- Supporting points is a bullet list with exactly three bullets.
- Caveats is a bullet list with at least one bullet.
- Method names the CSV file and the row count, and the columns used.
- Under 400 words.
- Checker output: a score out of 100, with each WARN kept and one sentence on why.

## 1. One question, written as a sentence
Before: "Orders analysis."
After: "Did the number of repeat orders change over the year, and when?"

## 2. The headline is the answer
Before: "Repeat order trends across the year."
After: "Repeat orders peaked at 412 in June, then fell to 287 by December."

## 3. The headline number is in the file
Before: "Revenue grew 73 percent." (73 is nowhere in the CSV.)
After: "Repeat orders peaked at 412 in June." (412 is a cell in the repeat_orders column.)

## 4. Derived numbers show their working
A number computed from the data, such as a share or a growth rate, is fine. Write the formula in Method, with the rows it uses. Without `--allow-derived` the checker fails a headline number it cannot find. With the flag it warns, and Method is where the reader checks the number.

Before: "Repeat share is 51 percent."
After: "Repeat share is 51 percent: 3,104 repeat orders out of 6,075 in total, from the repeat_orders and orders columns."

## 5. Chart from the data shape
A date column means a time series, and a line chart fits. Two numbers with no date mean a relationship, and a scatter fits. The table of shapes is in `references/chart-by-shape.md`.

## 6. Name the chart type
Before: "A chart of the orders over time."
After: "Line chart of repeat orders by month, one line per channel, y axis starting at zero."

## 7. Say what each axis shows
The chart section gives the x axis, the y axis and any colour. A reader should be able to draw the chart from the words alone.

## 8. Exactly three supporting points
Three points is the limit for one page. Each point is a fact from the data with its number. If you have a fourth, it either supports the headline better than one of the three or it goes away.

Before: four bullets, one of them a general remark about the market.
After: three bullets, each with a number from the file.

## 9. Supporting points give numbers
Before: "Repeat orders went up in the spring."
After: "Repeat orders rose each month from 118 in January to 176 in May."

## 10. Supporting points do not repeat the headline
The headline says the peak. A supporting point adds something the headline does not: a comparison, a second column, or a pattern before or after the peak.

Before: "Repeat orders peaked at 412 in June." as the first supporting point.
After: "The June jump came with a similar step in new orders (278, up from 204)."

## 11. Caveats name a limit of the data
Before: "Data may not be perfect."
After: "Twelve monthly rows from one year cannot show whether the June peak is seasonal."

## 12. Caveats come from the profile
Look at the nulls, the range and the number of rows in the profile. A column with 30 percent nulls, a range that stops in mid-year, or a single year of data is a caveat, and it goes in the list.

Before: "The data may be incomplete."
After: "The month column runs 2025-01 to 2025-12, so the story covers one year; a second year would show whether June repeats."

## 13. Method names the file and the row count
A reader must be able to find the same file and count the same rows. Write the file name and the number of rows, plus the columns used.

Before: "We looked at the orders file."
After: "Source: orders.csv, 12 rows, one per month from 2025-01 to 2025-12. Columns used: orders, repeat_orders, new_orders."

## 14. Say what was dropped
If you removed rows, say how many and why. If you filled values, say so. If you kept everything, say "No rows were removed."

Before: silence about dropped rows.
After: "Two rows with repeat_orders above orders were excluded, leaving 10 rows."

## 15. Dates and ranges are explicit
Write the first and last date in the data, not "recently" or "this year". The profile gives both.

Before: "Sales rose recently."
After: "Sales rose from 2025-01 to 2025-06."

## 16. Plain words, short sentences
A one-page story is read in two minutes. Cut adverbs, cut hedges and keep one idea per sentence.

Before: "It seems that repeat orders may have possibly risen quite a lot in the spring."
After: "Repeat orders rose each month from January to May."

## 17. One chart, one page
A second chart means a second story. If the reader needs a comparison, put it in a supporting point with the number, not in an extra image.

Before: a second chart of new orders beside the first.
After: a supporting point: "New orders stayed between 202 and 289 all year."

## 18. Keep the script next to the story
The profile and the check run from the same script, so a later reader can rerun the check on the same file and get the same score.

## When not to act
- The CSV has fewer than five rows. A story from five rows is a list of values. Say that and offer the values in a table.
- The CSV holds personal data about named people, such as health or financial records, and the user has not said the data may be shared. Ask before writing the story.
- The user wants a dashboard or a live chart. This skill writes a static one-page story.
- The question cannot be answered from the columns in the file. Say which column is missing and stop rather than guessing a proxy.

## What to return
- The path to `story.md`, and the path to the CSV it was built from.
- The checker score, for example "Score: 100/100", and each WARN kept with one sentence on why.
- The headline and the number in it, with the column it came from.
- The data shape and the chart type named.

## References
- `references/chart-by-shape.md`: which chart fits which data shape, with the axis and colour choices for each.
- `references/story-template.md`: the layout, headline wording, and a worked example from the sample CSV.
- `references/caveats-and-method.md`: how to find caveats in a profile, and how to write a method section a reader can redo.
- `scripts/check_story.py`: dependency-free profiler and linter. Run `python -I scripts/check_story.py data.csv story.md`, or `--profile-only` for the CSV alone. Samples are in `scripts/examples/`.
