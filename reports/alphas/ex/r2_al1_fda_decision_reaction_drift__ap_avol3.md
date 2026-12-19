# r2_al1_fda_decision_reaction_drift__ap_avol3

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, reactions with at least 3 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 291% / 47% / 213% |
| rank IC (1 session ahead), mean | -0.0067 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 1.1% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / 1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.22 |
| residual Sharpe after momentum and reversal | 0.14 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.23 |
| rank IC x 100 | -0.67 | 3.39 |
| IC t-stat | -0.35 | 2.30 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.74 |
| Sharpe, gross, best-net half-life | 0.11 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.00 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.14** | 0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.14 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | 0.02 | 0.02 | -0.03 | -0.01 | -0.01 | 0.03 | -0.02 | 0.02 | 0.00 | 0.01 | -0.01 | 0.00 | 0.02 | 0.00 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.11 | 0.12% | 0.14% | 1.1% |
| 2 | 0.02 | 0.07 | 0.05% | 0.14% | 1.1% |
| 5 | -0.09 | -0.03 | -0.29% | 0.16% | 1.2% |
| 10 | -0.01 | 0.04 | -0.06% | 0.18% | 1.4% |
| 20 | -0.19 | -0.14 | -0.94% | 0.21% | 1.7% |
| 40 | -0.23 | -0.18 | -1.57% | 0.28% | 2.2% |
| 60 | -0.20 | -0.15 | -1.57% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.67 | 1.32 | 0.89 | 0.27 | 0.42 | 1.31 | 1.14 | 0.21 | 0.70 | 0.10 | -0.20 | -1.59 | -1.75 | -0.71 | -0.09 | 0.04 | 0.79 | 0.84 | -0.09 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.56 | 1.12 | 1.08 | 1.12 | 1.08 | 1.12 | 1.08 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 12.04 | 0.53 | 0.43 | 0.53 | 0.43 | 0.53 | 0.43 |
| 2015 | -4.91 | -0.25 | -0.31 | -0.25 | -0.31 | -0.25 | -0.31 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | 0.98 | -0.44 | -0.51 | -0.44 | -0.51 | -0.44 | -0.51 |
| 2018 | -4.21 | -0.57 | -0.60 | -0.57 | -0.60 | -0.57 | -0.60 |
| 2019 | 1.62 | -0.48 | -0.53 | -0.48 | -0.53 | -0.48 | -0.53 |
| 2020 | -3.03 | 1.11 | 1.06 | 1.11 | 1.06 | 1.11 | 1.06 |
| 2021 | -1.62 | -0.72 | -0.88 | -0.72 | -0.88 | -0.72 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 291% of the gross P&L (47% of the absolute contributions); top 10 names: 213%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.23% against 0.27%).
- Against the market: long side -0.83% a year (Sharpe -0.34), short side 1.10% (Sharpe 0.56; positive = its names lagged the market); long share -305%. Raw: long 0.22%, short 0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.11% | -0.07 | 0.01 |
| mid | 115% | 0.31% | 0.21 | 0.01 |
| high | 28% | 0.07% | 0.05 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPZM@2013-05-31 | EPZM | 0.435% | 161.2% | 86 |
| HZNP@2011-07-28 | HZNP | 0.272% | 100.6% | 101 |
| CCXI@2012-02-08 | CCXI | -0.235% | -86.9% | 6 |
| VVUS@2004-01-02 | VVUS | 0.217% | 80.3% | 12 |
| HRTX@2014-01-23 | HRTX | -0.215% | -79.6% | 77 |
| AUPH@2014-09-02 | AUPH | -0.184% | -68.2% | 65 |
| ACRS@2015-10-07 | ACRS | -0.168% | -62.2% | 18 |
| APLS@2017-11-09 | APLS | 0.156% | 57.6% | 59 |
| XENT@2014-07-24 | XENT | 0.152% | 56.4% | 77 |
| REGN@2004-01-02 | REGN | 0.145% | 53.6% | 101 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-24 | EPZM@2013-05-31 | EPZM | -0.23459 | -10.1% | 2.3804% | 88.3% |  |
| 2020-07-14 | KPTI@2013-11-06 | KPTI | 0.19685 | 8.4% | 1.6579% | 61.5% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.14450 | -11.0% | 1.5931% | 59.1% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.13427 | -11.1% | -1.4919% | -55.3% |  |
| 2012-08-07 | VVUS@2004-01-02 | VVUS | 0.15300 | 9.2% | 1.4132% | 52.4% |  |
| 2020-07-13 | KPTI@2013-11-06 | KPTI | 0.19702 | -7.1% | -1.3978% | -51.8% |  |
| 2020-07-09 | EPZM@2013-05-31 | EPZM | -0.20021 | -6.6% | 1.3306% | 49.3% |  |
| 2018-01-02 | XENT@2014-07-24 | XENT | 0.17912 | 7.4% | 1.3268% | 49.2% |  |
| 2018-01-05 | LJPC@2004-01-02 | LJPC | 0.17851 | -7.4% | -1.3159% | -48.8% |  |
| 2012-08-14 | HZNP@2011-07-28 | HZNP | -0.15923 | -7.9% | 1.2648% | 46.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.92 | 2.52 | -2.77 |

## Trials

Trials in this window, every evaluation counted: **75,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
