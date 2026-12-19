# r2_an35_pt_breadth__dir

As main on the names with a live directional item only (R + C > 0).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 16% / 51% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0071 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.53 |
| residual Sharpe after momentum and reversal | 0.68 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.53 |
| rank IC x 100 | 0.42 | 0.49 |
| IC t-stat | 3.85 | 3.85 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.62 |
| Sharpe, gross, best-net half-life | 0.66 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.68** | 0.54 | -0.06 | 0.43 |
| unsmoothed (h0) | 0.71 | 0.68 | 0.54 | -0.06 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.17 | 0.04 | -0.03 | -0.03 | 0.84 | -0.04 | 0.36 | 0.20 | -0.38 | -0.34 | -0.30 | -0.26 | 0.28 | 0.78 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.71 | 0.96% | 1.45% | 11.5% |
| 2 | 0.27 | 0.61 | 0.99% | 1.01% | 8.0% |
| 5 | 0.25 | 0.54 | 0.92% | 0.82% | 6.5% |
| 10 | 0.28 | 0.54 | 0.99% | 0.67% | 5.3% |
| 20 | 0.35 | 0.57 | 1.22% | 0.53% | 4.2% |
| 40 | 0.44 | 0.63 | 1.59% | 0.42% | 3.4% |
| 60 | 0.49 | 0.66 | 1.78% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.39 | 0.37 | 0.39 | 0.40 | 0.43 | 0.43 | 0.42 | 0.39 | 0.38 | 0.39 | 0.38 | 0.39 | 0.42 | 0.41 | 0.41 | 0.42 | 0.43 | 0.44 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.02 | -0.63 | -0.02 | -0.63 | 0.32 | 0.11 |
| 2013 | 0.86 | 2.06 | 1.40 | 2.06 | 1.40 | 1.62 | 1.37 |
| 2014 | 0.38 | 0.89 | 0.20 | 0.89 | 0.20 | 0.94 | 0.64 |
| 2015 | 0.47 | 1.41 | 0.87 | 1.41 | 0.87 | 1.15 | 0.95 |
| 2016 | -0.25 | -1.05 | -1.61 | -1.05 | -1.61 | -0.83 | -1.07 |
| 2017 | 0.07 | 1.62 | 1.28 | 1.62 | 1.28 | 1.01 | 0.81 |
| 2018 | 0.51 | 1.26 | 0.73 | 1.26 | 0.73 | 1.45 | 1.28 |
| 2019 | 0.40 | -0.41 | -0.88 | -0.41 | -0.88 | -0.62 | -0.78 |
| 2020 | 0.69 | 0.33 | -0.01 | 0.33 | -0.01 | 0.58 | 0.47 |
| 2021 | 0.92 | 0.99 | 0.53 | 0.99 | 0.53 | 1.52 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 25% of the gross P&L (16% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.38% against 2.67%).
- Against the market: long side 1.94% a year (Sharpe 0.75), short side 0.72% (Sharpe 0.28; positive = its names lagged the market); long share 73%. Raw: long 9.82%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.40% | 0.40 | 0.13 |
| mid | 33% | 0.89% | 0.49 | 0.29 |
| high | 52% | 1.38% | 0.51 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.220% | 8.3% | 315 |
| KITE@2014-06-20 | KITE | 0.166% | 6.2% | 210 |
| FSLR@2006-11-17 | FSLR | 0.163% | 6.1% | 1538 |
| NVDA@2004-01-02 | NVDA | 0.153% | 5.7% | 2027 |
| CENX@2004-01-02 | CENX | 0.138% | 5.2% | 578 |
| AMD@2004-01-02 | AMD | 0.113% | 4.2% | 1117 |
| SEDG@2015-03-26 | SEDG | 0.113% | 4.2% | 823 |
| SHOP@2015-05-21 | SHOP | 0.100% | 3.7% | 932 |
| SAVE@2011-05-26 | SAVE | 0.098% | 3.7% | 1709 |
| SOLR@2008-07-24 |  | 0.093% | 3.5% | 229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.04944 | -35.5% | 1.7554% | 6.6% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.07300 | 22.9% | -1.6686% | -6.3% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.04243 | -34.1% | -1.4456% | -5.4% |  |
| 2017-07-14 | CARA@2014-01-31 | CARA | -0.14088 | 10.1% | -1.4239% | -5.3% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.05407 | 20.8% | 1.1241% | 4.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.03560 | 28.0% | 0.9967% | 3.7% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01742 | 52.5% | 0.9149% | 3.4% |  |
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.03920 | 20.3% | 0.7976% | 3.0% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.03645 | 21.2% | -0.7732% | -2.9% |  |
| 2017-08-07 | CARA@2014-01-31 | CARA | -0.08721 | -8.6% | 0.7525% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.37 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **92,535**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
