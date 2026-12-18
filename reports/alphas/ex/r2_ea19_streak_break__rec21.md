# r2_ea19_streak_break__rec21

EA19 as a record (see __rec): a miss scores -max(B, 0), a beat +max(-B, 0), B = (beats - misses) / n over the previous 8 releases; held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.12 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.18 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7145% / 27% / -1873% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.05 | 0.03 |
| residual Sharpe after momentum and reversal | -0.12 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.09 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 1.82 | 1.95 |
| P&L t-stat, gross, unsmoothed | -0.17 | 0.10 |
| Sharpe, gross, best-net half-life | -0.05 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.36 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.01 | **-0.12** | 0.14 | -0.01 | 0.11 |
| unsmoothed (h0) | -0.05 | -0.13 | 0.11 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.16 | -0.06 | -0.01 | 0.01 | 0.44 | 0.04 | 0.00 | 0.14 | -0.18 | -0.14 | -0.19 | -0.05 | 0.17 | 0.27 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.05 | -2.77% | 2.42% | 19.2% |
| 2 | -0.94 | -0.15 | -2.08% | 1.54% | 12.2% |
| 5 | -0.68 | -0.01 | -1.29% | 1.05% | 8.4% |
| 10 | -0.59 | -0.03 | -0.97% | 0.70% | 5.6% |
| 20 | -0.55 | -0.08 | -0.85% | 0.50% | 4.0% |
| 40 | -0.45 | -0.05 | -0.68% | 0.39% | 3.1% |
| 60 | -0.46 | -0.08 | -0.68% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.28 | 0.28 | 0.30 | 0.33 | 0.22 | 0.24 | 0.27 | 0.24 | 0.31 | 0.36 | 0.23 | 0.29 | 0.24 | 0.25 | 0.21 | 0.10 | 0.19 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.10 | -1.48 | -2.21 | 0.05 | -1.15 | -1.40 | -1.85 |
| 2014 | 0.69 | -1.72 | -2.78 | 0.02 | -1.50 | -0.28 | -0.91 |
| 2015 | 0.48 | 0.04 | -0.88 | 1.56 | 0.22 | -0.75 | -1.31 |
| 2016 | 0.09 | -0.49 | -1.36 | -0.66 | -1.75 | -0.77 | -1.30 |
| 2017 | 0.67 | 0.71 | -0.11 | 1.00 | -0.27 | 0.08 | -0.43 |
| 2018 | -0.18 | -0.58 | -1.47 | -0.85 | -2.19 | -0.77 | -1.28 |
| 2019 | 0.61 | -1.85 | -2.64 | -1.38 | -2.51 | -1.82 | -2.28 |
| 2020 | -0.64 | 0.62 | 0.15 | -0.81 | -1.62 | 1.04 | 0.77 |
| 2021 | 0.47 | 2.20 | 1.63 | 1.07 | 0.06 | 2.01 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.01

- Top 1% of name-days: 7145% of the gross P&L (27% of the absolute contributions); top 10 names: -1873%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.33% against -0.02%).
- Against the market: long side 0.79% a year (Sharpe 0.47), short side -0.81% (Sharpe -0.40; positive = its names lagged the market); long share -3516%. Raw: long 6.97%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 990% | -0.22% | -0.19 | 0.30 |
| mid | 503% | -0.11% | -0.09 | 0.28 |
| high | -1393% | 0.31% | 0.26 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.512% | -2324.6% | 1919 |
| RAD@2004-01-02 | RAD | 0.149% | -677.6% | 1488 |
| BBBY@2004-01-02 | BBBY | -0.149% | 676.9% | 2130 |
| KMX@2004-01-02 | KMX | -0.080% | 364.8% | 2151 |
| SFIX@2017-11-17 | SFIX | -0.080% | 364.4% | 796 |
| GPAC@2015-10-29 | PRPL | -0.078% | 351.7% | 442 |
| RECN@2004-01-02 | RGP | -0.075% | 339.9% | 1961 |
| FRAN@2011-07-22 | FRAN | 0.073% | -332.5% | 1205 |
| FUL@2004-01-02 | FUL | 0.072% | -324.6% | 2151 |
| DBRN@2004-01-02 | ASNA | 0.069% | -311.0% | 892 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.01075 | 134.8% | 1.4489% | -658.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01204 | 92.7% | 1.1161% | -507.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.02526 | 43.4% | -1.0975% | 498.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01800 | 57.4% | 1.0333% | -469.5% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | -0.02323 | -36.4% | 0.8457% | -384.2% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.01426 | 51.1% | 0.7284% | -330.9% |  |
| 2021-01-26 | BBBY@2004-01-02 | BBBY | -0.02604 | 20.2% | -0.5253% | 238.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00735 | 67.9% | 0.4990% | -226.7% |  |
| 2021-01-14 | GME@2004-01-02 | GME | 0.01782 | 27.1% | 0.4829% | -219.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00270 | 171.6% | 0.4637% | -210.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1394% of the gross P&L (37% of the absolute contributions); top 10 names: -260%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.26% against -0.14%).
- Against the market: long side 0.80% a year (Sharpe 0.40), short side -0.93% (Sharpe -0.37; positive = its names lagged the market); long share -595%. Raw: long 6.99%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -0.08% | -0.05 | 0.30 |
| mid | 47% | -0.07% | -0.04 | 0.28 |
| high | -8% | 0.01% | 0.01 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.268% | -195.1% | 1919 |
| BBBY@2004-01-02 | BBBY | -0.237% | 172.8% | 2130 |
| RAD@2004-01-02 | RAD | 0.189% | -137.6% | 1488 |
| FUL@2004-01-02 | FUL | 0.154% | -112.1% | 2151 |
| SFIX@2017-11-17 | SFIX | -0.150% | 109.5% | 796 |
| WOR@2004-01-02 | WOR | 0.144% | -105.1% | 2151 |
| SGH@2017-05-24 | SGH | -0.126% | 91.7% | 903 |
| PLUG@2004-01-02 | PLUG | 0.112% | -81.9% | 442 |
| CCL@2004-01-02 | CCL | 0.104% | -75.5% | 2151 |
| KMX@2004-01-02 | KMX | -0.100% | 72.9% | 2151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01544 | 81.1% | -1.2515% | 91.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03335 | 24.8% | -0.8275% | 60.4% |  |
| 2021-01-14 | BBBY@2004-01-02 | BBBY | -0.04354 | 18.8% | -0.8170% | 59.6% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.01045 | 72.9% | -0.7614% | 55.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01748 | 43.4% | -0.7594% | 55.4% |  |
| 2020-04-09 | MOV@2004-01-02 | MOV | -0.02397 | 25.2% | -0.6051% | 44.1% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | 0.01473 | 38.6% | 0.5678% | -41.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00327 | 171.6% | 0.5612% | -41.0% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.01705 | 32.9% | -0.5608% | 40.9% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02663 | -20.7% | 0.5503% | -40.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.19 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **50,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
