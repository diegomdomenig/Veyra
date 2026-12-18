# r2_fl28_rare_item_reaction_drift__level_xam

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; annual-meeting filings left out (a 5.07 on t0-5 .. t0); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 20% / 10% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.67% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 1.07 |
| residual Sharpe after momentum and reversal | 0.96 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.06 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 0.79 | 0.79 |
| P&L t-stat, gross, unsmoothed | 3.23 | 3.49 |
| Sharpe, gross, best-net half-life | 0.63 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.96** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.01 | 0.96 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.08 | 0.09 | 0.00 | -0.16 | 0.15 | 0.05 | 0.21 | 0.07 | -0.13 | -0.13 | 0.02 | -0.16 | 0.04 | 0.12 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.01 | -1.99% | 3.14% | 24.9% |
| 2 | -1.25 | 0.62 | -1.69% | 2.27% | 18.0% |
| 5 | -1.17 | 0.38 | -1.48% | 1.72% | 13.6% |
| 10 | -0.90 | 0.31 | -1.09% | 1.22% | 9.7% |
| 20 | -0.52 | 0.36 | -0.62% | 0.81% | 6.4% |
| 40 | -0.15 | 0.50 | -0.18% | 0.55% | 4.3% |
| 60 | 0.06 | 0.63 | 0.08% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.01 | 0.05 | -0.01 | 0.01 | -0.04 | -0.01 | -0.00 | -0.07 | -0.06 | -0.02 | 0.02 | -0.03 | 0.01 | -0.01 | 0.00 | -0.03 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.64 | -3.52 | -0.64 | -3.52 | 0.21 | -0.48 |
| 2013 | 0.08 | 2.50 | -0.58 | 2.50 | -0.58 | 0.14 | -0.59 |
| 2014 | 0.53 | 1.12 | -2.06 | 1.12 | -2.06 | 0.24 | -0.43 |
| 2015 | 0.01 | 1.31 | -1.48 | 1.31 | -1.48 | 2.10 | 1.59 |
| 2016 | -0.30 | 0.90 | -1.51 | 0.90 | -1.51 | 0.50 | -0.05 |
| 2017 | -0.28 | 0.52 | -2.12 | 0.52 | -2.12 | -0.46 | -1.15 |
| 2018 | 0.15 | 0.73 | -1.70 | 0.73 | -1.70 | 1.92 | 1.34 |
| 2019 | 0.41 | 1.67 | -0.81 | 1.67 | -0.81 | -0.48 | -1.02 |
| 2020 | -0.16 | 0.81 | -0.89 | 0.81 | -0.89 | 0.92 | 0.43 |
| 2021 | 0.33 | 1.42 | -0.68 | 1.42 | -0.68 | 0.66 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 55% of the gross P&L (20% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.32% against 1.40%).
- Against the market: long side 0.21% a year (Sharpe 0.18), short side 1.23% (Sharpe 1.01; positive = its names lagged the market); long share 15%. Raw: long 8.05%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.48% | 0.53 | 0.30 |
| mid | 20% | 0.28% | 0.29 | 0.32 |
| high | 46% | 0.65% | 0.77 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.092% | 6.5% | 2285 |
| SM@2004-01-02 | SM | -0.067% | -4.8% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.065% | 4.6% | 1951 |
| BLUE@2013-06-19 | BLUE | 0.063% | 4.5% | 1868 |
| NAV@2004-01-02 |  | -0.050% | -3.6% | 2411 |
| BPMC@2015-04-30 | BPMC | -0.049% | -3.5% | 1300 |
| PENN@2004-01-02 | PENN | 0.048% | 3.4% | 2517 |
| RUTH@2005-08-09 | RUTH | 0.044% | 3.2% | 756 |
| X@2004-01-02 | X | -0.044% | -3.2% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.043% | 3.1% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00184 | 230.9% | -0.4255% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00199 | 172.2% | 0.3434% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00209 | 130.4% | 0.2727% | 1.9% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00308 | 81.4% | -0.2509% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00185 | 134.8% | 0.2499% | 1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00227 | 103.9% | 0.2358% | 1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00220 | 92.7% | 0.2042% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00195 | 96.0% | -0.1873% | -1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00219 | -81.2% | 0.1779% | 1.3% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00196 | 87.7% | 0.1721% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.11 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **24,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
