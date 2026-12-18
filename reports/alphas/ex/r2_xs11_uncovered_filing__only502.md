# r2_xs11_uncovered_filing__only502

As main, only filings whose only hard item is 5.02.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.13 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.12 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 23% / 12% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.14 | -0.14 |
| residual Sharpe after momentum and reversal | 0.13 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.20 |
| rank IC x 100 | -0.00 | -0.02 |
| IC t-stat | -0.09 | -0.54 |
| P&L t-stat, gross, unsmoothed | -0.44 | -0.46 |
| Sharpe, gross, best-net half-life | 0.15 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **0.13** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.00 | -0.03 | -0.19 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.05 | 0.02 | 0.02 | -0.11 | 0.13 | 0.00 | 0.03 | 0.08 | -0.08 | -0.02 | -0.01 | 0.00 | 0.04 | 0.04 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.14 | -5.19% | 4.33% | 34.4% |
| 2 | -0.85 | -0.09 | -3.20% | 2.62% | 20.8% |
| 5 | -0.69 | -0.03 | -2.15% | 1.81% | 14.4% |
| 10 | -0.51 | 0.08 | -1.30% | 1.26% | 10.0% |
| 20 | -0.37 | 0.15 | -0.78% | 0.84% | 6.6% |
| 40 | -0.30 | 0.16 | -0.54% | 0.58% | 4.6% |
| 60 | -0.29 | 0.15 | -0.50% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.00 | -0.02 | 0.01 | 0.01 | -0.01 | 0.01 | 0.03 | 0.04 | 0.03 | 0.07 | 0.06 | 0.06 | 0.05 | 0.03 | 0.03 | 0.03 | 0.01 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.18 | -1.72 | -1.14 | -2.19 | -0.58 | -1.08 |
| 2013 | -0.04 | -0.38 | -0.94 | 0.18 | -1.21 | -0.47 | -1.01 |
| 2014 | 0.14 | -0.33 | -0.82 | 0.60 | -0.58 | -0.64 | -1.11 |
| 2015 | 0.02 | 1.39 | 0.93 | -0.88 | -1.95 | 0.98 | 0.53 |
| 2016 | 0.05 | -0.11 | -0.54 | 1.25 | 0.24 | -0.00 | -0.42 |
| 2017 | -0.00 | 0.94 | 0.34 | -0.07 | -1.39 | 0.98 | 0.42 |
| 2018 | -0.13 | 0.58 | 0.10 | -1.42 | -2.60 | 0.65 | 0.19 |
| 2019 | 0.15 | 0.08 | -0.39 | -1.17 | -2.25 | 0.07 | -0.37 |
| 2020 | -0.09 | -0.22 | -0.63 | -0.01 | -0.76 | -0.20 | -0.58 |
| 2021 | 0.08 | 0.70 | 0.31 | 0.99 | 0.03 | 0.57 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 31% of the gross P&L (23% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.20% against 0.29%).
- Against the market: long side -0.05% a year (Sharpe -0.04), short side 0.33% (Sharpe 0.23; positive = its names lagged the market); long share -17%. Raw: long 7.83%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | 0.47% | 0.39 | 0.36 |
| mid | -85% | -0.24% | -0.19 | 0.34 |
| high | 21% | 0.06% | 0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.321% | -111.8% | 251 |
| TRNE@2019-05-03 | DM | 0.098% | 34.2% | 224 |
| URGN@2017-05-04 | URGN | 0.096% | 33.3% | 293 |
| TEN@2004-01-02 | TEN | -0.093% | -32.2% | 2172 |
| TSE@2014-06-12 | TSE | 0.068% | 23.7% | 1470 |
| TRGP@2010-12-07 | TRGP | 0.067% | 23.4% | 2517 |
| BLCM@2014-12-18 | BLCM | -0.064% | -22.2% | 714 |
| LPSN@2004-01-02 | LPSN | 0.061% | 21.2% | 2241 |
| BCEI@2011-12-15 |  | 0.061% | 21.1% | 1443 |
| REGI@2012-01-19 | REGI | 0.060% | 20.9% | 2080 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.02830 | 31.8% | -0.9010% | -31.4% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | -0.02879 | 24.8% | -0.7139% | -24.9% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.02933 | 23.4% | -0.6873% | -23.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01150 | -48.4% | -0.5573% | -19.4% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00731 | -71.8% | 0.5255% | 18.3% |  |
| 2021-01-08 | MARA@2014-07-28 | MARA | -0.02816 | 18.0% | -0.5076% | -17.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00944 | 50.6% | -0.4772% | -16.6% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01114 | 42.4% | -0.4723% | -16.5% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00900 | -50.3% | 0.4531% | 15.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00391 | 112.4% | 0.4396% | 15.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -44% of the gross P&L (15% of the absolute contributions); top 10 names: 200%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.30% against -0.61%).
- Against the market: long side -0.91% a year (Sharpe -0.28), short side 0.30% (Sharpe 0.10; positive = its names lagged the market); long share 149%. Raw: long 6.97%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -218% | 1.33% | 0.46 | 0.37 |
| mid | 286% | -1.75% | -0.59 | 0.34 |
| high | 32% | -0.20% | -0.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.239% | 38.9% | 105 |
| NABI@2004-01-02 | VXRT | -0.233% | 38.0% | 44 |
| VVI@2004-01-02 | VVI | 0.230% | -37.5% | 285 |
| GDOT@2010-07-22 | GDOT | -0.225% | 36.7% | 300 |
| MARA@2014-07-28 | MARA | -0.225% | 36.7% | 26 |
| ACAD@2004-05-27 | ACAD | 0.219% | -35.8% | 297 |
| AERI@2013-10-25 | AERI | -0.219% | 35.6% | 104 |
| AAVL@2014-07-31 | ADVM | -0.190% | 31.0% | 187 |
| NBIX@2004-01-02 | NBIX | -0.183% | 29.9% | 225 |
| CEMP@2012-02-03 | CEMP | -0.161% | 26.2% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.02765 | -57.8% | -1.5977% | 26.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.02509 | -63.6% | -1.5966% | 26.1% |  |
| 2016-07-20 | ZFGN@2014-06-19 | ZFGN | 0.02231 | -52.0% | -1.1603% | 18.9% |  |
| 2020-05-14 | CTMX@2015-10-08 | CTMX | 0.02997 | -36.1% | -1.0815% | 17.7% |  |
| 2012-05-01 | PFCB@2004-01-02 | PFCB | 0.03371 | 29.7% | 1.0012% | -16.3% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.02555 | -38.8% | 0.9909% | -16.2% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01685 | 58.4% | -0.9842% | 16.1% |  |
| 2016-08-09 | W@2014-10-02 | W | 0.04940 | -19.6% | -0.9675% | 15.8% |  |
| 2019-08-08 | GDOT@2010-07-22 | GDOT | 0.02281 | -42.0% | -0.9577% | 15.6% |  |
| 2019-08-09 | PUMP@2017-03-17 | PUMP | 0.03608 | -26.5% | -0.9549% | 15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **15,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
