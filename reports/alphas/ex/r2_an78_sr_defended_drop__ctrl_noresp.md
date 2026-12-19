# r2_an78_sr_defended_drop__ctrl_noresp

Control: covered shocks (NB[d-1] >= 3) with no analyst item in d .. d+2 at +1, against every other universe name at 0.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.04 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.07 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3087% / 24% / 474% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.07 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.00 | 0.02 |
| residual Sharpe after momentum and reversal | -0.04 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.08 |
| rank IC x 100 | -0.19 | -0.12 |
| IC t-stat | -1.30 | -0.91 |
| P&L t-stat, gross, unsmoothed | 0.00 | 0.07 |
| Sharpe, gross, best-net half-life | -0.02 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.36 |
| best-net half-life | 40 | 40 |
| style R² | 0.30 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.04 | **-0.04** | -0.09 | 0.11 | 0.08 |
| unsmoothed (h0) | 0.00 | -0.20 | -0.05 | 0.18 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.19 | -0.21 | 0.09 | -0.09 | 0.13 | -0.41 | -0.10 | -0.09 | -0.04 | 0.13 | 0.24 | 0.24 | 0.29 | -0.07 | 0.30 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.00 | -2.04% | 1.80% | 14.3% |
| 2 | -0.67 | 0.03 | -1.50% | 1.32% | 10.5% |
| 5 | -0.57 | 0.04 | -1.20% | 1.04% | 8.2% |
| 10 | -0.55 | -0.00 | -1.04% | 0.79% | 6.3% |
| 20 | -0.47 | 0.01 | -0.82% | 0.59% | 4.7% |
| 40 | -0.45 | -0.02 | -0.73% | 0.45% | 3.6% |
| 60 | -0.47 | -0.07 | -0.75% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.23 | -0.20 | -0.22 | -0.18 | -0.20 | -0.24 | -0.25 | -0.25 | -0.23 | -0.25 | -0.20 | -0.17 | -0.19 | -0.19 | -0.20 | -0.19 | -0.20 | -0.18 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.15 | -0.55 | 0.25 | -0.63 | 0.88 | 0.34 |
| 2013 | -0.44 | 0.17 | -0.73 | -0.58 | -1.77 | 0.31 | -0.33 |
| 2014 | 0.24 | -0.71 | -1.29 | -1.34 | -2.18 | -0.72 | -1.10 |
| 2015 | -0.68 | -0.26 | -0.93 | -0.55 | -1.51 | -0.07 | -0.45 |
| 2016 | -0.18 | -0.20 | -0.79 | -0.27 | -1.16 | -0.10 | -0.55 |
| 2017 | -0.58 | 0.32 | -0.52 | 0.80 | -0.41 | 0.20 | -0.34 |
| 2018 | -0.47 | 0.70 | -0.14 | 0.85 | -0.33 | 0.06 | -0.48 |
| 2019 | -0.31 | 0.02 | -0.67 | 0.15 | -0.73 | 0.57 | 0.07 |
| 2020 | 0.66 | 0.49 | 0.13 | 0.43 | -0.18 | -0.15 | -0.45 |
| 2021 | 0.17 | -0.25 | -0.92 | 0.26 | -0.58 | -0.60 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.04

- Top 1% of name-days: 3087% of the gross P&L (24% of the absolute contributions); top 10 names: 474%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.14% against 0.09%).
- Against the market: long side 0.31% a year (Sharpe 0.14), short side -0.20% (Sharpe -0.20; positive = its names lagged the market); long share 285%. Raw: long 8.16%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -519% | -0.44% | -0.34 | 0.26 |
| mid | 205% | 0.18% | 0.11 | 0.35 |
| high | 413% | 0.35% | 0.30 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATRA@2014-10-16 | ATRA | 0.081% | 95.2% | 1574 |
| PTCT@2013-06-20 | PTCT | 0.081% | 95.0% | 1826 |
| ITMN@2004-01-02 |  | 0.077% | 90.1% | 691 |
| TRGP@2010-12-07 | TRGP | -0.072% | -84.5% | 2517 |
| CYRX@2015-07-24 | CYRX | 0.070% | 82.1% | 588 |
| ALEC@2019-02-07 | ALEC | -0.068% | -79.3% | 464 |
| CPA@2005-12-15 | CPA | 0.063% | 73.2% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.060% | 70.3% | 1300 |
| SINA@2004-01-02 |  | 0.057% | 66.2% | 2327 |
| KMRT@2004-01-02 | SHLD | 0.056% | 65.4% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.01829 | 36.2% | 0.6626% | 77.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00763 | -75.9% | -0.5791% | -67.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00334 | 170.8% | 0.5699% | 66.8% |  |
| 2020-07-29 | ALEC@2019-02-07 | ALEC | 0.01794 | -23.6% | -0.4229% | -49.6% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | 0.01650 | -24.1% | -0.3971% | -46.5% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | 0.00773 | 49.4% | 0.3819% | 44.8% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.00809 | -46.5% | -0.3761% | -44.1% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.00976 | 35.5% | 0.3465% | 40.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00471 | 69.2% | 0.3255% | 38.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00422 | 75.0% | 0.3159% | 37.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: 270824% of the gross P&L (28% of the absolute contributions); top 10 names: 29330%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.07% against 0.00%).
- Against the market: long side -0.08% a year (Sharpe -0.03), short side 0.09% (Sharpe 0.08; positive = its names lagged the market); long share -557%. Raw: long 7.14%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53910% | -0.49% | -0.34 | 0.26 |
| mid | -2246% | -0.02% | -0.01 | 0.35 |
| high | 56256% | 0.52% | 0.40 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.089% | 9683.1% | 2209 |
| ARVN@2018-09-27 | ARVN | -0.085% | -9319.5% | 506 |
| ITMN@2004-01-02 |  | 0.082% | 8929.5% | 691 |
| DNLI@2017-12-08 | DNLI | 0.071% | 7774.0% | 737 |
| PTCT@2013-06-20 | PTCT | 0.067% | 7314.1% | 1807 |
| WPRT@2008-08-15 | WPRT | -0.066% | -7174.7% | 733 |
| FTNT@2009-11-18 | FTNT | 0.062% | 6802.4% | 2498 |
| TK@2004-01-02 | TK | -0.060% | -6536.0% | 1742 |
| LTHM@2018-10-11 | LTHM | 0.055% | 5988.3% | 549 |
| SGMS@2004-01-02 | SGMS | 0.054% | 5869.3% | 2498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-29 | ARVN@2018-09-27 | ARVN | 0.02545 | -25.8% | -0.6572% | -7174.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01012 | -62.2% | -0.6287% | -6863.7% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.01659 | 36.2% | 0.6010% | 6560.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00839 | 69.2% | 0.5803% | 6335.0% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00818 | -60.0% | -0.4907% | -5356.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00274 | 170.8% | 0.4672% | 5100.8% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | 0.00938 | 49.4% | 0.4633% | 5057.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00770 | -58.4% | -0.4499% | -4912.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00460 | 96.0% | 0.4416% | 4821.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00354 | 121.7% | 0.4302% | 4696.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.24 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **94,131**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
