# r2_fl28_rare_item_reaction_drift__level_z

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10; z-transformed.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 21% / -10% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 1.00 |
| residual Sharpe after momentum and reversal | 0.88 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.00 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.08 | 0.17 |
| P&L t-stat, gross, unsmoothed | 3.04 | 3.20 |
| Sharpe, gross, best-net half-life | 0.58 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.88** | 0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.94 | 0.88 | 0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.10 | 0.09 | -0.00 | -0.16 | 0.16 | 0.07 | 0.18 | 0.08 | -0.12 | -0.12 | 0.02 | -0.14 | 0.04 | 0.12 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.94 | -2.13% | 3.27% | 26.0% |
| 2 | -1.22 | 0.57 | -1.73% | 2.29% | 18.1% |
| 5 | -1.15 | 0.30 | -1.55% | 1.70% | 13.5% |
| 10 | -0.92 | 0.20 | -1.19% | 1.20% | 9.5% |
| 20 | -0.58 | 0.24 | -0.74% | 0.80% | 6.3% |
| 40 | -0.19 | 0.41 | -0.25% | 0.53% | 4.2% |
| 60 | 0.05 | 0.58 | 0.07% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | -0.09 | -0.08 | -0.12 | -0.08 | -0.06 | -0.03 | -0.05 | -0.08 | -0.06 | -0.05 | 0.05 | 0.05 | 0.07 | 0.07 | 0.07 | 0.06 | 0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.31 | -3.34 | -0.31 | -3.34 | -0.21 | -0.84 |
| 2013 | 0.05 | 1.58 | -1.35 | 1.58 | -1.35 | 0.30 | -0.36 |
| 2014 | 0.63 | 1.33 | -1.68 | 1.33 | -1.68 | 0.36 | -0.23 |
| 2015 | -0.33 | 1.13 | -1.40 | 1.13 | -1.40 | 2.11 | 1.64 |
| 2016 | 0.03 | 0.37 | -1.89 | 0.37 | -1.89 | 0.31 | -0.20 |
| 2017 | -0.22 | 0.38 | -2.27 | 0.38 | -2.27 | -1.31 | -1.96 |
| 2018 | 0.17 | 0.43 | -1.88 | 0.43 | -1.88 | 1.90 | 1.36 |
| 2019 | 0.00 | 0.81 | -1.63 | 0.81 | -1.63 | -0.77 | -1.26 |
| 2020 | -0.29 | 1.61 | -0.09 | 1.61 | -0.09 | 1.10 | 0.63 |
| 2021 | 0.16 | 1.81 | -0.37 | 1.81 | -0.37 | 1.12 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 79% of the gross P&L (21% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.36% against 1.39%).
- Against the market: long side 0.61% a year (Sharpe 0.48), short side 0.87% (Sharpe 0.68; positive = its names lagged the market); long share 41%. Raw: long 8.40%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.42% | 0.45 | 0.30 |
| mid | 24% | 0.33% | 0.32 | 0.32 |
| high | 46% | 0.64% | 0.70 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.088% | -6.4% | 2307 |
| BLUE@2013-06-19 | BLUE | 0.074% | 5.3% | 1868 |
| NAV@2004-01-02 |  | -0.069% | -5.0% | 2411 |
| PBYI@2012-10-19 | PBYI | 0.067% | 4.8% | 1951 |
| RUTH@2005-08-09 | RUTH | 0.065% | 4.7% | 756 |
| OMI@2004-01-02 | OMI | -0.063% | -4.6% | 2367 |
| X@2004-01-02 | X | -0.062% | -4.5% | 2517 |
| ACTG@2004-01-02 | ACTG | 0.062% | 4.5% | 1007 |
| AXSM@2015-11-19 | AXSM | -0.062% | -4.5% | 695 |
| PATK@2004-01-02 | PATK | -0.059% | -4.3% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00224 | 172.2% | 0.3853% | 2.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00340 | 103.9% | 0.3533% | 2.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00411 | 81.4% | -0.3342% | -2.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00329 | 70.5% | -0.2324% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00286 | 76.3% | -0.2183% | -1.6% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00368 | 56.9% | -0.2094% | -1.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00365 | 57.0% | 0.2080% | 1.5% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00422 | -48.9% | 0.2062% | 1.5% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | 0.00356 | -57.0% | -0.2027% | -1.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00244 | 81.6% | -0.1990% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.17 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **24,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
