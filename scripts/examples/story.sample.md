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
