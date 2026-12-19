# r2_in80_dual_insider_relative__w21

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 21 (short hold); score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 804% / 28% / -279% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / -0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.15 |
| residual Sharpe after momentum and reversal | 0.12 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.33 |
| rank IC x 100 | 0.13 | -0.14 |
| IC t-stat | 1.00 | -1.33 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.47 |
| Sharpe, gross, best-net half-life | -0.47 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.12** | -0.08 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.07 | 0.12 | -0.08 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.14 | -0.15 | -0.01 | 0.04 | 0.00 | -0.39 | -0.02 | -0.20 | -0.09 | 0.21 | 0.21 | 0.16 | 0.23 | -0.18 | 0.21 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.07 | -2.40% | 2.27% | 18.0% |
| 2 | -1.03 | 0.01 | -1.80% | 1.56% | 12.4% |
| 5 | -1.05 | -0.15 | -1.69% | 1.19% | 9.5% |
| 10 | -1.14 | -0.37 | -1.68% | 0.89% | 7.1% |
| 20 | -1.10 | -0.46 | -1.55% | 0.65% | 5.1% |
| 40 | -0.98 | -0.46 | -1.37% | 0.48% | 3.8% |
| 60 | -0.94 | -0.47 | -1.33% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.06 | 0.06 | 0.05 | 0.11 | 0.15 | 0.17 | 0.15 | 0.20 | 0.14 | 0.11 | 0.21 | 0.22 | 0.19 | 0.13 | 0.11 | 0.10 | 0.10 | 0.11 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.28 | -1.27 | 0.28 | -1.27 | 0.07 | -0.52 |
| 2013 | -0.23 | 1.12 | -0.93 | 1.12 | -0.93 | -0.89 | -1.50 |
| 2014 | 0.63 | -0.51 | -1.88 | -0.51 | -1.88 | -1.09 | -1.45 |
| 2015 | 0.48 | 0.47 | -0.99 | 0.47 | -0.99 | -1.54 | -2.03 |
| 2016 | 0.01 | 1.36 | -0.10 | 1.36 | -0.10 | -0.05 | -0.60 |
| 2017 | 0.27 | -0.14 | -1.96 | -0.14 | -1.96 | 1.06 | 0.48 |
| 2018 | -0.12 | 0.28 | -1.19 | 0.28 | -1.19 | -0.25 | -0.81 |
| 2019 | 0.10 | 0.15 | -1.32 | 0.15 | -1.32 | -0.39 | -0.83 |
| 2020 | -0.19 | -0.12 | -1.25 | -0.12 | -1.25 | -0.86 | -1.24 |
| 2021 | -0.01 | -1.15 | -2.15 | -1.15 | -2.15 | -0.18 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 804% of the gross P&L (28% of the absolute contributions); top 10 names: -279%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.49% against 0.13%).
- Against the market: long side 0.29% a year (Sharpe 0.19), short side -0.16% (Sharpe -0.11; positive = its names lagged the market); long share 224%. Raw: long 8.16%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | 0.15% | 0.13 | 0.24 |
| mid | -46% | -0.06% | -0.05 | 0.32 |
| high | 28% | 0.04% | 0.03 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.155% | -122.7% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.142% | -112.4% | 2014 |
| LCC@2005-09-27 | AAL | -0.097% | -76.9% | 2516 |
| GEVA@2011-11-04 |  | -0.097% | -76.8% | 669 |
| MED@2004-01-02 | MED | -0.082% | -64.7% | 2517 |
| AXK@2004-01-02 | AXDX | 0.082% | 64.6% | 1302 |
| CNSL@2005-07-22 | CNSL | 0.072% | 57.3% | 1865 |
| BBBY@2004-01-02 | BBBY | 0.064% | 50.9% | 2496 |
| ZFGN@2014-06-19 | ZFGN | 0.062% | 49.5% | 251 |
| AAVL@2014-07-31 | ADVM | -0.061% | -48.2% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00797 | 134.8% | -1.0745% | -85.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00365 | 281.1% | -1.0263% | -81.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00731 | 92.7% | -0.6774% | -53.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00510 | 112.2% | -0.5718% | -45.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00906 | -62.3% | -0.5647% | -44.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00766 | 67.9% | -0.5199% | -41.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00812 | -60.0% | 0.4871% | 38.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00795 | -50.7% | 0.4029% | 32.0% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | 0.00789 | -45.4% | -0.3579% | -28.4% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00789 | -44.3% | 0.3494% | 27.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.11 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **88,545**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
