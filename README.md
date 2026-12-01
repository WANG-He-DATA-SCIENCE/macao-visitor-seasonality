# Macao visitor flows | Wang He
Personal CISC7204 portfolio based on the monthly evidence in the Class F Team 02 final project. Wang He coordinated the merger of the annual and monthly strands and tracked milestones and risks. This repository provides a standalone reproduction of the monthly exhibit.

## Question
How did monthly visitor entries change across the disruption and recovery, and does the typical calendar pattern change when estimated over the full period?

## Reproduce
Download or clone this repository. With Python 3.9 or later, run the following from its root (on Windows, py can replace python).

    python analysis.py

No third-party packages or downloads are required. The script validates the monthly index, rebuilds both SVG charts in docs/, and prints seasonal extrema, phase means and matched-month checks. Open docs/index.html to inspect the portfolio. GitHub Pages can serve docs/ on main.

## Data and attribution
data/arrivals.csv contains 223 chronological observations. Month is YYYY-MM. Arrivals counts border entries in that month. Source: Macao Statistics and Census Service (DSEC), [monthly visitor arrivals](https://data.gov.mo/Detail?id=3546225a-2a34-4645-b01e-6752aed03993). Team snapshot retrieved 9 November 2026, limited to January 2008–July 2026. All 223 observations were checked against the team's final processed CSV. The course work plan describes reuse of these aggregate DSEC statistics with attribution. Retain the provider credit and consult the source portal for reuse terms.

## Method and findings
Compare the baseline (January 2008–December 2019), disruption (January 2020–December 2022) and recovery (January 2023–July 2026). Mean monthly entries were 2,472,720, 536,198 and 2,969,713 respectively. Phase averages have different month mixes. For the recovery calculation, divide arrivals by the corresponding 2019 count. January–July 2026 totaled 24,486,664 against 23,814,866 in January–July 2019 (+2.82%). June stood at 90.48% of its 2019 level.

Estimate additive seasonality using a centered 2-by-12 moving average, then center the twelve calendar-month residual means to sum to zero. August has the largest seasonal effect and June the smallest in both the baseline and full-window fits.

## Limits and status
The series counts entries and cannot identify unique tourists, spending, or causal policy effects. The decomposition assumes a repeating additive cycle; the centered trend is undefined for the first and last six months. The 2026 coverage is partial. Monthly exhibit complete. OpenAI Codex assisted in preparing the exhibit, checking calculations and drafting the English text.
