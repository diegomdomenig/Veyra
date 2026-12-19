# r2_an34_pt_against_price__sign

As main with x = sign(dT) (no weight on the size of the price move).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.24 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.35 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 37% / -7% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 6.6% |
| cost-model cost a year | 4.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.47% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.43 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.43 |
| residual Sharpe after momentum and reversal | 0.24 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.44 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.63 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.62 | 1.23 |
| Sharpe, gross, best-net half-life | 0.31 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.28 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.31 | **0.24** | 0.14 | 0.09 | 0.01 |
| unsmoothed (h0) | 0.18 | 0.12 | 0.13 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.07 | 0.00 | 0.01 | -0.02 | 0.10 | -0.06 | 0.05 | -0.02 | -0.03 | -0.03 | -0.01 | -0.03 | 0.02 | 0.02 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.18 | -0.64% | 1.60% | 12.7% |
| 2 | 0.10 | 0.28 | 0.65% | 1.08% | 8.6% |
| 5 | 0.16 | 0.31 | 1.04% | 0.83% | 6.6% |
| 10 | 0.12 | 0.25 | 0.74% | 0.67% | 5.3% |
| 20 | -0.16 | -0.03 | -0.83% | 0.52% | 4.1% |
| 40 | -0.24 | -0.10 | -1.13% | 0.45% | 3.6% |
| 60 | -0.11 | 0.03 | -0.49% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.02 | 0.03 | 0.05 | 0.02 | 0.01 | 0.03 | 0.03 | 0.04 | 0.03 | 0.06 | 0.08 | 0.07 | -0.01 | -0.02 | 0.02 | 0.04 | 0.08 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.81 | -0.93 | -0.24 | -0.45 | -0.81 | -0.93 |
| 2013 | 0.20 | 0.76 | 0.54 | 0.76 | 0.39 | 0.76 | 0.54 |
| 2014 | -0.26 | 0.81 | 0.69 | -0.35 | -0.71 | 0.81 | 0.69 |
| 2015 | -0.01 | -0.13 | -0.25 | -0.08 | -0.30 | -0.13 | -0.25 |
| 2016 | -0.18 | -0.44 | -0.55 | -0.80 | -1.01 | -0.44 | -0.55 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.05 | -0.13 | -0.27 | -0.84 | -1.05 | -0.13 | -0.27 |
| 2019 | -0.17 | -0.49 | -0.74 | -0.62 | -1.05 | -0.49 | -0.74 |
| 2020 | 0.25 | 0.84 | 0.59 | 0.95 | 0.57 | 0.84 | 0.59 |
| 2021 | 0.23 | 1.86 | 1.61 | 1.80 | 1.49 | 1.86 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.31

- Top 1% of name-days: 11% of the gross P&L (37% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.07% against 2.03%).
- Against the market: long side 2.47% a year (Sharpe 0.46), short side -0.45% (Sharpe -0.09; positive = its names lagged the market); long share 122%. Raw: long 8.64%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.11% | 0.42 | 0.09 |
| mid | 95% | 1.92% | 0.39 | 0.18 |
| high | -49% | -1.00% | -0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.802% | 39.5% | 147 |
| AUXL@2004-07-23 |  | 0.680% | 33.5% | 99 |
| FB@2012-05-18 | FB | 0.640% | 31.5% | 1136 |
| TKMR@2010-11-15 | TKMR | -0.504% | -24.9% | 93 |
| AERI@2013-10-25 | AERI | -0.486% | -24.0% | 621 |
| PXD@2004-01-02 | PXD | -0.467% | -23.0% | 869 |
| ICPT@2012-10-11 | ICPT | -0.422% | -20.8% | 864 |
| SGY@2004-01-02 | SGY | -0.391% | -19.3% | 172 |
| CLR@2007-05-15 | CLR | 0.386% | 19.0% | 932 |
| PLCM@2004-01-02 | PLCM | -0.386% | -19.0% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.13961 | 44.9% | 6.2667% | 30.9% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.08228 | 57.2% | -4.7062% | -23.2% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.10069 | -40.0% | 4.0238% | 19.9% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.07663 | 50.0% | -3.8345% | -18.9% |  |
| 2015-10-07 | TTPH@2013-03-20 | TTPH | -0.23002 | 11.5% | -2.6509% | -13.1% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.10449 | -21.7% | 2.2635% | 11.2% |  |
| 2015-09-28 | TTPH@2013-03-20 | TTPH | -0.16225 | -13.3% | 2.1549% | 10.6% |  |
| 2012-04-05 | PLCM@2004-01-02 | PLCM | 0.10797 | -20.0% | -2.1546% | -10.6% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.06763 | 29.6% | 2.0025% | 9.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03167 | 61.9% | 1.9608% | 9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -1% of the gross P&L (15% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 1.00% against 1.10%).
- Against the market: long side 1.19% a year (Sharpe 0.23), short side -0.09% (Sharpe -0.02; positive = its names lagged the market); long share 109%. Raw: long 7.06%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.37% | -0.15 | 0.08 |
| mid | 76% | 0.84% | 0.20 | 0.16 |
| high | 58% | 0.64% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.846% | -76.7% | 133 |
| CLR@2007-05-15 | CLR | 0.505% | 45.8% | 153 |
| FB@2012-05-18 | FB | 0.488% | 44.2% | 332 |
| TLRY@2018-07-19 | TLRY | 0.426% | 38.7% | 102 |
| SGY@2004-01-02 | SGY | -0.406% | -36.8% | 66 |
| RHAT@2004-01-02 | RHT | -0.379% | -34.3% | 314 |
| TTPH@2013-03-20 | TTPH | 0.347% | 31.4% | 13 |
| VIR@2019-10-11 | VIR | 0.340% | 30.8% | 124 |
| MXWL@2004-01-02 | MXWL | 0.291% | 26.4% | 41 |
| FANG@2012-10-12 | FANG | 0.250% | 22.7% | 305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.07279 | 74.3% | 5.4098% | 49.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.07566 | 45.4% | -3.4337% | -31.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.04780 | 50.0% | -2.3920% | -21.7% |  |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | -0.16201 | -13.5% | 2.1834% | 19.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03257 | 61.9% | 2.0160% | 18.3% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.05009 | -40.0% | 2.0017% | 18.2% |  |
| 2015-09-24 | TTPH@2013-03-20 | TTPH | -0.22762 | -8.6% | 1.9578% | 17.8% |  |
| 2019-08-02 | BL@2016-10-28 | BL | -0.05939 | 31.7% | -1.8804% | -17.1% |  |
| 2015-09-10 | TTPH@2013-03-20 | TTPH | -0.15755 | -11.9% | 1.8760% | 17.0% |  |
| 2014-11-28 | CLR@2007-05-15 | CLR | -0.08588 | -19.9% | 1.7101% | 15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **91,961**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
