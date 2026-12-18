# r2_fl28_rare_item_reaction_drift__level_xsfirm

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm minus the universe-only surprisal among the prior 231 sessions' filings; held sessions t0+1 .. t0+10 (is it the firm's own habit?).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 18% / 9% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.72 |
| residual Sharpe after momentum and reversal | 0.72 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.73 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.46 | -0.87 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.38 |
| Sharpe, gross, best-net half-life | 0.57 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.72** | 0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.72 | 0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.10 | 0.05 | 0.02 | -0.21 | 0.17 | 0.05 | 0.24 | 0.07 | -0.16 | -0.18 | 0.00 | -0.22 | 0.07 | 0.18 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.75 | -2.33% | 3.08% | 24.4% |
| 2 | -1.49 | 0.45 | -1.91% | 2.23% | 17.7% |
| 5 | -1.31 | 0.27 | -1.61% | 1.69% | 13.5% |
| 10 | -0.99 | 0.24 | -1.18% | 1.21% | 9.6% |
| 20 | -0.62 | 0.27 | -0.74% | 0.81% | 6.4% |
| 40 | -0.23 | 0.42 | -0.28% | 0.55% | 4.4% |
| 60 | 0.01 | 0.57 | 0.01% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.04 | -0.01 | -0.04 | -0.02 | -0.03 | -0.04 | -0.01 | -0.06 | -0.08 | -0.03 | 0.03 | 0.01 | 0.04 | 0.07 | 0.02 | 0.02 | 0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.48 | -2.51 | 0.48 | -2.51 | 0.59 | -0.15 |
| 2013 | 0.07 | 2.07 | -0.85 | 2.07 | -0.85 | 0.61 | -0.11 |
| 2014 | 0.22 | 0.57 | -2.78 | 0.57 | -2.78 | 0.63 | -0.02 |
| 2015 | -0.38 | 0.84 | -1.68 | 0.84 | -1.68 | 2.44 | 1.91 |
| 2016 | 0.06 | 0.63 | -2.11 | 0.63 | -2.11 | 0.00 | -0.58 |
| 2017 | -0.25 | -0.44 | -3.28 | -0.44 | -3.28 | 0.14 | -0.50 |
| 2018 | 0.13 | 0.00 | -2.36 | 0.00 | -2.36 | 1.75 | 1.17 |
| 2019 | -0.02 | 1.69 | -0.93 | 1.69 | -0.93 | -0.39 | -0.92 |
| 2020 | -0.03 | 1.28 | -0.55 | 1.28 | -0.55 | 0.52 | 0.02 |
| 2021 | 0.05 | 0.39 | -1.79 | 0.39 | -1.79 | -0.24 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 74% of the gross P&L (18% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.99% against 0.99%).
- Against the market: long side 0.25% a year (Sharpe 0.22), short side 0.81% (Sharpe 0.73; positive = its names lagged the market); long share 23%. Raw: long 8.06%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.20% | 0.23 | 0.31 |
| mid | 38% | 0.37% | 0.40 | 0.32 |
| high | 43% | 0.43% | 0.51 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -7.0% | 2285 |
| RUTH@2005-08-09 | RUTH | 0.057% | 5.7% | 756 |
| BLUE@2013-06-19 | BLUE | 0.054% | 5.4% | 1868 |
| SM@2004-01-02 | SM | -0.051% | -5.1% | 2307 |
| PBYI@2012-10-19 | PBYI | 0.051% | 5.1% | 1951 |
| MGNX@2013-10-10 | MGNX | 0.047% | 4.8% | 1742 |
| PATK@2004-01-02 | PATK | -0.046% | -4.6% | 1491 |
| PENN@2004-01-02 | PENN | 0.044% | 4.5% | 2517 |
| TGI@2004-01-02 | TGI | -0.044% | -4.4% | 2517 |
| FLR@2004-01-02 | FLR | 0.042% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00188 | 172.2% | -0.3244% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00209 | 130.4% | 0.2730% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 230.9% | 0.2695% | 2.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00282 | 81.4% | -0.2295% | -2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00216 | 103.9% | 0.2243% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1763% | -1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00217 | -81.2% | 0.1762% | 1.8% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00223 | -69.4% | 0.1548% | 1.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00181 | -85.4% | 0.1543% | 1.6% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00164 | 92.7% | -0.1522% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.12 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **23,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
