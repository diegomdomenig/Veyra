# r2_fl28_rare_item_reaction_drift__level

FL28 diagnostic: the rarity rank alone, u - 0.5 summed over non-earnings 8-Ks (no reaction), held sessions t0+1 .. t0+10: do rare-item filers drift up and routine ones down whatever the reaction?.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 18% / 3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 1.12 |
| residual Sharpe after momentum and reversal | 1.05 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 1.11 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.70 | 0.98 |
| P&L t-stat, gross, unsmoothed | 3.44 | 3.57 |
| Sharpe, gross, best-net half-life | 0.55 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.05** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.09 | 1.05 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.08 | 0.08 | 0.01 | -0.17 | 0.15 | 0.07 | 0.19 | 0.08 | -0.12 | -0.13 | 0.02 | -0.17 | 0.04 | 0.12 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 1.09 | -1.94% | 3.15% | 25.0% |
| 2 | -1.31 | 0.66 | -1.69% | 2.30% | 18.2% |
| 5 | -1.28 | 0.34 | -1.58% | 1.75% | 13.9% |
| 10 | -1.02 | 0.24 | -1.22% | 1.26% | 10.0% |
| 20 | -0.65 | 0.27 | -0.78% | 0.86% | 6.8% |
| 40 | -0.27 | 0.41 | -0.33% | 0.58% | 4.6% |
| 60 | -0.04 | 0.55 | -0.05% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | -0.03 | -0.04 | -0.08 | -0.05 | -0.06 | -0.05 | -0.06 | -0.08 | -0.09 | -0.05 | -0.01 | -0.02 | 0.01 | 0.02 | 0.04 | 0.03 | -0.02 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.10 | -3.15 | -0.10 | -3.15 | 0.04 | -0.68 |
| 2013 | 0.03 | 1.83 | -1.37 | 1.83 | -1.37 | 0.17 | -0.59 |
| 2014 | 0.45 | 1.59 | -1.77 | 1.59 | -1.77 | 0.20 | -0.50 |
| 2015 | -0.11 | 1.52 | -1.35 | 1.52 | -1.35 | 2.23 | 1.70 |
| 2016 | -0.06 | 0.90 | -1.55 | 0.90 | -1.55 | 0.37 | -0.21 |
| 2017 | -0.30 | 0.38 | -2.44 | 0.38 | -2.44 | -0.93 | -1.64 |
| 2018 | 0.26 | 0.80 | -1.68 | 0.80 | -1.68 | 1.72 | 1.10 |
| 2019 | 0.25 | 1.23 | -1.33 | 1.23 | -1.33 | -0.59 | -1.17 |
| 2020 | 0.04 | 0.90 | -0.87 | 0.90 | -0.87 | 0.91 | 0.41 |
| 2021 | 0.25 | 2.11 | -0.14 | 2.11 | -0.14 | 0.67 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 76% of the gross P&L (18% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.39% against 1.46%).
- Against the market: long side 0.56% a year (Sharpe 0.49), short side 0.97% (Sharpe 0.88; positive = its names lagged the market); long share 36%. Raw: long 8.37%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.52% | 0.60 | 0.31 |
| mid | 18% | 0.26% | 0.29 | 0.32 |
| high | 47% | 0.68% | 0.85 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.089% | 6.1% | 2285 |
| SM@2004-01-02 | SM | -0.063% | -4.3% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.063% | 4.3% | 1951 |
| BLUE@2013-06-19 | BLUE | 0.054% | 3.7% | 1868 |
| NAV@2004-01-02 |  | -0.047% | -3.2% | 2411 |
| X@2004-01-02 | X | -0.044% | -3.0% | 2517 |
| CRC@2014-12-01 | CRC | -0.043% | -2.9% | 943 |
| ZGNX@2010-11-23 | ZGNX | 0.042% | 2.9% | 1574 |
| RUTH@2005-08-09 | RUTH | 0.042% | 2.8% | 756 |
| OMI@2004-01-02 | OMI | -0.041% | -2.8% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00194 | 172.2% | 0.3346% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3069% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00197 | 130.4% | 0.2564% | 1.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00300 | 81.4% | -0.2437% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00178 | 134.8% | 0.2402% | 1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00223 | 103.9% | 0.2316% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00214 | 92.7% | 0.1988% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00187 | 96.0% | -0.1797% | -1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00216 | -81.2% | 0.1753% | 1.2% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00191 | 87.7% | 0.1673% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.11 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **23,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
