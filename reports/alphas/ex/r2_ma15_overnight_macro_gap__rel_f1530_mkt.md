# r2_ma15_overnight_macro_gap__rel_f1530_mkt

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__rel_f1530`` with the un-demeaned exposures, market (and style) neutral.

Family MA, catalogue idea MA15; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.17 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.63.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.58 |
| residual Sharpe after momentum and reversal | 0.44 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.58 |
| rank IC x 100 | 0.22 | 0.47 |
| IC t-stat | 0.72 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.77 |
| Sharpe, gross, best-net half-life | 0.34 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 60 | 10 |
| style R² | 0.23 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.44** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.44 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | 0.12 | -0.04 | 0.05 | 0.03 | 0.29 | 0.06 | 0.27 | 0.00 | -0.21 | -0.29 | -0.32 | -0.27 | 0.19 | 0.23 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.17 | 0.44 | -4.79% | 5.37% | 42.6% |
| 2 | -1.52 | 0.06 | -3.85% | 3.80% | 30.1% |
| 5 | -0.55 | 0.16 | -1.59% | 1.79% | 14.2% |
| 10 | -0.20 | 0.35 | -0.56% | 1.29% | 10.2% |
| 20 | -0.07 | 0.36 | -0.20% | 0.95% | 7.5% |
| 40 | -0.01 | 0.36 | -0.03% | 0.71% | 5.7% |
| 60 | 0.01 | 0.34 | 0.02% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.21 | -0.06 | -0.16 | 0.12 | 0.15 | 0.08 | -0.07 | 0.36 | 0.10 | -0.19 | -0.32 | 0.39 | -0.64 | 0.12 | 0.11 | -0.06 | 0.07 | 0.29 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 0.87 | -4.76 | 0.87 | -4.76 | 0.68 | 0.14 |
| 2013 | 0.61 | 0.55 | -5.47 | 0.55 | -5.47 | 1.09 | 0.58 |
| 2014 | 0.09 | 0.34 | -4.22 | 0.34 | -4.22 | 1.01 | 0.68 |
| 2015 | 2.57 | 2.21 | -1.11 | 2.21 | -1.11 | 0.88 | 0.68 |
| 2016 | -0.58 | -0.32 | -3.06 | -0.32 | -3.06 | -2.00 | -2.23 |
| 2017 | -0.65 | -0.37 | -4.60 | -0.37 | -4.60 | 0.01 | -0.41 |
| 2018 | -0.24 | -0.24 | -4.94 | -0.24 | -4.94 | 0.78 | 0.35 |
| 2019 | -0.77 | -0.81 | -4.10 | -0.81 | -4.10 | 0.28 | -0.06 |
| 2020 | 0.63 | 1.35 | -0.89 | 1.35 | -0.89 | 1.57 | 1.28 |
| 2021 | -0.26 | 0.24 | -4.14 | 0.24 | -4.14 | -0.28 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.64% against 0.64%).
- Against the market: long side 0.09% a year (Sharpe 0.10), short side 0.55% (Sharpe 0.70; positive = its names lagged the market); long share 14%. Raw: long 1.46%, short -0.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.15% | 0.30 | 0.07 |
| mid | 23% | 0.15% | 0.26 | 0.08 |
| high | 53% | 0.34% | 0.42 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAWW@2006-05-31 | AAWW | -0.021% | -3.3% | 589 |
| NVAX@2004-01-02 | NVAX | -0.018% | -2.9% | 233 |
| STRP@2013-08-01 | STRP | 0.017% | 2.7% | 53 |
| TCBI@2004-01-02 | TCBI | 0.017% | 2.7% | 589 |
| SUM@2015-03-12 | SUM | -0.016% | -2.6% | 277 |
| INSU@2004-01-02 | AEGN | 0.016% | 2.5% | 531 |
| TRGP@2010-12-07 | TRGP | 0.016% | 2.5% | 523 |
| DRQ@2004-01-02 | DRQ | 0.015% | 2.4% | 589 |
| MCS@2004-01-02 | MCS | 0.015% | 2.4% | 184 |
| PENN@2004-01-02 | PENN | 0.015% | 2.3% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1413% | 2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00108 | 114.4% | 0.1232% | 1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1074% | -1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00121 | -84.5% | -0.1021% | -1.6% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00102 | 98.0% | -0.1001% | -1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00122 | 67.9% | 0.0825% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00053 | 145.0% | -0.0764% | -1.2% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00195 | 37.3% | 0.0727% | 1.1% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00101 | 71.9% | 0.0724% | 1.1% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | -0.00125 | 51.2% | -0.0642% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.32 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **25,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
