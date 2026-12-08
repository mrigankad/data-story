# Contributing

## Changing a check
1. Edit the check in `scripts/check_story.py`. Keep each check to one status per item: OK, WARN or FAIL.
2. Update the matching rule in `SKILL.md` and the layout in `references/story-template.md`.
3. If you change the shape rules, update the table in `references/chart-by-shape.md` to match `EXPECTED_CHARTS`.
4. Run the checker on both samples. The sample must still score 100 and the bad one must still fail.

## Adding a chart name
Add it to `CHART_PATTERNS` and to the sets in `EXPECTED_CHARTS` for each shape it fits. The first chart name that appears in the Chart section wins.

## Testing
```sh
python -I scripts/check_story.py scripts/examples/orders.sample.csv scripts/examples/story.sample.md
python -I scripts/check_story.py scripts/examples/orders.sample.csv scripts/examples/story.bad.md
python -I scripts/check_story.py scripts/examples/orders.sample.csv --profile-only
```

## Style
Plain words. No em or en dashes in skill text, examples or the checker's messages. Examples are invented and name no company or person.
