The March 2025 benchmark cut 861,000 jobs from the US payroll count, the biggest downward revision since 2009, after a cut of 598,000 the year before. Every year the Bureau of Labor Statistics re-anchors the monthly jobs report's estimate of total employment to near-complete counts from unemployment-insurance tax records; this dataset has the size of that correction for every March since 1979, and the preliminary estimate BLS announces in August or September, since 2000.

## What stands out

- **Two big cuts in a row.** The benchmark lowered March employment by 598,000 in 2024 and 861,000 in 2025, 1.5 million together. Only 2009 (902,000) was a bigger cut than 2025. These figures are not seasonally adjusted; news reports gave the [seasonally adjusted cut for 2025, 898,000](https://www.bls.gov/ces/publications/benchmark/ces-benchmark-revision-2025.pdf).
- **A typical revision is about 280,000 either way.** Since 1979 the average size of the final revision, up or down, is 280,000 jobs; 28 of the 47 revisions were down. The biggest upward revisions were 2006 (752,000) and 1994 (747,000).
- **The late-summer preview is close.** Since 2000 the preliminary revision has been within 220,000 of the final one; in 2025 it was 911,000 against 861,000 final.

## Data

`data/benchmark-revisions.csv`: one row per benchmark year since 1979 with the final revision in thousands and percent, the preliminary revision (from 2000), the difference (final minus preliminary, as BLS gives it), and a short note where BLS reconstructed series or changed scope that year.

## Caveats

- **A March level, not a year of jobs.** The revision is the difference in the level of employment in March; BLS spreads it back over the previous months when it publishes the benchmark each February.
- **Revisions are net of scope changes.** BLS removes the effect of changes in what the survey covers; the notes list the years with reconstructions, and for 2015, 2017 and 2019 the revision against the originally published level was slightly different.
- **Percent under 0.05% is blank.** Where BLS shows "less than 0.05 percent" the percent column is blank and flagged; the thousands column always has the number.

- **The newest preliminary figure isn't here.** BLS adds a year to this table only once the final revision is out. Its [August 2026 preliminary estimate](https://www.bls.gov/news.release/archives/prebmk_08282026.htm) for March 2026 will appear here with the final figure, due in February 2027.

## Source and licence

US Bureau of Labor Statistics, [CES Technical Note](https://www.bls.gov/web/empsit/cestn.htm), Table 5: CES total nonfarm preliminary and final benchmark revisions, retrieved 18 December 2026; the page is archived in `archive/`.

Public domain. BLS [copyright information](https://www.bls.gov/opub/copyright-information.htm): "everything that we publish ... is in the public domain ... although we do ask that you cite the Bureau of Labor Statistics as the source." Credit: "Source: US Bureau of Labor Statistics, Current Employment Statistics."

Changes made here: the HTML table turned into CSV, BLS's "less than 0.05 percent" marker turned into a flag, the difference recomputed as final minus preliminary, and the footnotes shortened into a note column.

## Upkeep

Living, updated annually. BLS publishes each final benchmark in February; a GitHub Action (`.github/workflows/update.yml`) runs on the 10th of each month, re-downloads the table, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
