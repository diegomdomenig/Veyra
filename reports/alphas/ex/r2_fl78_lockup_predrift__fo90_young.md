# r2_fl78_lockup_predrift__fo90_young

FL78 follow-on lock-up (adapted to members): -1 on the 10 sessions before X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN; only issuers with bars on fewer than 700 of the 756 sessions before the offering (listed in the last 3 years: sponsor sell-downs).

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.10 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.10 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2059% / 54% / 1461% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0347 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 8.8% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.72% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.03 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.21 | -0.15 |
| residual Sharpe after momentum and reversal | 0.10 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.09 |
| rank IC x 100 | -0.37 | -0.05 |
| IC t-stat | -1.45 | -0.25 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.47 |
| Sharpe, gross, best-net half-life | -0.02 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.17 |
| best-net half-life | 10 | 5 |
| style R² | 0.12 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.01 | **0.10** | -0.46 | -0.07 | 0.06 |
| unsmoothed (h0) | -0.21 | -0.16 | -0.42 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.11 | 0.03 | -0.02 | -0.10 | -0.29 | 0.05 | -0.17 | 0.00 | 0.12 | 0.16 | 0.16 | 0.16 | -0.13 | 0.12 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.21 | -6.66% | 3.28% | 26.0% |
| 2 | -0.25 | -0.05 | -3.09% | 2.20% | 17.5% |
| 5 | -0.22 | -0.01 | -1.89% | 1.53% | 12.2% |
| 10 | -0.21 | -0.02 | -1.49% | 1.10% | 8.8% |
| 20 | -0.29 | -0.12 | -1.74% | 0.80% | 6.3% |
| 40 | -0.27 | -0.10 | -1.47% | 0.65% | 5.1% |
| 60 | -0.25 | -0.08 | -1.30% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.36 | -0.39 | -0.49 | -0.24 | -0.30 | -0.35 | -0.38 | -0.23 | -0.34 | -0.28 | -0.40 | -0.52 | -0.41 | -0.53 | -0.54 | -0.63 | -0.57 | -0.64 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | 1.10 | 0.92 | 1.10 | 0.85 | 1.35 | 1.19 |
| 2013 | -0.17 | 0.36 | 0.07 | 0.51 | 0.09 | -0.04 | -0.31 |
| 2014 | -1.24 | 0.42 | 0.13 | 1.21 | 0.79 | -0.01 | -0.27 |
| 2015 | 0.52 | -0.18 | -0.45 | 0.92 | 0.46 | -0.74 | -0.97 |
| 2016 | 0.11 | 0.56 | 0.31 | 0.33 | -0.15 | 0.26 | 0.03 |
| 2017 | -0.34 | -0.95 | -1.21 | 0.19 | -0.29 | -1.23 | -1.46 |
| 2018 | -0.22 | -0.60 | -0.77 | -0.53 | -0.73 | -0.61 | -0.78 |
| 2019 | -0.06 | -0.30 | -0.44 | -0.98 | -1.06 | -0.01 | -0.18 |
| 2020 | -0.16 | -0.97 | -1.15 | -1.08 | -1.36 | -0.74 | -0.89 |
| 2021 | -1.46 | 0.65 | 0.48 | -0.80 | -1.06 | 1.21 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.01

- Top 1% of name-days: 2059% of the gross P&L (54% of the absolute contributions); top 10 names: 1461%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.81% against -0.11%).
- Against the market: long side -1.07% a year (Sharpe -0.30), short side 0.90% (Sharpe 0.09; positive = its names lagged the market); long share 641%. Raw: long 6.97%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -985% | 1.08% | 0.20 | 0.28 |
| mid | 2046% | -2.25% | -0.36 | 0.39 |
| high | -961% | 1.06% | 0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | -0.979% | 889.8% | 266 |
| AVXS@2016-02-11 |  | -0.715% | 649.4% | 335 |
| INSP@2018-05-03 | INSP | -0.518% | 470.8% | 655 |
| OCZ@2010-04-23 | OCZ | 0.500% | -454.5% | 140 |
| LPLA@2010-11-18 | LPLA | 0.493% | -448.0% | 2457 |
| VRAY@2016-03-31 | VRAY | 0.467% | -424.0% | 260 |
| BHVN@2017-05-04 | BHVN | -0.432% | 393.0% | 899 |
| EDIT@2016-02-03 | EDIT | -0.416% | 377.9% | 1193 |
| CVNA@2017-04-28 | CVNA | -0.414% | 376.3% | 877 |
| MYCC@2013-09-20 |  | 0.407% | -369.9% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.09489 | 101.1% | -9.5931% | 872.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.07939 | 81.6% | -6.4761% | 589.3% |  |
| 2012-07-31 | LPLA@2010-11-18 | LPLA | -0.30903 | -12.6% | 3.8858% | -353.6% |  |
| 2019-08-08 | CVNA@2017-04-28 | CVNA | -0.10612 | 25.1% | -2.6682% | 242.8% |  |
| 2021-02-16 | AVRO@2018-06-21 | AVRO | -0.09091 | -28.0% | 2.5420% | -231.3% |  |
| 2020-03-16 | TWST@2018-10-31 | TWST | -0.11100 | -22.9% | 2.5364% | -230.8% |  |
| 2021-08-06 | AXNX@2018-10-31 | AXNX | -0.23867 | 10.4% | -2.4928% | 226.8% |  |
| 2018-11-09 | VRAY@2016-03-31 | VRAY | -0.10251 | -24.2% | 2.4836% | -226.0% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.03921 | 61.9% | -2.4276% | 220.9% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | -0.05620 | -42.6% | 2.3929% | -217.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 169% of the gross P&L (56% of the absolute contributions); top 10 names: 149%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.29% against -3.17%).
- Against the market: long side -1.25% a year (Sharpe -0.32), short side -1.96% (Sharpe -0.12; positive = its names lagged the market); long share 39%. Raw: long 5.72%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | 0.37% | 0.03 | 0.25 |
| mid | 165% | -5.23% | -0.60 | 0.35 |
| high | -53% | 1.69% | 0.29 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | -3.382% | 106.8% | 230 |
| AVXS@2016-02-11 |  | -1.487% | 46.9% | 297 |
| MCP@2010-07-29 | MCP | 1.348% | -42.6% | 407 |
| TWST@2018-10-31 | TWST | 1.091% | -34.4% | 428 |
| MYCC@2013-09-20 |  | 1.018% | -32.1% | 529 |
| BHVN@2017-05-04 | BHVN | -0.734% | 23.2% | 798 |
| BOLD@2016-07-20 |  | -0.732% | 23.1% | 386 |
| FTSV@2018-06-28 |  | -0.656% | 20.7% | 58 |
| CODX@2017-07-12 | CODX | -0.604% | 19.1% | 410 |
| BEAM@2020-02-06 | BEAM | -0.568% | 17.9% | 223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.33487 | 101.1% | -33.8564% | 107.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.18682 | 81.6% | -15.2394% | 48.2% |  |
| 2020-03-16 | TWST@2018-10-31 | TWST | -0.28296 | -22.9% | 6.4660% | -20.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.07749 | 61.9% | -4.7978% | 15.2% |  |
| 2012-11-09 | MCP@2010-07-29 | MCP | -0.30158 | -13.6% | 4.0998% | -13.0% |  |
| 2020-03-17 | TWST@2018-10-31 | TWST | -0.29969 | 13.3% | -3.9908% | 12.6% |  |
| 2020-03-18 | TWST@2018-10-31 | TWST | -0.33001 | -11.9% | 3.9371% | -12.4% |  |
| 2020-03-12 | TWST@2018-10-31 | TWST | -0.26173 | -14.7% | 3.8424% | -12.1% |  |
| 2021-08-06 | AXNX@2018-10-31 | AXNX | -0.36036 | 10.4% | -3.7637% | 11.9% |  |
| 2016-01-13 | MYCC@2013-09-20 | MYCC | -0.37258 | -10.1% | 3.7591% | -11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.24 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **69,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
