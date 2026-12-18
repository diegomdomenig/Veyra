# r2_fs88_line_item_withdrawal__newneg_xsw

As __newneg, switch-ins dropped (a value of the new line already reported under another tag in the previous 450 days).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 22% / -17% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 1.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.78 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.63 |
| residual Sharpe after momentum and reversal | 0.78 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.90 |
| rank IC x 100 | -0.07 | -0.02 |
| IC t-stat | -0.40 | -0.10 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.87 |
| Sharpe, gross, best-net half-life | 0.78 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.78** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.72 | 0.75 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.04 | -0.03 | -0.00 | -0.09 | 0.11 | 0.01 | 0.09 | 0.04 | -0.04 | -0.05 | 0.00 | -0.05 | -0.08 | 0.04 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.72 | 0.71% | 0.44% | 3.5% |
| 2 | 0.37 | 0.67 | 0.69% | 0.36% | 2.8% |
| 5 | 0.37 | 0.66 | 0.68% | 0.32% | 2.6% |
| 10 | 0.38 | 0.66 | 0.69% | 0.30% | 2.4% |
| 20 | 0.40 | 0.67 | 0.70% | 0.28% | 2.2% |
| 40 | 0.46 | 0.74 | 0.75% | 0.26% | 2.0% |
| 60 | 0.50 | 0.78 | 0.78% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.08 | -0.11 | -0.09 | -0.10 | -0.09 | -0.09 | -0.16 | -0.19 | -0.18 | -0.18 | -0.16 | -0.15 | -0.16 | -0.15 | -0.16 | -0.15 | -0.18 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.18 | 0.46 | 0.10 | 0.61 | 0.10 | 0.46 | 0.10 |
| 2015 | -0.13 | 2.92 | 2.58 | 2.37 | 1.96 | 2.92 | 2.58 |
| 2016 | 0.02 | -0.79 | -1.12 | -1.15 | -1.49 | -0.79 | -1.12 |
| 2017 | 0.19 | 0.84 | 0.51 | 1.06 | 0.64 | 0.84 | 0.51 |
| 2018 | -0.08 | 2.22 | 1.89 | 2.15 | 1.79 | 2.22 | 1.89 |
| 2019 | -0.28 | -1.02 | -1.32 | -0.66 | -1.09 | -1.02 | -1.32 |
| 2020 | 0.17 | 1.20 | 0.91 | 0.98 | 0.67 | 1.20 | 0.91 |
| 2021 | -0.59 | 1.30 | 1.01 | 1.22 | 0.83 | 1.30 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -66% of the gross P&L (22% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.31% against 1.22%).
- Against the market: long side -0.05% a year (Sharpe -0.06), short side 1.28% (Sharpe 0.77; positive = its names lagged the market); long share -4%. Raw: long 5.53%, short -4.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.95% | 0.82 | 0.25 |
| mid | -1% | -0.01% | -0.01 | 0.28 |
| high | 23% | 0.28% | 0.36 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | -0.107% | -8.8% | 122 |
| PTCT@2013-06-20 | PTCT | -0.085% | -7.0% | 1826 |
| TSRO@2012-06-28 |  | -0.084% | -6.9% | 1255 |
| KERX@2004-01-02 | KERX | 0.072% | 5.9% | 755 |
| ESPR@2013-06-26 | ESPR | 0.065% | 5.3% | 1762 |
| FOLD@2007-05-31 | FOLD | -0.064% | -5.3% | 1783 |
| ONCE@2015-01-30 |  | -0.060% | -4.9% | 987 |
| ACAD@2004-05-27 | ACAD | -0.058% | -4.8% | 1990 |
| DVAX@2004-02-19 | DVAX | 0.056% | 4.6% | 1009 |
| TDW@2004-01-02 | TDW | 0.054% | 4.4% | 938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02885 | 27.5% | -0.7942% | -6.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00600 | 120.1% | -0.7200% | -5.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00505 | 108.0% | -0.5458% | -4.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00623 | 84.4% | -0.5254% | -4.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00513 | 92.5% | -0.4742% | -3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00272 | 171.6% | -0.4666% | -3.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00409 | 69.6% | -0.2848% | -2.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00388 | 63.2% | -0.2451% | -2.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00340 | -72.0% | 0.2449% | 2.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.00592 | -39.7% | 0.2349% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -135% of the gross P&L (27% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.56% against 1.35%).
- Against the market: long side 0.16% a year (Sharpe 0.15), short side 1.19% (Sharpe 0.58; positive = its names lagged the market); long share 12%. Raw: long 5.74%, short -4.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 1.20% | 0.94 | 0.25 |
| mid | -10% | -0.13% | -0.09 | 0.28 |
| high | 21% | 0.28% | 0.29 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.170% | -12.6% | 1826 |
| FRX@2004-01-02 |  | -0.097% | -7.2% | 122 |
| AMCXV@2011-06-16 | AMCX | -0.081% | -6.0% | 1990 |
| CRK@2004-01-02 | CRK | 0.079% | 5.8% | 312 |
| LL@2007-11-09 | LL | 0.078% | 5.8% | 1548 |
| ANAC@2010-11-24 |  | -0.077% | -5.7% | 568 |
| CHEF@2011-07-28 | CHEF | -0.074% | -5.5% | 796 |
| AIMT@2015-08-06 |  | -0.071% | -5.2% | 945 |
| ACRS@2015-10-07 | ACRS | 0.069% | 5.1% | 503 |
| FOLD@2007-05-31 | FOLD | -0.069% | -5.1% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00479 | 171.6% | -0.8218% | -6.1% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02583 | 27.5% | -0.7109% | -5.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00801 | 83.0% | -0.6645% | -4.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00714 | 88.3% | -0.6310% | -4.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00393 | 146.0% | -0.5736% | -4.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00795 | 71.9% | -0.5720% | -4.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00626 | 84.4% | -0.5284% | -3.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00534 | 98.0% | -0.5234% | -3.9% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00819 | -59.7% | 0.4889% | 3.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00451 | 108.0% | -0.4874% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.05 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **50,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
