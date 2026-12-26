About 750,000 people in the US were homeless on one night in 2025, more than a third of them unsheltered, after a record count in 2024. HUD estimates of people experiencing homelessness on a single night, typically in January, from 2007 through 2025. The data cover states, the District of Columbia, reporting territories and the published national total. They measure a point-in-time snapshot—not everyone who experienced homelessness during a year.

## What stands out

HUD's 2025 estimate was about 750,000 people, including about 270,000 in unsheltered locations—roughly 36% of the total. The reported total was about 3.3% below 2024. That change compares published snapshots: some 2025 local values were carried forward from 2024, so it is not a new count everywhere.

## Stories from this data

- [Why does California have so many homeless people?](https://datahub.io/blog/homelessness-lost-ground): Drugs, say some. Sunshine, say others. But West Virginia's drug problem is far deadlier, Florida has plenty of sun, and neither has anything like California's problem.

## Data

- [Geography-by-year CSV](https://datahub.io/core/us-homelessness/_r/-/data/geography-year.csv): 1,070 rows preserving reported overall, sheltered and unsheltered counts, alongside trend-eligible columns and comparability flags.
- [National trend CSV](https://datahub.io/core/us-homelessness/_r/-/data/national-trend.csv): 19 annual observations, with overall and unsheltered values deliberately empty in 2021. Sheltered values remain available.
- [Latest state shares CSV](https://datahub.io/core/us-homelessness/_r/-/data/latest-state-shares.csv): 2025 unsheltered shares for the 50 states and DC. The chart displays the 15 highest shares; the file contains all 51 jurisdictions.

Counts are people, not households. `unsheltered_share_percent` is 100 times the unsheltered count divided by the overall PIT count. It is not a rate per resident of a state. The national row overlaps with state and territory rows; do not sum it with them.

## Coverage and comparability

**2021 is not a comparable total.** Pandemic disruptions left the unsheltered count incomplete. The workbook's national reported values are 380,630 overall, 326,126 sheltered and 54,504 unsheltered. We preserve those raw values, but leave the comparable overall and unsheltered columns empty for every 2021 geography. The national chart uses separate line segments on either side of 2021 so it cannot connect across the gap. Sheltered observations remain available, but pandemic shelter capacity and safety concerns also affected that count; see [HUD’s 2021 release](https://archives.hud.gov/news/2022/pr22-022.cfm). A false `overall_unsheltered_comparable` flag also identifies missing source counts. A true flag means eligible for this package's trend display; it does not promise identical methods across years.

**2025 includes carried-forward local values.** HUD reports that 29 Continuums of Care conducted sheltered-only counts and used their 2024 unsheltered counts. Augusta-Richmond County, Georgia did not conduct a 2025 PIT count, and both its sheltered and unsheltered counts were carried forward from 2024. Six CoCs were authorised to count in February. These are the official published values; this package does not replace them with estimates. See the [2025 report](https://www.huduser.gov/portal/sites/default/files/pdf/2025-AHAR-Part-1.pdf), printed pages 69–70, PDF pages 77–78.

The main data retain Guam, Puerto Rico, the Virgin Islands and the Northern Mariana Islands. American Samoa appears in the source only from 2020 onward; those rows have missing counts. Northern Mariana Islands counts are also missing in 2007–2016 and 2023–2025. Both American Samoa and the Northern Mariana Islands did not participate in 2025. Missing source cells stay empty, not zero. National totals equal the sum of available reported state, district and territory counts; this identity does not fill the missing jurisdictions.

PIT counts include people in emergency shelters, transitional housing and safe havens, and people sleeping in places not intended for habitation, such as vehicles or outside. They exclude people staying with family or friends, other forms of housing instability, and residents of permanent housing programmes such as permanent supportive housing or rapid rehousing. Weather, local methods and counting capacity affect measurement; unsheltered homelessness can be undercounted. These definitions are narrower than some other national or international measures, so this package makes no cross-country comparison.

## Source and licence

Source: US Department of Housing and Urban Development, [2025 AHAR Part 1 source page](https://www.huduser.gov/portal/datasets/ahar/2025-ahar-part-1-pit-estimates-of-homelessness-in-the-us.html), [2007–2025 PIT Counts by State workbook](https://www.huduser.gov/portal/sites/default/files/xls/2007-2025-PIT-Counts-by-State.xlsb) and [2025 AHAR Part 1 report](https://www.huduser.gov/portal/sites/default/files/pdf/2025-AHAR-Part-1.pdf). Definitions and limitations come from the report's introduction and methodology appendix.

HUD's [Web Publication Standards](https://www.hud.gov/sites/documents/webpubstandards.pdf), section 1D, identify federal government information as public domain. This package records the source data as `US-PD`. Please attribute HUD when reusing the estimates; DataHub added the tabular structure, trend exclusions and share calculations.

This is a **frozen snapshot** retrieved on December 10, 2026, covering PIT reporting years through 2025. It is not refreshed automatically. The archived workbook, report, terms, checksums and provenance are retained in the [GitHub repository](https://github.com/datasets/us-homelessness).

## Reproduce

The offline build requires Python 3 and the pinned binary-workbook reader:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
node scripts/validate-datapackage.mjs .
node scripts/dataset-check.mjs . --new
```

The build checks source hashes and a separately pinned workbook checksum, discovers each year's columns by header name, reads geography names from the workbook lookup, preserves expected missing cells, and checks unique keys and full geography coverage. Every available overall count must equal sheltered plus unsheltered; every national count must equal the sum of available geography counts. Literal national anchors cover the first year, the disrupted 2021 year, and the final two years. No source count is interpolated or independently imputed.
