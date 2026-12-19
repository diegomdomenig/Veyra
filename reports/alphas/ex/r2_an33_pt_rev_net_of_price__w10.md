# r2_an33_pt_rev_net_of_price__w10

As main over the last 10 sessions (short hold).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.20 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 44% / 25% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.75 |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 2.74% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / 1.58% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 1.31 |
| best-gross half-life | 5 | 40 |
| Sharpe, gross, unsmoothed | 0.71 | 0.66 |
| residual Sharpe after momentum and reversal | 1.20 | 1.41 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.36 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 1.13 | 1.73 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.14 |
| Sharpe, gross, best-net half-life | 1.15 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 1.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.18 | **1.20** | -0.14 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.71 | 0.68 | -0.09 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.02 | -0.02 | 0.02 | 0.02 | -0.25 | -0.08 | -0.10 | -0.12 | 0.06 | 0.14 | 0.07 | 0.11 | -0.05 | 0.09 | 0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.71 | -0.31% | 5.13% | 40.7% |
| 2 | 0.45 | 0.96 | 2.82% | 2.92% | 23.2% |
| 5 | 0.75 | 1.18 | 3.80% | 1.95% | 15.5% |
| 10 | 0.78 | 1.15 | 3.32% | 1.33% | 10.6% |
| 20 | 0.77 | 1.09 | 2.67% | 0.89% | 7.1% |
| 40 | 0.87 | 1.15 | 2.74% | 0.65% | 5.1% |
| 60 | 0.79 | 1.06 | 2.40% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.05 | 0.06 | -0.01 | -0.01 | 0.03 | 0.03 | 0.03 | 0.00 | 0.02 | 0.02 | -0.02 | -0.01 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.54 | 0.03 | 0.16 | -0.70 | -0.38 | -0.69 |
| 2013 | 0.15 | 1.28 | 0.35 | 1.89 | 0.32 | 0.07 | -0.51 |
| 2014 | -0.04 | 1.85 | 1.50 | 1.66 | 0.91 | 0.87 | 0.58 |
| 2015 | 0.17 | 0.96 | 0.64 | -0.08 | -0.68 | 0.26 | -0.00 |
| 2016 | 0.13 | 1.04 | 0.68 | 0.86 | 0.18 | 0.49 | 0.24 |
| 2017 | 0.11 | 2.00 | 1.80 | 1.05 | 0.77 | 2.70 | 2.55 |
| 2018 | -0.06 | 0.73 | 0.21 | -0.56 | -1.39 | 2.82 | 2.59 |
| 2019 | 0.12 | 0.55 | -0.11 | 0.27 | -0.70 | 0.76 | 0.35 |
| 2020 | 0.06 | 2.28 | 1.60 | 2.84 | 1.67 | 1.02 | 0.67 |
| 2021 | 0.06 | 1.15 | 0.50 | 1.45 | 0.38 | 1.26 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.18

- Top 1% of name-days: 93% of the gross P&L (44% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 5.65% against 5.98%).
- Against the market: long side 2.12% a year (Sharpe 0.48), short side 3.87% (Sharpe 0.92; positive = its names lagged the market); long share 35%. Raw: long 9.22%, short -3.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.77% | 0.36 | 0.12 |
| mid | 19% | 1.16% | 0.32 | 0.27 |
| high | 68% | 4.05% | 1.20 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AUXL@2004-07-23 |  | 0.382% | 6.4% | 775 |
| VRX@2004-01-02 | BHC | 0.359% | 6.0% | 1811 |
| NKTR@2004-01-02 | NKTR | 0.357% | 6.0% | 1964 |
| HPQ@2004-01-02 | HPQ | 0.342% | 5.7% | 2271 |
| MW@2004-01-02 | TLRD | 0.333% | 5.6% | 1397 |
| BCEI@2011-12-15 |  | -0.285% | -4.8% | 1123 |
| ZONA@2004-01-02 | RPRX | 0.255% | 4.3% | 510 |
| TSRO@2012-06-28 |  | 0.242% | 4.0% | 1053 |
| SPWRA@2008-09-30 | SPWR | -0.241% | -4.0% | 1623 |
| AERI@2013-10-25 | AERI | -0.238% | -4.0% | 995 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.09238 | 44.9% | 4.1467% | 6.9% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.07167 | -48.7% | 3.4902% | 5.8% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.08894 | -32.2% | 2.8656% | 4.8% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.12217 | 16.2% | 1.9788% | 3.3% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.06581 | 27.6% | -1.8153% | -3.0% |  |
| 2016-12-27 | SGEN@2004-01-02 | SGEN | -0.10884 | -15.4% | 1.6715% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01550 | -92.8% | 1.4375% | 2.4% | yes |
| 2015-09-18 | TTPH@2013-03-20 | TTPH | -0.07586 | 16.2% | -1.2304% | -2.1% |  |
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.03235 | -37.5% | -1.2146% | -2.0% |  |
| 2014-07-25 | MLNX@2007-02-08 | MLNX | 0.06621 | 18.2% | 1.2036% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 64% of the gross P&L (25% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 4.80% against 5.04%).
- Against the market: long side 2.99% a year (Sharpe 0.49), short side 2.08% (Sharpe 0.40; positive = its names lagged the market); long share 59%. Raw: long 10.52%, short -5.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.11% | -0.03 | 0.11 |
| mid | 26% | 1.31% | 0.26 | 0.25 |
| high | 76% | 3.84% | 0.77 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.749% | -14.9% | 296 |
| CJES@2011-07-29 | CJES | 0.617% | 12.3% | 70 |
| AERI@2013-10-25 | AERI | -0.593% | -11.8% | 110 |
| AUXL@2004-07-23 | AUXL | 0.479% | 9.5% | 68 |
| OSG@2004-01-02 | OSG | 0.396% | 7.9% | 10 |
| JOYG@2004-01-02 | JOY | 0.391% | 7.8% | 139 |
| ATRA@2014-10-16 | ATRA | -0.353% | -7.0% | 79 |
| ICPT@2012-10-11 | ICPT | 0.336% | 6.7% | 225 |
| MW@2004-01-02 | TLRD | 0.333% | 6.6% | 18 |
| LPI@2011-12-15 | LPI | -0.332% | -6.6% | 156 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | BLUE@2013-06-19 | BLUE | 0.16385 | -37.5% | -6.1516% | -12.2% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.10082 | 44.9% | 4.5256% | 9.0% |  |
| 2015-08-28 | CJES@2011-07-29 | CJES | 0.14134 | 22.1% | 3.1298% | 6.2% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.11336 | 27.6% | -3.1272% | -6.2% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.08493 | -32.2% | 2.7364% | 5.4% |  |
| 2015-08-27 | CJES@2011-07-29 | CJES | 0.12972 | 20.0% | 2.5944% | 5.2% |  |
| 2016-08-09 | SINA@2004-01-02 | SINA | 0.15264 | 15.2% | 2.3129% | 4.6% |  |
| 2016-12-27 | SGEN@2004-01-02 | SGEN | -0.15029 | -15.4% | 2.3080% | 4.6% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.07871 | 28.7% | -2.2590% | -4.5% |  |
| 2016-05-25 | LPI@2011-12-15 | LPI | -0.21750 | 9.9% | -2.1460% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.06 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **91,681**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
