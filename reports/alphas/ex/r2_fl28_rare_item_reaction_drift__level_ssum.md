# r2_fl28_rare_item_reaction_drift__level_ssum

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's summed item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 19% / 12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.99 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.64 |
| residual Sharpe after momentum and reversal | 0.46 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.64 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 0.91 | 0.73 |
| P&L t-stat, gross, unsmoothed | 1.79 | 2.11 |
| Sharpe, gross, best-net half-life | 0.05 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.46** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.46 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.07 | 0.07 | -0.01 | -0.11 | 0.14 | 0.01 | 0.13 | 0.07 | -0.09 | -0.08 | 0.04 | -0.07 | 0.02 | 0.06 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.99 | 0.55 | -2.71% | 3.21% | 25.4% |
| 2 | -1.91 | 0.10 | -2.46% | 2.34% | 18.6% |
| 5 | -1.88 | -0.19 | -2.28% | 1.80% | 14.3% |
| 10 | -1.63 | -0.30 | -1.91% | 1.30% | 10.3% |
| 20 | -1.27 | -0.29 | -1.48% | 0.89% | 7.1% |
| 40 | -0.85 | -0.12 | -1.01% | 0.61% | 4.8% |
| 60 | -0.57 | 0.05 | -0.69% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.03 | -0.02 | 0.01 | -0.04 | -0.00 | -0.02 | 0.02 | 0.02 | 0.04 | 0.03 | 0.09 | 0.16 | 0.13 | 0.14 | 0.12 | 0.13 | 0.15 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.21 | -3.16 | -0.21 | -3.16 | -0.02 | -0.75 |
| 2013 | 0.01 | 1.01 | -2.19 | 1.01 | -2.19 | 0.41 | -0.40 |
| 2014 | 0.50 | 1.26 | -1.75 | 1.26 | -1.75 | -0.04 | -0.74 |
| 2015 | -0.19 | 0.73 | -1.95 | 0.73 | -1.95 | 1.54 | 0.97 |
| 2016 | 0.04 | 0.75 | -1.84 | 0.75 | -1.84 | -0.52 | -1.10 |
| 2017 | -0.18 | -0.19 | -3.08 | -0.19 | -3.08 | -2.04 | -2.77 |
| 2018 | 0.15 | -0.31 | -2.96 | -0.31 | -2.96 | 0.18 | -0.48 |
| 2019 | 0.17 | 0.49 | -2.08 | 0.49 | -2.08 | -0.69 | -1.30 |
| 2020 | 0.13 | 0.60 | -1.11 | 0.60 | -1.11 | 0.52 | -0.01 |
| 2021 | 0.09 | 1.38 | -1.01 | 1.38 | -1.01 | 0.52 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 96% of the gross P&L (19% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.73% against 0.75%).
- Against the market: long side 0.11% a year (Sharpe 0.09), short side 0.71% (Sharpe 0.65; positive = its names lagged the market); long share 13%. Raw: long 7.92%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.19% | -0.22 | 0.30 |
| mid | 64% | 0.48% | 0.52 | 0.32 |
| high | 62% | 0.46% | 0.58 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.076% | 10.1% | 2285 |
| OMI@2004-01-02 | OMI | -0.064% | -8.5% | 2367 |
| BLUE@2013-06-19 | BLUE | 0.063% | 8.3% | 1868 |
| X@2004-01-02 | X | -0.060% | -8.0% | 2517 |
| SM@2004-01-02 | SM | -0.057% | -7.5% | 2307 |
| MGNX@2013-10-10 | MGNX | -0.051% | -6.8% | 1742 |
| RUTH@2005-08-09 | RUTH | 0.048% | 6.4% | 756 |
| PBYI@2012-10-19 | PBYI | 0.046% | 6.1% | 1951 |
| AMC@2013-12-18 | AMC | 0.044% | 5.9% | 1491 |
| PENN@2004-01-02 | PENN | 0.043% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00137 | 230.9% | -0.3160% | -4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00181 | 172.2% | 0.3118% | 4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00188 | 130.4% | -0.2446% | -3.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00290 | 81.4% | -0.2361% | -3.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00213 | 103.9% | 0.2208% | 2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00133 | 134.8% | 0.1791% | 2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00217 | -81.2% | 0.1758% | 2.3% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00191 | 87.7% | 0.1679% | 2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00171 | 96.0% | 0.1643% | 2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00173 | 92.7% | 0.1607% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **23,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
