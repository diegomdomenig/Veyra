# r2_an32_pt_rev_own_prev__xown

As main with the stock's own 42-session log return through t-1 regressed out per session over the live names (the revision orthogonal to the price move).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 23% / 3% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 4.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 4.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.66 |
| residual Sharpe after momentum and reversal | 0.43 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.66 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 4.16 | 3.50 |
| P&L t-stat, gross, unsmoothed | 2.20 | 2.27 |
| Sharpe, gross, best-net half-life | 0.51 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.42 |
| best-net half-life | 60 | 20 |
| style R² | 0.60 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.43** | 0.54 | 0.14 | 0.24 |
| unsmoothed (h0) | 0.63 | 0.43 | 0.54 | 0.14 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.10 | 0.15 | 0.04 | -0.06 | -0.01 | 0.75 | -0.05 | 0.37 | 0.09 | -0.33 | -0.31 | -0.22 | -0.22 | 0.23 | 0.60 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.63 | 0.69% | 2.27% | 18.1% |
| 2 | 0.16 | 0.49 | 0.79% | 1.31% | 10.4% |
| 5 | 0.17 | 0.45 | 0.76% | 1.01% | 8.0% |
| 10 | 0.19 | 0.44 | 0.81% | 0.80% | 6.4% |
| 20 | 0.28 | 0.50 | 1.10% | 0.63% | 5.0% |
| 40 | 0.32 | 0.52 | 1.23% | 0.50% | 4.0% |
| 60 | 0.33 | 0.51 | 1.23% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.24 | 0.20 | 0.23 | 0.24 | 0.24 | 0.23 | 0.24 | 0.22 | 0.22 | 0.24 | 0.23 | 0.22 | 0.20 | 0.23 | 0.21 | 0.22 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.74 | 0.77 | 1.74 | 0.77 | 1.28 | 1.03 |
| 2013 | 0.54 | 1.98 | 1.12 | 1.98 | 1.12 | 1.65 | 1.39 |
| 2014 | 0.16 | 0.08 | -0.53 | 0.08 | -0.53 | 0.75 | 0.48 |
| 2015 | 0.31 | 1.95 | 1.44 | 1.95 | 1.44 | 1.34 | 1.16 |
| 2016 | -0.19 | -1.31 | -1.76 | -1.31 | -1.76 | -1.38 | -1.56 |
| 2017 | -0.07 | -0.07 | -0.38 | -0.07 | -0.38 | 1.14 | 0.95 |
| 2018 | 0.27 | 1.44 | 0.82 | 1.44 | 0.82 | 0.24 | 0.05 |
| 2019 | 0.11 | 0.26 | -0.34 | 0.26 | -0.34 | -0.91 | -1.07 |
| 2020 | 0.61 | 1.68 | 1.15 | 1.68 | 1.15 | 0.78 | 0.64 |
| 2021 | 0.48 | 1.30 | 0.69 | 1.30 | 0.69 | 1.31 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -3% of the gross P&L (23% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 3.09% against 3.22%).
- Against the market: long side 2.72% a year (Sharpe 0.68), short side 0.52% (Sharpe 0.13; positive = its names lagged the market); long share 84%. Raw: long 10.58%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.15% | -0.08 | 0.15 |
| mid | 53% | 1.71% | 0.64 | 0.30 |
| high | 51% | 1.66% | 0.41 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KITE@2014-06-20 | KITE | -1.012% | -31.5% | 87 |
| ALNY@2004-05-28 | ALNY | 0.584% | 18.1% | 1286 |
| ATW@2004-01-02 | ATW | -0.354% | -11.0% | 471 |
| MNK@2013-07-01 | MNK | 0.333% | 10.3% | 252 |
| ESPR@2013-06-26 | ESPR | 0.311% | 9.7% | 649 |
| ZYNE@2015-08-05 | ZYNE | -0.262% | -8.1% | 126 |
| SM@2004-01-02 | SM | 0.254% | 7.9% | 907 |
| AMD@2004-01-02 | AMD | 0.234% | 7.3% | 1078 |
| SOLR@2008-07-24 |  | -0.225% | -7.0% | 241 |
| ZGNX@2010-11-23 | ZGNX | 0.222% | 6.9% | 255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-28 | KITE@2014-06-20 | KITE | -0.20483 | 28.0% | -5.7357% | -17.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.09152 | 51.7% | 4.7323% | 14.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.07244 | -35.5% | 2.5718% | 8.0% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.18871 | 11.0% | 2.0728% | 6.4% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.21860 | 6.8% | 1.4818% | 4.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01108 | 114.4% | -1.2670% | -3.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.02309 | 52.5% | -1.2125% | -3.8% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.04549 | -26.1% | 1.1857% | 3.7% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.11195 | 10.4% | -1.1672% | -3.6% |  |
| 2017-04-10 | SPWRA@2008-09-30 | SPWR | -0.08082 | 14.3% | -1.1527% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.38 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **91,345**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
