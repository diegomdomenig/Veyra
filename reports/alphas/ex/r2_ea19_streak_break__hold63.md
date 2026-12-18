# r2_ea19_streak_break__hold63

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; held 63 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.22 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 229% / 31% / 51% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.34 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.06 | 0.11 |
| residual Sharpe after momentum and reversal | 0.21 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.29 |
| rank IC x 100 | 0.28 | 0.24 |
| IC t-stat | 1.76 | 1.69 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.35 |
| Sharpe, gross, best-net half-life | 0.25 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.21** | 0.05 | 0.00 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.13 | 0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.09 | -0.00 | -0.03 | 0.00 | 0.10 | -0.01 | -0.08 | 0.06 | -0.03 | -0.00 | -0.08 | 0.03 | 0.01 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.06 | -1.12% | 0.78% | 6.2% |
| 2 | -0.39 | -0.03 | -0.87% | 0.58% | 4.6% |
| 5 | -0.27 | 0.06 | -0.59% | 0.51% | 4.1% |
| 10 | -0.14 | 0.17 | -0.30% | 0.46% | 3.6% |
| 20 | -0.05 | 0.25 | -0.11% | 0.40% | 3.2% |
| 40 | -0.18 | 0.13 | -0.32% | 0.34% | 2.7% |
| 60 | -0.34 | -0.03 | -0.58% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.33 | 0.33 | 0.32 | 0.32 | 0.35 | 0.40 | 0.42 | 0.42 | 0.41 | 0.41 | 0.40 | 0.39 | 0.37 | 0.38 | 0.38 | 0.35 | 0.39 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.19 | -1.14 | -1.41 | 0.61 | 0.20 | -1.14 | -1.41 |
| 2014 | 0.12 | -0.63 | -1.03 | -0.45 | -1.06 | -0.63 | -1.03 |
| 2015 | -0.21 | -1.07 | -1.37 | -1.61 | -2.07 | -1.07 | -1.37 |
| 2016 | 0.42 | 0.53 | 0.19 | 0.70 | 0.24 | 0.53 | 0.19 |
| 2017 | 0.27 | -0.78 | -1.17 | -0.99 | -1.59 | -0.78 | -1.17 |
| 2018 | 0.33 | 0.95 | 0.65 | 0.20 | -0.25 | 0.95 | 0.65 |
| 2019 | 0.84 | -0.20 | -0.56 | 0.12 | -0.42 | -0.20 | -0.56 |
| 2020 | -0.18 | 1.34 | 1.04 | -0.57 | -1.00 | 1.34 | 1.04 |
| 2021 | 0.91 | 2.18 | 1.89 | 1.29 | 0.90 | 2.18 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 229% of the gross P&L (31% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.43% against 0.51%).
- Against the market: long side 0.27% a year (Sharpe 0.18), short side 0.24% (Sharpe 0.14; positive = its names lagged the market); long share 53%. Raw: long 6.54%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | -0.39% | -0.29 | 0.28 |
| mid | 65% | 0.33% | 0.24 | 0.29 |
| high | 112% | 0.57% | 0.48 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.141% | 27.8% | 588 |
| X@2004-01-02 | X | 0.101% | 19.8% | 2144 |
| TSLA@2010-06-29 | TSLA | 0.091% | 17.9% | 2144 |
| BCEI@2011-12-15 |  | -0.089% | -17.5% | 1448 |
| URBN@2004-01-02 | URBN | 0.089% | 17.5% | 2144 |
| GPAC@2015-10-29 | PRPL | -0.081% | -15.8% | 442 |
| OSUR@2004-01-02 | OSUR | -0.078% | -15.4% | 1177 |
| ABX@2004-01-02 | GOLD | 0.078% | 15.3% | 2144 |
| AVM@2004-01-02 |  | 0.076% | 14.9% | 1871 |
| DLTH@2015-11-20 | DLTH | -0.067% | -13.2% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01023 | 50.9% | 0.5206% | 10.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00715 | -72.3% | -0.5169% | -10.2% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01040 | -49.7% | -0.5166% | -10.2% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.01003 | 40.7% | 0.4087% | 8.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00515 | -75.5% | 0.3892% | 7.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00569 | 65.4% | -0.3721% | -7.3% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00736 | 50.1% | -0.3685% | -7.2% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00777 | -46.8% | 0.3636% | 7.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00418 | -82.8% | 0.3464% | 6.8% | yes |
| 2021-03-01 | CATS@2017-04-26 | OTRK | 0.00696 | -46.4% | -0.3228% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -460% of the gross P&L (37% of the absolute contributions); top 10 names: -246%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.19% against -0.13%).
- Against the market: long side 0.34% a year (Sharpe 0.19), short side -0.47% (Sharpe -0.25; positive = its names lagged the market); long share -272%. Raw: long 6.61%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 830% | -1.10% | -0.73 | 0.27 |
| mid | -179% | 0.24% | 0.15 | 0.29 |
| high | -551% | 0.73% | 0.58 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.220% | -166.1% | 588 |
| X@2004-01-02 | X | 0.120% | -90.1% | 2144 |
| ACAD@2004-05-27 | ACAD | -0.088% | 66.4% | 2144 |
| TSLA@2010-06-29 | TSLA | 0.087% | -65.3% | 2144 |
| PLCE@2004-01-02 | PLCE | -0.086% | 64.6% | 2144 |
| GPRO@2014-06-26 | GPRO | 0.084% | -63.2% | 1244 |
| LE@2014-04-07 | LE | -0.081% | 60.7% | 1701 |
| BCEI@2011-12-15 |  | -0.079% | 59.7% | 1448 |
| NKTR@2004-01-02 | NKTR | 0.075% | -56.5% | 2144 |
| VRX@2004-01-02 | BHC | 0.074% | -55.9% | 2144 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01441 | 50.9% | 0.7334% | -55.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01369 | -49.7% | -0.6803% | 51.3% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.01336 | 40.7% | 0.5444% | -41.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00641 | 74.1% | -0.4752% | 35.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00696 | 65.4% | -0.4550% | 34.3% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00871 | -46.8% | 0.4079% | -30.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00617 | 65.2% | 0.4020% | -30.3% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00933 | 42.6% | -0.3975% | 30.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00620 | 60.8% | 0.3772% | -28.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00457 | 78.7% | 0.3595% | -27.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.12 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **48,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
