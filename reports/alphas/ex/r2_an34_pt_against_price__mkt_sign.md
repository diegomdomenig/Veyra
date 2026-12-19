# r2_an34_pt_against_price__mkt_sign

As mkt with x = sign(dT).

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 13% / 30% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0104 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 3.61% |
| daily turnover | 9.7% |
| cost-model cost a year | 7.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 3.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 62% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.72 |
| residual Sharpe after momentum and reversal | 0.80 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 3.02 | 3.04 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.40 |
| Sharpe, gross, best-net half-life | 0.88 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.53 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.80** | 0.14 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.88 | 0.80 | 0.14 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | 0.11 | -0.03 | 0.03 | 0.04 | 0.13 | -0.03 | 0.06 | 0.00 | -0.08 | -0.07 | -0.05 | -0.06 | 0.07 | 0.03 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 0.88 | 3.61% | 1.23% | 9.7% |
| 2 | 0.54 | 0.73 | 2.87% | 0.86% | 6.9% |
| 5 | 0.49 | 0.66 | 2.49% | 0.70% | 5.6% |
| 10 | 0.21 | 0.37 | 1.05% | 0.59% | 4.7% |
| 20 | -0.20 | -0.06 | -0.89% | 0.47% | 3.7% |
| 40 | -0.30 | -0.16 | -1.24% | 0.40% | 3.2% |
| 60 | -0.24 | -0.09 | -0.90% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.19 | 0.17 | 0.15 | 0.11 | 0.12 | 0.14 | 0.10 | 0.11 | 0.11 | 0.09 | 0.06 | 0.07 | 0.08 | 0.05 | 0.05 | 0.05 | 0.05 | 0.08 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.01 | -0.19 | 0.01 | -0.19 | 0.01 | -0.19 |
| 2013 | 0.11 | 1.03 | 0.67 | 1.03 | 0.67 | 1.03 | 0.67 |
| 2014 | 0.13 | 2.25 | 2.01 | 2.25 | 2.01 | 2.25 | 2.01 |
| 2015 | 0.24 | 0.94 | 0.72 | 0.94 | 0.72 | 0.94 | 0.72 |
| 2016 | 0.14 | 0.26 | 0.07 | 0.26 | 0.07 | 0.26 | 0.07 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.12 | -1.19 | -1.42 | -1.19 | -1.42 | -1.19 | -1.42 |
| 2019 | 0.01 | -0.48 | -0.78 | -0.48 | -0.78 | -0.48 | -0.78 |
| 2020 | 0.50 | 2.20 | 1.88 | 2.20 | 1.88 | 2.20 | 1.88 |
| 2021 | 0.29 | 1.87 | 1.59 | 1.87 | 1.59 | 1.87 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 34% of the gross P&L (13% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 4.65% against 4.99%).
- Against the market: long side 1.57% a year (Sharpe 0.35), short side 3.44% (Sharpe 0.85; positive = its names lagged the market); long share 31%. Raw: long 8.00%, short -3.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.89% | 0.39 | 0.09 |
| mid | 72% | 3.57% | 0.95 | 0.17 |
| high | 11% | 0.53% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | 0.818% | 16.4% | 41 |
| AERI@2013-10-25 | AERI | -0.495% | -9.9% | 145 |
| AUXL@2004-07-23 | AUXL | 0.356% | 7.1% | 41 |
| FB@2012-05-18 | FB | 0.325% | 6.5% | 335 |
| CLR@2007-05-15 | CLR | 0.296% | 5.9% | 175 |
| EXPE@2005-08-09 | EXPE | -0.235% | -4.7% | 126 |
| VIR@2019-10-11 | VIR | 0.230% | 4.6% | 124 |
| CLF@2004-01-02 | CLF | -0.219% | -4.4% | 203 |
| FANG@2012-10-12 | FANG | 0.208% | 4.2% | 379 |
| HTZ@2006-11-16 | HTZ | 0.207% | 4.1% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.08098 | 44.9% | 3.6351% | 7.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.04527 | 74.3% | 3.3647% | 6.8% |  |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.14499 | -16.9% | 2.4447% | 4.9% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.05431 | -40.0% | 2.1704% | 4.4% |  |
| 2014-09-18 | ZONA@2004-01-02 | RPRX | -0.09283 | -21.7% | 2.0109% | 4.0% |  |
| 2015-10-08 | AERI@2013-10-25 | AERI | 0.13306 | -11.6% | -1.5466% | -3.1% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.03451 | 42.6% | 1.4718% | 3.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02354 | 61.9% | 1.4570% | 2.9% |  |
| 2015-05-04 | AERI@2013-10-25 | AERI | -0.08565 | 16.5% | -1.4168% | -2.8% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.04556 | 30.5% | 1.3910% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.19 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **92,255**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
