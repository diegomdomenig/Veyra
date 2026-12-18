# r2_nw4_overnight_news_gap_drift__ox_1530_z2_h5

NW2's main on overnight news only: a non-LIST article of any channel in the OVN slot (not earnings) and |z1530[t]| >= 2; z1530[t] at row t, then the full-day z[t] held to t+4, gated.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 15% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 20.5% |
| cost-model cost a year | 11.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.70% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.67 |
| residual Sharpe after momentum and reversal | 0.82 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.74 |
| rank IC x 100 | 0.01 | 0.00 |
| IC t-stat | 0.17 | 0.04 |
| P&L t-stat, gross, unsmoothed | 1.93 | 2.20 |
| Sharpe, gross, best-net half-life | 0.47 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.10 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.82** | 0.11 | -0.65 | 0.06 |
| unsmoothed (h0) | 0.61 | 0.82 | 0.11 | -0.65 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.18 | -0.02 | 0.05 | 0.01 | -0.08 | 0.08 | 0.34 | -0.03 | 0.07 | -0.04 | -0.07 | -0.03 | -0.07 | -0.05 | 0.14 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.61 | -3.36% | 9.17% | 72.8% |
| 2 | -0.19 | 0.56 | -1.21% | 4.48% | 35.5% |
| 5 | -0.13 | 0.47 | -0.62% | 2.58% | 20.5% |
| 10 | -0.34 | 0.16 | -1.23% | 1.57% | 12.5% |
| 20 | -0.45 | -0.04 | -1.36% | 0.99% | 7.8% |
| 40 | -0.40 | -0.04 | -1.01% | 0.65% | 5.2% |
| 60 | -0.38 | -0.05 | -0.92% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.05 | 0.03 | 0.03 | -0.00 | -0.10 | -0.04 | -0.10 | -0.06 | -0.06 | -0.08 | -0.01 | 0.05 | 0.04 | 0.08 | -0.05 | -0.05 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.79 | -0.52 | 0.79 | -0.52 | 0.24 | -0.61 |
| 2013 | 0.18 | 1.45 | -0.04 | 1.45 | -0.04 | 1.86 | 0.91 |
| 2014 | -0.26 | -0.24 | -1.56 | -0.24 | -1.56 | -0.54 | -1.33 |
| 2015 | 0.04 | -0.94 | -1.98 | -0.94 | -1.98 | 0.18 | -0.60 |
| 2016 | -0.28 | 0.19 | -0.71 | 0.19 | -0.71 | -0.10 | -0.72 |
| 2017 | -0.06 | 1.73 | 0.66 | 1.73 | 0.66 | 1.45 | 0.78 |
| 2018 | -0.30 | -1.89 | -3.16 | -1.89 | -3.16 | -1.85 | -2.62 |
| 2019 | 0.25 | 2.94 | 2.00 | 2.94 | 2.00 | 2.04 | 1.48 |
| 2020 | 0.43 | 1.26 | 0.69 | 1.26 | 0.69 | 0.03 | -0.30 |
| 2021 | 0.15 | 0.56 | -0.07 | 0.56 | -0.07 | 1.18 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 53% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 6.28% against 6.03%).
- Against the market: long side 3.22% a year (Sharpe 0.45), short side 2.84% (Sharpe 0.38; positive = its names lagged the market); long share 53%. Raw: long 9.19%, short -3.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.45% | 0.08 | 0.24 |
| mid | 38% | 2.30% | 0.37 | 0.31 |
| high | 55% | 3.29% | 0.55 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.628% | -10.4% | 21 |
| RETA@2016-05-26 | RETA | 0.574% | 9.5% | 32 |
| AVII@2004-01-02 | SRPT | -0.473% | -7.8% | 181 |
| BIIB@2004-01-02 | BIIB | 0.471% | 7.8% | 180 |
| BLOX@2012-04-20 | BLOX | -0.436% | -7.2% | 25 |
| CLVS@2011-11-16 | CLVS | 0.417% | 6.9% | 109 |
| HRTX@2014-01-23 | HRTX | -0.403% | -6.7% | 100 |
| ACAD@2004-05-27 | ACAD | -0.387% | -6.4% | 123 |
| RUN@2015-08-05 | RUN | 0.382% | 6.3% | 38 |
| VVUS@2004-01-02 | VVUS | 0.379% | 6.3% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.11910 | 44.0% | 5.2372% | 8.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.10097 | -49.7% | -5.0163% | -8.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.06302 | 67.9% | 4.2774% | 7.1% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.18267 | 22.0% | -4.0203% | -6.7% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.08497 | 35.7% | -3.0303% | -5.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.03138 | 95.2% | 2.9880% | 5.0% |  |
| 2019-07-09 | ACIA@2016-05-13 | ACIA | 0.07676 | 35.1% | 2.6911% | 4.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04411 | 57.0% | 2.5142% | 4.2% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | -0.13383 | 18.0% | -2.4108% | -4.0% |  |
| 2018-08-02 | HABT@2014-11-20 | HABT | 0.10701 | 21.7% | 2.3206% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **45,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
