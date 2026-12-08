# Story template

Use this layout for `story.md`. The checker reads the H1 for the headline and the H2 headings for the sections, so keep the names.

```markdown
# <Headline: the answer with one number from the data>

## Question

<One sentence ending in a question mark.>

## Chart

<Chart type by name, what goes on each axis, any colour or group that matters.>

## Supporting points

- <Fact with a number from the data.>
- <Fact with a number from the data.>
- <Fact with a number from the data.>

## Caveats

- <A limit of the data, in one sentence.>
- <A second limit, if there is one.>

## Method

<Source file name, row count, columns used, rows dropped or values filled, and any formula behind a derived number.>
```

## Headline wording

Write the headline as the finding, not the topic.

| Topic headline (weak) | Finding headline (strong) |
|---|---|
| Repeat orders over the year | Repeat orders peaked at 412 in June |
| Support ticket volumes | Ticket volume fell 40 percent after the form change |
| Sales by region | The north region sold 2.3 times the south in Q3 |

Rules for the headline:

- Under 15 words.
- The number appears in the data, or its derivation is in Method.
- It names the thing measured and the time or group it applies to.
- It does not start with "Analysis of", "Insights on" or "Overview of".

## Worked example

The file is `orders.sample.csv` with 12 monthly rows and four columns: month, orders, repeat_orders, new_orders.

Profile, from the checker:

- month: date, 2025-01 to 2025-12, no nulls.
- orders: integer, 320 to 690.
- repeat_orders: integer, 118 to 412.
- new_orders: integer, 202 to 289.
- Shape: time series.

Question: the file has a date column and a repeat count, so the question is about the repeat count over time.

Answer: the largest value of repeat_orders is 412, in June. The last value, December, is 287.

Story:

```markdown
# Repeat orders peaked at 412 in June, then fell to 287 by December

## Question

Did the number of repeat orders change over the year, and when?

## Chart

Line chart of repeat orders by month, one line, January to December. The y axis starts at zero so the June peak and the December level read at the same scale. New orders go on a second, lighter line for comparison.

## Supporting points

- Repeat orders rose each month from 118 in January to 176 in May, before the June jump.
- The June jump came with a similar step in new orders (278, up from 204), so the change is not only returning buyers.
- Repeat orders have fallen every month since the July value of 389, and stood at 287 in December, still above every month from January to May.

## Caveats

- Twelve monthly rows from one year cannot show whether June is a seasonal pattern or a one-off campaign. A second year would settle it.
- The file has no campaign or price column, so the cause of the June step is not in the data.
- A buyer counted as repeat in one month may not be counted the same way in another if the rule changed. The rule is not in the file.

## Method

Source: orders.sample.csv, 12 rows, one per month from 2025-01 to 2025-12. Columns used: orders, repeat_orders and new_orders. Each row satisfies orders = repeat_orders + new_orders. No rows were removed and no values were estimated.
```

Why this works:

- The headline has 412 and the number is a cell in the file.
- The chart section names the chart and both axes.
- Each supporting point has a number, and none repeats the headline.
- Caveats name limits that the profile shows: one year, no cause column, no rule for repeat.
- Method names the file, the row count and the columns, and says what was not changed.

## Bad version, and what the checker says

```markdown
# Revenue grew 73% and the team should be proud

## Question

How are things going with orders?

## Chart

A chart of the orders showing the trend.

## Supporting points

- Orders went up a lot in the summer.
- Repeat buyers matter.

## Method

We looked at the orders file and checked it.
```

The checker fails:

- The headline number 73 is not in the file.
- The question passes the format check but is too vague to answer from the columns. Only a reviewer catches that, so read the question against the profile before you write.
- The chart section does not name a chart type.
- There are two supporting points, not three.
- There is no Caveats section.

It warns that Method does not name the file or the row count.
