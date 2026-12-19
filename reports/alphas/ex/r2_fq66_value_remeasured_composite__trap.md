# r2_fq66_value_remeasured_composite__trap

The main score with FQ52's trap filter: names in the cheap half (score > 0) whose believable-earnings percentile is below 0.3 set to 0 (variant d).

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 11% / -77% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.12 |
| residual Sharpe after momentum and reversal | 0.40 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.18 |
| rank IC x 100 | 0.00 | 0.25 |
| IC t-stat | 0.02 | 1.08 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.36 |
| Sharpe, gross, best-net half-life | 0.09 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.80 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.40** | -0.59 | 0.05 | 0.44 |
| unsmoothed (h0) | 0.09 | 0.40 | -0.59 | 0.05 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.42 | -0.03 | 0.08 | -0.14 | -0.62 | -0.04 | -0.51 | 0.05 | 0.47 | 0.47 | 0.61 | 0.43 | -0.42 | 0.80 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.09 | -0.49% | 0.61% | 4.8% |
| 2 | -0.13 | 0.03 | -0.52% | 0.38% | 3.0% |
| 5 | -0.16 | -0.02 | -0.65% | 0.33% | 2.6% |
| 10 | -0.19 | -0.05 | -0.77% | 0.30% | 2.4% |
| 20 | -0.22 | -0.09 | -0.89% | 0.29% | 2.3% |
| 40 | -0.25 | -0.12 | -1.01% | 0.28% | 2.2% |
| 60 | -0.26 | -0.13 | -1.03% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.02 | -0.04 | -0.06 | -0.06 | -0.06 | -0.07 | -0.08 | -0.09 | -0.10 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.70 | 0.26 | 0.70 | 0.26 | 0.70 | 0.26 |
| 2013 | 0.61 | 0.77 | 0.33 | 0.77 | 0.33 | 0.77 | 0.33 |
| 2014 | 0.62 | 0.20 | -0.15 | 0.20 | -0.15 | 0.20 | -0.15 |
| 2015 | -0.49 | -0.45 | -0.67 | -0.45 | -0.67 | -0.45 | -0.67 |
| 2016 | 1.21 | 2.25 | 2.01 | 2.25 | 2.01 | 2.25 | 2.01 |
| 2017 | -0.32 | -1.13 | -1.39 | -1.13 | -1.39 | -1.13 | -1.39 |
| 2018 | -0.60 | -0.72 | -0.98 | -0.72 | -0.98 | -0.72 | -0.98 |
| 2019 | -0.78 | -0.20 | -0.40 | -0.20 | -0.40 | -0.20 | -0.40 |
| 2020 | -1.69 | -1.20 | -1.33 | -1.20 | -1.33 | -1.20 | -1.33 |
| 2021 | 1.09 | 1.76 | 1.60 | 1.76 | 1.60 | 1.76 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 81% of the gross P&L (11% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.53% against 0.37%).
- Against the market: long side 0.62% a year (Sharpe 0.34), short side -0.24% (Sharpe -0.09; positive = its names lagged the market); long share 166%. Raw: long 8.50%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 277% | 1.02% | 0.75 | 0.30 |
| mid | -130% | -0.48% | -0.27 | 0.33 |
| high | -47% | -0.17% | -0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.057% | -15.4% | 2479 |
| TSLA@2010-06-29 | TSLA | -0.055% | -15.1% | 2478 |
| MPWR@2004-11-19 | MPWR | -0.048% | -13.1% | 2468 |
| DDS@2004-01-02 | DDS | 0.047% | 12.7% | 2517 |
| WST@2004-01-02 | WST | -0.044% | -12.0% | 2517 |
| POOL@2004-01-02 | POOL | -0.042% | -11.5% | 2517 |
| PODD@2007-05-15 | PODD | -0.042% | -11.4% | 2477 |
| HEES@2006-01-31 | HEES | 0.042% | 11.4% | 2412 |
| DPZ@2004-07-13 | DPZ | -0.042% | -11.4% | 2477 |
| IMMU@2004-01-02 |  | -0.042% | -11.3% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3103% | -8.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2611% | -7.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00116 | 168.1% | -0.1949% | -5.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00189 | 87.7% | 0.1656% | 4.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1600% | -4.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00132 | 114.4% | -0.1510% | -4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1322% | -3.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00146 | 83.0% | 0.1213% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00069 | 172.2% | -0.1193% | -3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00118 | 98.0% | -0.1154% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | -0.11 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **78,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
