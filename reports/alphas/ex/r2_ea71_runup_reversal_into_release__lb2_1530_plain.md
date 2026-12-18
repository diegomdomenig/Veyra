# r2_ea71_runup_reversal_into_release__lb2_1530_plain

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 2 ending at 15:30 of t (the partial day t and t-1), W(2), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 27% / 24% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0097 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -7.06 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 68.9% |
| cost-model cost a year | 82.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.21% / 5.36% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.31.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.80 |
| residual Sharpe after momentum and reversal | 0.82 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.87 |
| rank IC x 100 | 0.34 | 0.39 |
| IC t-stat | 3.76 | 4.13 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.44 |
| Sharpe, gross, best-net half-life | 0.88 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.16 |
| best-net half-life | 0 | 5 |
| style R² | 0.02 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.82** | 0.01 | 0.19 | 0.01 |
| unsmoothed (h0) | 0.88 | 0.82 | 0.01 | 0.19 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.02 | 0.01 | -0.00 | 0.03 | 0.02 | -0.12 | 0.04 | 0.00 | 0.00 | 0.02 | -0.04 | 0.03 | 0.01 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.88 | -1.24% | 8.68% | 68.9% |
| 2 | -0.44 | 0.30 | -2.45% | 3.96% | 31.4% |
| 5 | -0.45 | 0.35 | -1.54% | 2.56% | 20.3% |
| 10 | -0.42 | 0.36 | -1.11% | 1.85% | 14.7% |
| 20 | -0.62 | -0.10 | -1.28% | 0.85% | 6.8% |
| 40 | -0.80 | -0.36 | -1.64% | 0.67% | 5.3% |
| 60 | -0.90 | -0.50 | -1.88% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.06 | 0.04 | -0.05 | -0.11 | -0.01 | -0.13 | -0.13 | -0.06 | 0.03 | 0.07 | 0.03 | 0.12 | -0.02 | -0.02 | -0.02 | -0.07 | -0.02 | -0.12 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.56 | 2.16 | 1.15 | 2.16 | 1.15 | 2.16 | 1.15 |
| 2014 | 0.55 | 0.56 | -0.83 | 0.56 | -0.83 | 0.56 | -0.83 |
| 2015 | 0.64 | 0.59 | -0.56 | 0.59 | -0.56 | 0.59 | -0.56 |
| 2016 | 0.30 | 0.76 | -0.24 | 0.76 | -0.24 | 0.76 | -0.24 |
| 2017 | 0.55 | 1.00 | -0.05 | 1.00 | -0.05 | 1.00 | -0.05 |
| 2018 | 0.16 | 0.71 | -0.38 | 0.71 | -0.38 | 0.71 | -0.38 |
| 2019 | -0.06 | -0.30 | -1.26 | -0.30 | -1.26 | -0.30 | -1.26 |
| 2020 | 0.47 | 2.24 | 1.23 | 2.24 | 1.23 | 2.24 | 1.23 |
| 2021 | -0.07 | 0.72 | -0.47 | 0.72 | -0.47 | 0.72 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 52% of the gross P&L (27% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 7.78% against 7.57%).
- Against the market: long side 2.21% a year (Sharpe 0.33), short side 5.36% (Sharpe 0.83; positive = its names lagged the market); long share 29%. Raw: long 7.27%, short 0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 3.29% | 0.55 | 0.17 |
| mid | 19% | 1.45% | 0.30 | 0.16 |
| high | 37% | 2.83% | 0.65 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.548% | 7.2% | 77 |
| METH@2004-01-09 | MEI | 0.509% | 6.7% | 64 |
| GCO@2004-01-02 | GCO | 0.470% | 6.2% | 79 |
| AMBA@2012-10-10 | AMBA | -0.394% | -5.2% | 111 |
| COUP@2016-10-06 | COUP | -0.394% | -5.2% | 43 |
| DKS@2004-01-02 | DKS | 0.375% | 5.0% | 95 |
| BURL@2013-10-02 | BURL | 0.373% | 4.9% | 62 |
| LE@2014-04-07 | LE | -0.364% | -4.8% | 36 |
| STGS@2004-01-02 | SSI | 0.354% | 4.7% | 38 |
| ZAGG@2009-11-10 | ZAGG | 0.344% | 4.5% | 69 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.09082 | 43.1% | 3.9112% | 5.2% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.06031 | 47.2% | -2.8476% | -3.8% |  |
| 2019-05-31 | ZUO@2018-04-12 | ZUO | 0.09344 | -29.7% | -2.7750% | -3.7% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.06678 | 39.2% | 2.6206% | 3.5% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | -0.08450 | -30.2% | 2.5508% | 3.4% |  |
| 2019-09-05 | REVG@2017-01-27 | REVG | 0.09806 | -24.3% | -2.3848% | -3.2% |  |
| 2013-12-18 | JBL@2004-01-02 | JBL | -0.11514 | -20.5% | 2.3647% | 3.1% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.13686 | -17.3% | 2.3615% | 3.1% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | -0.05434 | -40.9% | 2.2230% | 2.9% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.09634 | 21.8% | -2.1026% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.35 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **70,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
