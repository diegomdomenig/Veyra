# r2_fl28_rare_item_reaction_drift__level_gated

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+10; only names with a live event ranked (others neutral).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.72 |
| residual Sharpe after momentum and reversal | 0.68 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.71 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 2.91 | 2.85 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.41 |
| Sharpe, gross, best-net half-life | 0.69 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.68** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.68 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.10 | 0.09 | -0.00 | -0.16 | 0.19 | 0.06 | 0.19 | 0.08 | -0.13 | -0.13 | 0.01 | -0.15 | 0.05 | 0.13 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.73 | -2.83% | 4.01% | 31.8% |
| 2 | -1.08 | 0.52 | -1.91% | 2.59% | 20.5% |
| 5 | -0.89 | 0.42 | -1.41% | 1.83% | 14.5% |
| 10 | -0.62 | 0.40 | -0.91% | 1.24% | 9.9% |
| 20 | -0.30 | 0.46 | -0.41% | 0.80% | 6.4% |
| 40 | 0.01 | 0.57 | 0.01% | 0.53% | 4.2% |
| 60 | 0.20 | 0.69 | 0.28% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.05 | 0.05 | 0.03 | 0.07 | 0.10 | 0.07 | 0.02 | 0.01 | 0.02 | 0.02 | 0.05 | 0.07 | 0.06 | 0.03 | 0.03 | 0.03 | 0.06 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.37 | -3.13 | -0.37 | -3.13 | -0.09 | -0.69 |
| 2013 | 0.12 | 1.51 | -1.11 | 1.51 | -1.11 | 0.48 | -0.14 |
| 2014 | 0.12 | 0.99 | -1.71 | 0.99 | -1.71 | 0.75 | 0.22 |
| 2015 | 0.18 | 1.17 | -1.05 | 1.17 | -1.05 | 2.33 | 1.89 |
| 2016 | 0.05 | 0.26 | -1.85 | 0.26 | -1.85 | -0.26 | -0.76 |
| 2017 | 0.22 | 0.90 | -1.46 | 0.90 | -1.46 | -0.41 | -1.01 |
| 2018 | 0.14 | 0.13 | -1.96 | 0.13 | -1.96 | 2.26 | 1.76 |
| 2019 | 0.09 | 0.43 | -1.64 | 0.43 | -1.64 | -0.54 | -0.99 |
| 2020 | 0.00 | 0.79 | -0.78 | 0.79 | -0.78 | 0.92 | 0.48 |
| 2021 | 0.25 | 1.54 | -0.52 | 1.54 | -0.52 | 0.91 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.36% against 1.44%).
- Against the market: long side 0.41% a year (Sharpe 0.26), short side 1.14% (Sharpe 0.69; positive = its names lagged the market); long share 26%. Raw: long 8.17%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.47% | 0.38 | 0.29 |
| mid | 20% | 0.28% | 0.21 | 0.32 |
| high | 47% | 0.68% | 0.58 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.114% | -7.9% | 1122 |
| BLUE@2013-06-19 | BLUE | 0.107% | 7.4% | 895 |
| OMI@2004-01-02 | OMI | -0.097% | -6.8% | 597 |
| PBYI@2012-10-19 | PBYI | 0.096% | 6.7% | 811 |
| AXSM@2015-11-19 | AXSM | -0.085% | -5.9% | 404 |
| ROL@2004-01-02 | ROL | -0.083% | -5.8% | 1069 |
| NAV@2004-01-02 |  | -0.080% | -5.6% | 1324 |
| CWEI@2004-01-02 |  | 0.076% | 5.3% | 403 |
| RUTH@2005-08-09 | RUTH | 0.073% | 5.1% | 277 |
| X@2004-01-02 | X | -0.072% | -5.0% | 865 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00763 | 81.4% | -0.6208% | -4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00337 | 172.2% | 0.5804% | 4.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00519 | 103.9% | 0.5392% | 3.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00669 | 57.0% | 0.3810% | 2.7% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | 0.00587 | -57.0% | -0.3347% | -2.3% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00681 | -48.9% | 0.3331% | 2.3% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00560 | 56.9% | -0.3185% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00135 | 230.9% | -0.3112% | -2.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00401 | 76.3% | -0.3061% | -2.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00350 | 81.6% | -0.2855% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.11 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **23,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
