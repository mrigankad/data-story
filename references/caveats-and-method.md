# Caveats and method

## Finding caveats in the profile

The profile step prints what the file contains. Caveats come from reading that output against the question. Walk the list below for each column and the file as a whole, and write one caveat for each that changes how the headline should be read.

| Profile signal | Caveat to consider |
|---|---|
| Nulls above 5 percent in a column the story uses | How many rows are missing, and whether the missing rows differ from the rest |
| Date range shorter than a full cycle | A year of data may not show seasonality; a single quarter may show a one-off |
| Date range ends before the question's period | The data stops early; say the last date |
| Few distinct values in a group column | A small number of groups limits what can be compared |
| Min or max far from the rest | An outlier may drive the headline; check it and say so |
| Ragged rows warning | Rows were malformed; say how many were dropped |
| Duplicate column names | Ambiguous columns; say which one the story used |
| A number that is a count, not a rate | Counts grow with volume; a rate may tell a different story |
| No column for the cause the reader will ask about | The data cannot show the cause; say so |

Limit the list to three or four caveats. Each is one sentence. A caveat that does not change the reading of the headline does not belong.

## Good and weak caveats

Weak: "The data may have errors."

Strong: "Two rows in May have repeat_orders greater than orders, so one of the two columns is wrong for those rows; the story uses them as recorded."

Weak: "More data would help."

Strong: "Twelve monthly rows from one year cannot show whether the June peak repeats each year."

Weak: "Results may vary."

Strong: "The file counts a repeat buyer by the rule in the source system. The rule is not in the file, so a change to it would move the numbers."

## What the method section must say

A reader should be able to take the same file, run the same steps and reach the same headline. The method section gives:

1. The file name, exactly as it was saved.
2. The row count, after any rows were removed.
3. The columns used, by name.
4. Any row removed, with the reason and the count.
5. Any value filled or estimated, with the method.
6. The formula for each derived number in the headline or the supporting points.
7. The tool used to compute it, when it matters. A spreadsheet formula or a one-line script is enough.

Example:

```text
Source: orders.csv, 12 rows, one per month from 2025-01 to 2025-12. Columns used: orders, repeat_orders. Share of repeat orders is repeat_orders divided by orders for each month. Two rows with repeat_orders above orders were excluded, leaving 10 rows. Computed with a spreadsheet formula on the same file.
```

## Derived numbers

A derived number is a value that is not a cell in the file: a share, a growth rate, an average, a difference. Derived numbers are allowed in the headline when:

- The formula is written in Method.
- The inputs are named.
- The reader can recompute it from the file.

The checker warns on a headline number it cannot find. Use `--allow-derived` only when the Method section gives the formula, and keep the headline number checkable.

For a growth rate, show both values and the formula:

```text
Growth is (287 - 412) divided by 412, which is minus 30.3 percent, from the June value to the December value.
```

## Rows you drop

Dropping rows is a choice, so it is written down. Say:

- How many rows were dropped.
- The rule used to drop them.
- The effect on the headline, if any. A headline that changes after a drop is a finding for the caveats section.

Do not drop an outlier to make the headline cleaner. Keep it, and say it is there.

## Rounding

Round the headline number to the precision the reader needs. Use the same precision in the supporting points. A headline that says 412 and a point that says 411.8 invite a question. If the data has integers, round to integers.

## Checking the method

Before you call the story done, ask: if a colleague reads only Method, can they open the file and get the same headline? If the answer is no, add what is missing.
