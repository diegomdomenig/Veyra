# r2_fq90_profit_threshold_cross__big

As the catalogue form, events in the 1,000 largest names (previous-close market cap) only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -203% / 33% / 101% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0049 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.26 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.26 |
| residual Sharpe after momentum and reversal | 0.09 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.28 |
| rank IC x 100 | -0.03 | 0.23 |
| IC t-stat | -0.21 | 1.34 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.79 |
| Sharpe, gross, best-net half-life | 0.24 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.01 |
| best-net half-life | 40 | 2 |
| style R² | 0.17 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.09** | 0.22 | 0.03 | 0.13 |
| unsmoothed (h0) | 0.21 | 0.14 | 0.25 | -0.05 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.14 | -0.07 | 0.01 | 0.01 | 0.33 | -0.03 | 0.26 | -0.00 | -0.15 | -0.21 | -0.09 | -0.23 | 0.20 | 0.17 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.21 | -0.63% | 1.12% | 8.9% |
| 2 | -0.09 | 0.18 | -0.29% | 0.69% | 5.5% |
| 5 | -0.11 | 0.10 | -0.38% | 0.51% | 4.0% |
| 10 | -0.03 | 0.17 | -0.10% | 0.43% | 3.4% |
| 20 | -0.01 | 0.19 | -0.02% | 0.39% | 3.1% |
| 40 | 0.05 | 0.24 | 0.14% | 0.35% | 2.8% |
| 60 | 0.05 | 0.25 | 0.13% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.04 | 0.05 | 0.08 | 0.12 | 0.12 | 0.11 | 0.14 | 0.12 | 0.11 | 0.09 | 0.16 | 0.24 | 0.19 | 0.24 | 0.15 | 0.17 | 0.15 | 0.14 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.61 | 1.45 | 2.66 | 2.31 | 2.90 | 2.71 |
| 2013 | 0.05 | -0.51 | -0.74 | -0.50 | -1.10 | -0.83 | -1.06 |
| 2014 | -0.70 | 0.76 | 0.49 | 0.44 | -0.08 | 0.01 | -0.24 |
| 2015 | 0.10 | 1.17 | 0.93 | 1.04 | 0.43 | 0.95 | 0.73 |
| 2016 | -0.13 | -2.04 | -2.22 | -2.36 | -2.64 | -2.29 | -2.46 |
| 2017 | -0.07 | -0.38 | -0.63 | -0.58 | -1.02 | -0.42 | -0.66 |
| 2018 | 0.02 | -1.28 | -1.52 | -0.48 | -1.11 | -1.37 | -1.60 |
| 2019 | 0.31 | 1.04 | 0.85 | 1.39 | 0.89 | 1.00 | 0.82 |
| 2020 | -0.73 | 1.43 | 1.24 | 1.10 | 0.81 | 1.53 | 1.35 |
| 2021 | 0.41 | 0.20 | 0.01 | 0.03 | -0.36 | 0.14 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -203% of the gross P&L (33% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.59% against 0.69%).
- Against the market: long side 0.43% a year (Sharpe 0.18), short side 0.26% (Sharpe 0.08; positive = its names lagged the market); long share 62%. Raw: long 7.74%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.20% | 0.39 | 0.04 |
| mid | 53% | 0.36% | 0.22 | 0.34 |
| high | 19% | 0.13% | 0.06 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.226% | 32.7% | 1497 |
| APA@2004-01-02 | APA | 0.190% | 27.6% | 2461 |
| SQ@2015-11-19 | SQ | 0.171% | 24.7% | 1279 |
| WPI@2004-01-02 |  | -0.164% | -23.8% | 2081 |
| VRTX@2004-01-02 | VRTX | 0.163% | 23.6% | 2482 |
| FRX@2004-01-02 |  | -0.154% | -22.3% | 614 |
| CLR@2007-05-15 | CLR | -0.152% | -22.1% | 2482 |
| WLL@2004-01-02 | WLL | 0.143% | 20.7% | 1936 |
| JCP@2004-01-02 | JCP | 0.141% | 20.4% | 1350 |
| REGN@2004-01-02 | REGN | 0.131% | 19.0% | 2482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02280 | 55.4% | 1.2623% | 18.3% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01797 | -43.3% | 0.7778% | 11.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.01298 | -53.9% | 0.6992% | 10.1% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01575 | 40.2% | -0.6336% | -9.2% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01199 | 42.4% | 0.5090% | 7.4% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | -0.01053 | 48.3% | -0.5083% | -7.4% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01489 | 33.9% | -0.5054% | -7.3% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | -0.01538 | 32.4% | -0.4977% | -7.2% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | -0.01548 | -30.6% | 0.4731% | 6.9% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | -0.01570 | -29.1% | 0.4561% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 43% of the gross P&L (39% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.75% against 0.68%).
- Against the market: long side -0.54% a year (Sharpe -0.21), short side 1.21% (Sharpe 0.34; positive = its names lagged the market); long share -81%. Raw: long 3.87%, short -3.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.07% | -0.09 | 0.02 |
| mid | 66% | 0.45% | 0.25 | 0.24 |
| high | 43% | 0.29% | 0.12 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSAT@2004-01-02 | VSAT | -0.235% | -34.7% | 1484 |
| AMD@2004-01-02 | AMD | 0.228% | 33.6% | 1271 |
| MRNA@2018-12-07 | MRNA | 0.213% | 31.4% | 429 |
| XEC@2004-01-02 |  | 0.211% | 31.1% | 1748 |
| VRTX@2004-01-02 | VRTX | 0.187% | 27.7% | 1883 |
| ANR@2005-02-15 | ANR | 0.187% | 27.6% | 128 |
| AIG@2004-01-02 | AIG | -0.173% | -25.6% | 1884 |
| FCX@2004-01-02 | FCX | 0.167% | 24.6% | 1864 |
| BA@2004-01-02 | BA | 0.155% | 22.8% | 1884 |
| WDC@2004-01-02 | WDC | -0.137% | -20.2% | 1884 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02231 | 55.4% | 1.2350% | 18.3% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.02172 | -50.5% | 1.0965% | 16.2% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.02470 | 40.2% | -0.9936% | -14.7% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02645 | 35.5% | -0.9392% | -13.9% |  |
| 2020-03-24 | LTD@2004-01-02 | LB | -0.02232 | 39.0% | -0.8712% | -12.9% |  |
| 2020-03-16 | SQ@2015-11-19 | SQ | 0.02921 | -28.6% | -0.8343% | -12.3% |  |
| 2020-03-16 | DXC@2017-04-03 | DXC | -0.02867 | -28.3% | 0.8125% | 12.0% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.02377 | 33.9% | -0.8070% | -11.9% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.02078 | -38.2% | 0.7939% | 11.7% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.01942 | -40.4% | -0.7846% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.18 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **91,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
