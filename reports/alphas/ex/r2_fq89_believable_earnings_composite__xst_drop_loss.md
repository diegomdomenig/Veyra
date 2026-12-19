# r2_fq89_believable_earnings_composite__xst_drop_loss

__xst without the loss frequency: CBOP / A_lag, cash backing and -serial special items, at least 2 present.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 5.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 5.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.45 |
| residual Sharpe after momentum and reversal | 0.89 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.53 |
| rank IC x 100 | 0.56 | 0.60 |
| IC t-stat | 5.60 | 4.98 |
| P&L t-stat, gross, unsmoothed | 2.71 | 1.41 |
| Sharpe, gross, best-net half-life | 0.89 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.23 |
| best-net half-life | 0 | 0 |
| style R² | 0.53 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.89** | 0.24 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.89 | 0.89 | 0.24 | -0.03 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | 0.17 | 0.06 | -0.01 | 0.02 | 0.49 | 0.06 | 0.42 | 0.05 | -0.37 | -0.49 | -0.28 | -0.44 | 0.37 | 0.53 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.89 | 1.12% | 0.35% | 2.8% |
| 2 | 0.54 | 0.83 | 1.04% | 0.30% | 2.4% |
| 5 | 0.51 | 0.79 | 0.98% | 0.28% | 2.2% |
| 10 | 0.49 | 0.77 | 0.94% | 0.27% | 2.2% |
| 20 | 0.50 | 0.76 | 0.94% | 0.26% | 2.1% |
| 40 | 0.52 | 0.79 | 0.99% | 0.26% | 2.0% |
| 60 | 0.55 | 0.82 | 1.04% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.53 | 0.52 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.48 | 0.48 | 0.48 | 0.47 | 0.47 | 0.47 | 0.47 | 0.48 | 0.47 | 0.47 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.21 | -0.67 | -0.21 | -0.67 | -0.21 | -0.67 |
| 2013 | -0.04 | -0.56 | -1.07 | -0.56 | -1.07 | -0.56 | -1.07 |
| 2014 | 0.96 | 1.69 | 1.27 | 1.69 | 1.27 | 1.69 | 1.27 |
| 2015 | 0.90 | 2.35 | 2.03 | 2.35 | 2.03 | 2.35 | 2.03 |
| 2016 | -0.00 | -0.87 | -1.16 | -0.87 | -1.16 | -0.87 | -1.16 |
| 2017 | 0.81 | 1.67 | 1.31 | 1.67 | 1.31 | 1.67 | 1.31 |
| 2018 | 1.22 | 3.18 | 2.85 | 3.18 | 2.85 | 3.18 | 2.85 |
| 2019 | -0.05 | -0.87 | -1.20 | -0.87 | -1.20 | -0.87 | -1.20 |
| 2020 | 0.50 | 0.78 | 0.55 | 0.78 | 0.55 | 0.78 | 0.55 |
| 2021 | 0.98 | 1.78 | 1.49 | 1.78 | 1.49 | 1.78 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.88% against 1.72%).
- Against the market: long side 1.15% a year (Sharpe 0.77), short side 0.55% (Sharpe 0.52; positive = its names lagged the market); long share 68%. Raw: long 9.02%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.46% | 0.55 | 0.31 |
| mid | 37% | 0.64% | 0.72 | 0.33 |
| high | 36% | 0.62% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -3.9% | 2285 |
| CD@2004-01-02 | CAR | 0.053% | 3.1% | 2517 |
| IMMU@2004-01-02 |  | 0.047% | 2.7% | 926 |
| NVDA@2004-01-02 | NVDA | 0.046% | 2.7% | 2517 |
| MED@2004-01-02 | MED | 0.045% | 2.6% | 2465 |
| UBNT@2011-10-14 | UI | 0.044% | 2.6% | 2307 |
| EXAS@2004-01-02 | EXAS | -0.042% | -2.5% | 2469 |
| DXCM@2005-04-14 | DXCM | 0.042% | 2.4% | 2480 |
| AMBA@2012-10-10 | AMBA | 0.041% | 2.4% | 2078 |
| FTNT@2009-11-18 | FTNT | 0.039% | 2.3% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2116% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1686% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00106 | 145.0% | -0.1541% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1467% | -0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00146 | 99.8% | 0.1458% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00117 | 121.7% | -0.1423% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00110 | 124.5% | -0.1364% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00079 | 170.8% | -0.1357% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1348% | -0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00144 | -92.8% | 0.1331% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.56 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **90,113**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
