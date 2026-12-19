# r2_fq83_knn_peer_value_gap

Median ln(EV / gross profit) of the 20 nearest firms (other CIKs) in a space of 11 z-scored fundamentals (size, margins, SG&A and R&D intensity, revenue growth, asset mix, leverage, turnover, capex intensity), formed monthly, less the firm's own; daily EV at the previous close; ex-financials (variant a).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 197% / 12% / -151% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.20 |
| residual Sharpe after momentum and reversal | 0.48 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.18 |
| rank IC x 100 | -0.42 | -0.59 |
| IC t-stat | -2.46 | -2.79 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.63 |
| Sharpe, gross, best-net half-life | 0.16 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.48** | -0.48 | 0.09 | 0.49 |
| unsmoothed (h0) | 0.16 | 0.48 | -0.48 | 0.09 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.32 | -0.05 | 0.07 | -0.01 | -0.68 | -0.09 | -0.49 | -0.04 | 0.39 | 0.44 | 0.46 | 0.41 | -0.32 | 0.69 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.16 | -0.39% | 0.63% | 5.0% |
| 2 | -0.13 | 0.07 | -0.42% | 0.40% | 3.1% |
| 5 | -0.18 | 0.01 | -0.56% | 0.34% | 2.7% |
| 10 | -0.21 | -0.03 | -0.67% | 0.31% | 2.5% |
| 20 | -0.22 | -0.05 | -0.70% | 0.30% | 2.4% |
| 40 | -0.25 | -0.07 | -0.76% | 0.29% | 2.3% |
| 60 | -0.26 | -0.09 | -0.80% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.44 | -0.46 | -0.47 | -0.47 | -0.48 | -0.48 | -0.49 | -0.50 | -0.49 | -0.50 | -0.50 | -0.52 | -0.52 | -0.53 | -0.53 | -0.54 | -0.55 | -0.55 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.80 | 0.38 | 0.80 | 0.38 | 0.80 | 0.38 |
| 2013 | 0.34 | 1.14 | 0.67 | 1.14 | 0.67 | 1.14 | 0.67 |
| 2014 | 0.27 | 0.66 | 0.27 | 0.66 | 0.27 | 0.66 | 0.27 |
| 2015 | -1.12 | -0.55 | -0.89 | -0.55 | -0.89 | -0.55 | -0.89 |
| 2016 | 0.69 | 2.19 | 1.86 | 2.19 | 1.86 | 2.19 | 1.86 |
| 2017 | -0.79 | -0.94 | -1.28 | -0.94 | -1.28 | -0.94 | -1.28 |
| 2018 | -1.21 | -1.16 | -1.46 | -1.16 | -1.46 | -1.16 | -1.46 |
| 2019 | -1.22 | -0.39 | -0.65 | -0.39 | -0.65 | -0.39 | -0.65 |
| 2020 | -1.34 | -0.74 | -0.93 | -0.74 | -0.93 | -0.74 | -0.93 |
| 2021 | 0.15 | 1.54 | 1.33 | 1.54 | 1.33 | 1.54 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 197% of the gross P&L (12% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.48% against 0.49%).
- Against the market: long side 1.34% a year (Sharpe 0.87), short side -0.85% (Sharpe -0.32; positive = its names lagged the market); long share 271%. Raw: long 9.22%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | 0.96% | 0.85 | 0.32 |
| mid | -28% | -0.14% | -0.08 | 0.33 |
| high | -68% | -0.33% | -0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.127% | -25.9% | 544 |
| TSLA@2010-06-29 | TSLA | -0.073% | -14.9% | 2477 |
| CVNA@2017-04-28 | CVNA | -0.072% | -14.6% | 883 |
| DXCM@2005-04-14 | DXCM | -0.070% | -14.3% | 2476 |
| UBNT@2011-10-14 | UI | -0.070% | -14.1% | 2287 |
| POOL@2004-01-02 | POOL | -0.068% | -13.8% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.066% | -13.4% | 2455 |
| LULU@2007-07-30 | LULU | -0.066% | -13.3% | 2517 |
| AAON@2004-01-02 | AAON | -0.065% | -13.2% | 2455 |
| EXAS@2004-01-02 | EXAS | -0.065% | -13.2% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00332 | 151.2% | -0.5026% | -10.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00221 | 172.2% | -0.3798% | -7.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00252 | 99.8% | -0.2518% | -5.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00221 | 85.3% | 0.1886% | 3.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00240 | -73.5% | 0.1764% | 3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1755% | 3.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00448 | 38.4% | -0.1721% | -3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00175 | 97.6% | -0.1707% | -3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00130 | 130.0% | 0.1694% | 3.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00184 | 87.7% | 0.1611% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.52 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **80,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
