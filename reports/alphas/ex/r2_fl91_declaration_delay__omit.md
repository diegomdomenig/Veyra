# r2_fl91_declaration_delay__omit

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 only from the first session after E + 30 days (probable omission), ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 42% / 107% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0198 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 1.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.19 |
| residual Sharpe after momentum and reversal | 0.41 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | 0.24 | 0.02 |
| IC t-stat | 0.93 | 0.12 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.73 |
| Sharpe, gross, best-net half-life | 0.49 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.41** | 0.26 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.20 | 0.17 | 0.13 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.05 | -0.06 | 0.08 | -0.10 | 0.27 | 0.02 | 0.16 | -0.01 | -0.13 | -0.15 | -0.09 | -0.11 | 0.11 | 0.10 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.20 | -0.50% | 1.56% | 12.4% |
| 2 | -0.00 | 0.20 | -0.03% | 1.08% | 8.6% |
| 5 | -0.02 | 0.14 | -0.14% | 0.83% | 6.6% |
| 10 | 0.14 | 0.30 | 0.73% | 0.67% | 5.3% |
| 20 | 0.23 | 0.38 | 1.15% | 0.51% | 4.1% |
| 40 | 0.31 | 0.44 | 1.33% | 0.41% | 3.2% |
| 60 | 0.36 | 0.49 | 1.44% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.39 | 0.27 | 0.29 | 0.20 | 0.20 | 0.26 | 0.22 | 0.22 | 0.47 | 0.44 | 0.40 | 0.28 | 0.21 | 0.14 | 0.07 | 0.15 | -0.06 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.15 | 2.08 | 2.00 | 1.69 | 1.37 | 2.08 | 2.00 |
| 2015 | 0.94 | 0.17 | -0.04 | 0.85 | 0.29 | 0.17 | -0.04 |
| 2016 | 0.98 | 0.49 | 0.23 | 0.86 | 0.29 | 0.49 | 0.23 |
| 2017 | 0.14 | 0.28 | 0.14 | 0.80 | 0.61 | 0.28 | 0.14 |
| 2018 | 1.05 | 0.23 | 0.03 | -0.55 | -0.96 | 0.23 | 0.03 |
| 2019 | -1.55 | -0.42 | -0.59 | -0.78 | -1.04 | -0.42 | -0.59 |
| 2020 | 0.41 | 0.81 | 0.67 | 0.12 | -0.13 | 0.81 | 0.67 |
| 2021 | -0.02 | -0.26 | -0.51 | 0.04 | -0.37 | -0.26 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -55% of the gross P&L (42% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.74% against 1.99%).
- Against the market: long side 0.88% a year (Sharpe 0.38), short side 1.15% (Sharpe 0.24; positive = its names lagged the market); long share 43%. Raw: long 5.95%, short -3.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.87% | 0.59 | 0.23 |
| mid | 37% | 0.73% | 0.31 | 0.26 |
| high | -30% | -0.60% | -0.33 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTLS@2006-02-09 | NTLS | 1.234% | 61.8% | 134 |
| RLGY@2012-10-11 | RLGY | 0.889% | 44.6% | 1540 |
| CHGO@2004-01-02 | BJRI | -0.348% | -17.4% | 1896 |
| GMRK@2004-01-02 | GLF | 0.290% | 14.5% | 386 |
| GPRE@2006-03-15 | GPRE | 0.255% | 12.8% | 1623 |
| RES@2004-01-02 | RES | 0.246% | 12.3% | 1372 |
| TSN@2004-01-02 | TSN | -0.212% | -10.6% | 1896 |
| BYD@2004-01-02 | BYD | -0.205% | -10.3% | 1896 |
| ALV@2004-01-02 | ALV | -0.201% | -10.1% | 1896 |
| WTI@2005-01-28 | WTI | 0.195% | 9.8% | 531 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.10617 | -45.1% | 4.7855% | 24.0% |  |
| 2020-03-18 | RLGY@2012-10-11 | RLGY | -0.08485 | -35.3% | 2.9961% | 15.0% |  |
| 2020-03-19 | RLGY@2012-10-11 | RLGY | -0.08459 | 32.3% | -2.7335% | -13.7% |  |
| 2020-03-16 | RLGY@2012-10-11 | RLGY | -0.08667 | -28.1% | 2.4382% | 12.2% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.05450 | -43.2% | 2.3516% | 11.8% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.04635 | 40.0% | -1.8538% | -9.3% |  |
| 2017-11-13 | MAT@2004-01-02 | MAT | -0.07228 | 20.7% | -1.4930% | -7.5% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | -0.06151 | 21.9% | -1.3442% | -6.7% |  |
| 2020-03-13 | GPRE@2006-03-15 | GPRE | -0.05098 | 26.1% | -1.3321% | -6.7% |  |
| 2014-10-09 | NTLS@2006-02-09 | NTLS | -0.18289 | -7.2% | 1.3148% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -103% of the gross P&L (51% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.13% against 1.23%).
- Against the market: long side 0.86% a year (Sharpe 0.27), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 94%. Raw: long 7.00%, short -5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -0.90% | -0.22 | 0.22 |
| mid | 103% | 1.27% | 0.26 | 0.23 |
| high | 70% | 0.87% | 0.28 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHGO@2004-01-02 | BJRI | -0.834% | -67.6% | 1807 |
| GVA@2004-01-02 | GVA | 0.762% | 61.8% | 1807 |
| GPRE@2006-03-15 | GPRE | -0.561% | -45.5% | 1534 |
| KIND@2004-01-02 |  | 0.468% | 38.0% | 985 |
| NTLS@2006-02-09 | NTLS | 0.414% | 33.6% | 112 |
| ALV@2004-01-02 | ALV | -0.363% | -29.4% | 1807 |
| BYD@2004-01-02 | BYD | -0.347% | -28.2% | 1807 |
| KOP@2006-02-01 | KOP | -0.312% | -25.3% | 1807 |
| RAVN@2004-01-02 |  | -0.284% | -23.1% | 1786 |
| RES@2004-01-02 | RES | 0.274% | 22.2% | 1309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | GVA@2004-01-02 | GVA | -0.39214 | -21.8% | 8.5567% | 69.5% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.23187 | 24.7% | -5.7326% | -46.5% |  |
| 2020-03-16 | GVA@2004-01-02 | GVA | -0.40250 | -12.0% | 4.8414% | 39.3% |  |
| 2020-03-19 | GVA@2004-01-02 | GVA | -0.16063 | 27.1% | -4.3562% | -35.4% |  |
| 2019-08-06 | TEN@2004-01-02 | TEN | -0.23799 | 17.2% | -4.1023% | -33.3% |  |
| 2021-02-25 | CWH@2016-10-07 | CWH | -0.28679 | -14.0% | 4.0043% | 32.5% |  |
| 2019-11-06 | GPRE@2006-03-15 | GPRE | -0.33754 | 11.6% | -3.9076% | -31.7% |  |
| 2020-03-13 | GVA@2004-01-02 | GVA | -0.37357 | 8.9% | -3.3263% | -27.0% |  |
| 2017-10-31 | CBI@2004-01-02 | CBI | -0.23119 | -13.8% | 3.2006% | 26.0% |  |
| 2017-05-30 | SSW@2005-08-09 | SSW | -0.22051 | -11.5% | 2.5399% | 20.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.33 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **75,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
