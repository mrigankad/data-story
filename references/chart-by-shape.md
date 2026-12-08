# Chart by data shape

The shape of the data decides the chart. The profile step names the shape; this table says which charts fit it and how to set them up.

## Shape table

| Data shape | What it looks like in the profile | Charts that fit | Chart to avoid |
|---|---|---|---|
| Time series | A date column (month or day) and one or more numbers | Line, area | Pie, a bar chart of 12 months with no reason to compare bars |
| Comparison | One text column with a few groups (up to about 20) and one number | Bar or column, dot plot, slope chart | Line, because the groups have no order |
| Relationship | Two or more number columns and no date or group | Scatter, heatmap for many pairs | Line, because the x values are not a sequence |
| Distribution | One number column | Histogram, box plot, dot plot | Pie, bar of raw values |
| Categories only | Text columns with counts or no numbers | Bar or column, pie with five or fewer slices, table | Line |

A table is always a fallback. If the story needs exact values, a table of up to ten rows is fine next to the chart. Do not add a table as the only visual.

## Time series: line or area

Use a line chart for one or a few series. Use an area chart only when the reader needs the volume under the line, and only for a single series, because stacked areas hide the lower layers.

Setup:

- x axis: the date column, in order, labelled with the month or day.
- y axis: the number, starting at zero for counts and totals. Do not start at a non-zero value to make a small change look large.
- One line per group. Limit to five lines. More than five needs a table or small multiples.
- Mark the peak or the event in the text, not with a decorative marker.

Example wording:

> Line chart of repeat orders by month. x axis is the month, y axis is the number of repeat orders starting at zero. One line for repeat orders, a lighter line for new orders.

## Comparison: bar or column

Use a bar chart when the category names are long, and a column chart when they are short. Sort the bars by value, largest first, unless the categories have a natural order.

Setup:

- Bars start at zero.
- Sort by value, or keep a fixed order such as weekdays.
- Label each bar with its value if there are fewer than ten.
- Limit to about 12 bars. Group the rest under "other" and say so in the caveats.

A dot plot works when the values are close together and the baseline would hide the differences.

A slope chart works for two time points across the same groups, such as last year and this year.

## Relationship: scatter

Use a scatter plot for two numbers that may be related. Each point is one row.

Setup:

- x axis: the input or the cause, y axis: the outcome.
- Say whether the relationship is positive, negative or none, with a number, such as the correlation, if you computed it.
- Do not claim cause from a scatter. Say "associated with" unless the design supports a cause.

Use a heatmap when there are many pairs, such as a correlation matrix or a count by two categories. Colour the cells on one scale, and say the scale in the chart section.

## Distribution: histogram or box plot

Use a histogram for one number column with many rows. Set the bin count so the shape shows, and say the bin width.

Use a box plot to compare the spread of several groups. Say what the whiskers mean in the text.

## Categories only

When the data is counts per category with no numbers beyond the count, a bar or column chart fits. A pie chart fits only five or fewer slices that add up to a whole the reader cares about.

## Naming the chart in the story

The check reads the Chart section and looks for the chart name. Use the plain name:

- "Line chart", "area chart"
- "Column chart", "bar chart"
- "Scatter plot"
- "Histogram", "box plot", "dot plot", "slope chart"
- "Heatmap"
- "Pie chart", "table"

If the chart type is named and does not fit the shape, the checker warns. A warning is not always wrong, because a bar chart of a time series can be right when the categories are months with a comparison to make. Write the reason in the Chart section.

## Colour

- Use one hue for one series. Use a second hue only for a comparison against the first.
- Keep the same colour for the same group across charts in a set.
- Do not use red and green as the only difference between two series, because readers with colour blindness cannot tell them apart. Use a dash or a marker as well.
- The chart section names the colours only when they carry meaning. Otherwise it says nothing about colour.
