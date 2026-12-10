# Provenance: US homelessness point-in-time counts

Frozen snapshot retrieved 10 December 2026 from the US Department of Housing and Urban Development (HUD). The numeric authority is the official 2007–2025 PIT Counts by State workbook; the 2025 AHAR Part 1 report supplies definitions. Source URLs, byte sizes, retrieval methods and SHA-256 digests are retained in manifest.json. The report was published in May 2026 and describes 2025 observations.

## Capture and scope

Official publication page: https://www.huduser.gov/portal/datasets/ahar/2025-ahar-part-1-pit-estimates-of-homelessness-in-the-us.html . Workbook: https://www.huduser.gov/portal/sites/default/files/xls/2007-2025-PIT-Counts-by-State.xlsb . Report: https://www.huduser.gov/portal/sites/default/files/pdf/2025-AHAR-Part-1.pdf .

Initial direct requests returned HTTP 202 security challenges with zero-length bodies. These were not treated as data. Ordinary browser navigation loaded the official page, and its normal download link supplied the workbook; the report was downloaded through the same browser session. The source-page archive is the rendered browser document HTML. No access control was bypassed, and no personal user name or email was sent in requests. Completed downloads replaced empty responses.

Only overall, sheltered-total and unsheltered counts and their state/territory/national geography are selected. Values remain integer people; source blanks, including whitespace-only cells, remain missing rather than zero. This is the first US package scoped from candidate c167, not an international ranking or population-rate comparison.

## Interpretation and comparability

PIT counts estimate people experiencing homelessness on one night, usually in the last ten days of January. They are not annual counts of everyone who ever experienced homelessness. Sheltered locations include emergency shelter, transitional housing and safe havens; unsheltered locations are places not ordinarily used for sleeping. People temporarily staying with friends or family and people in permanent housing assistance are outside this PIT definition. Six CoCs were authorised to count in February 2025.

The 2021 unsheltered count was disrupted by the pandemic. Its raw national reported overall/sheltered/unsheltered values are 380,630 / 326,126 / 54,504, but overall and unsheltered totals are not comparable with other years. Retain the raw data and suppress those two measures in comparable trend columns and charts. HUD itself omits the 2021 overall count in Exhibit 1.1 (PDF page 10). Sheltered observations remain available, but pandemic capacity and safety concerns also affected that count; see https://archives.hud.gov/news/2022/pr22-022.cfm .

The methodology appendix (printed pages 69–70; PDF pages 77–78) says 29 CoCs conducted only sheltered counts in 2025, carrying forward their 2024 unsheltered data. In 2024, 22 CoCs carried forward 2023 unsheltered counts. Augusta-Richmond County, Georgia, did not participate in 2025 and its entire 2024 PIT count was carried forward. American Samoa and the Northern Mariana Islands did not participate in 2025; their selected workbook cells are blank. Changes therefore do not represent fresh measurements in every locality. Counting methods, coverage, weather and estimation can affect comparisons; this series does not identify causes or policy effects.

## Terms and upkeep

HUD's Web Publication Procedures and Style Guide, dated 27 August 2025, Section 1.D (PDF page 1), states that HUD website materials are generally public domain and reusable, with exceptions for marked third-party material and the official emblem. Source: https://www.hud.gov/sites/documents/webpubstandards.pdf , archived here. No conflicting copyright notice was found for the statistical workbook. Package licence: US-PD, with HUD attribution. No HUD endorsement or trademark right is claimed.

Upkeep is frozen, with no scheduled refresh. A future snapshot requires fresh capture, method review, rebuild, independent checking of headline figures and the data gate before publication. Publication decision: factory-but.12.4.154 (review-after). No story or social post is published by this work.
