# r2_ow23_forced_vs_chosen_selling__h126

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); live 126 sessions from k(f, q), not ended by later reports (slow reversal).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.18 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 17% / -80% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.32% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | 0.01 |
| residual Sharpe after momentum and reversal | -0.25 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.04 |
| rank IC x 100 | 0.06 | -0.09 |
| IC t-stat | 1.18 | -1.17 |
| P&L t-stat, gross, unsmoothed | -0.46 | 0.04 |
| Sharpe, gross, best-net half-life | -0.28 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.39 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.25** | 0.07 | 0.00 | 0.05 |
| unsmoothed (h0) | -0.15 | -0.25 | 0.07 | 0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | -0.00 | 0.01 | -0.03 | 0.14 | 0.19 | -0.05 | 0.06 | 0.07 | -0.05 | 0.02 | 0.05 | 0.12 | 0.04 | 0.10 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.15 | -1.09% | 0.61% | 4.8% |
| 2 | -0.69 | -0.23 | -1.07% | 0.46% | 3.7% |
| 5 | -0.67 | -0.25 | -1.04% | 0.41% | 3.2% |
| 10 | -0.66 | -0.25 | -1.02% | 0.37% | 3.0% |
| 20 | -0.66 | -0.27 | -1.02% | 0.34% | 2.7% |
| 40 | -0.65 | -0.28 | -1.00% | 0.32% | 2.5% |
| 60 | -0.65 | -0.29 | -1.00% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.83 | -1.56 | -0.83 | -1.56 | -1.19 | -1.68 |
| 2013 | 0.20 | 1.17 | 0.41 | 1.17 | 0.41 | 0.78 | 0.26 |
| 2014 | 0.05 | -0.83 | -1.46 | -0.83 | -1.46 | -1.61 | -2.02 |
| 2015 | 0.11 | -0.09 | -0.68 | -0.09 | -0.68 | -1.07 | -1.45 |
| 2016 | -0.15 | -1.39 | -1.93 | -1.39 | -1.93 | -0.69 | -1.06 |
| 2017 | 0.43 | -0.03 | -0.63 | -0.03 | -0.63 | 0.16 | -0.24 |
| 2018 | -0.24 | -1.09 | -1.77 | -1.09 | -1.77 | -0.97 | -1.40 |
| 2019 | 0.19 | 0.15 | -0.38 | 0.15 | -0.38 | 0.12 | -0.24 |
| 2020 | 0.31 | 0.49 | 0.09 | 0.49 | 0.09 | 0.45 | 0.17 |
| 2021 | -0.06 | 0.41 | -0.08 | 0.41 | -0.08 | 0.39 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: 27% of the gross P&L (17% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.26% against -0.23%).
- Against the market: long side -0.32% a year (Sharpe -0.25), short side 0.09% (Sharpe 0.07; positive = its names lagged the market); long share 139%. Raw: long 7.54%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.27% | -0.26 | 0.33 |
| mid | -11% | 0.03% | 0.02 | 0.36 |
| high | -5% | 0.01% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.058% | -24.6% | 2517 |
| DDS@2004-01-02 | DDS | 0.052% | -22.3% | 2517 |
| X@2004-01-02 | X | 0.050% | -21.4% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.050% | 21.3% | 483 |
| ATI@2004-01-02 | ATI | -0.048% | 20.5% | 2517 |
| LCC@2005-09-27 | AAL | 0.044% | -18.7% | 2516 |
| Z@2011-07-20 | Z | 0.043% | -18.3% | 2391 |
| ZGNX@2010-11-23 | ZGNX | 0.039% | -16.8% | 1574 |
| PLCE@2004-01-02 | PLCE | 0.038% | -16.3% | 2517 |
| PLAY@2014-10-10 | PLAY | -0.038% | 16.2% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2594% | 11.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00239 | 103.9% | -0.2479% | 10.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00222 | 109.7% | 0.2439% | -10.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2038% | 8.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00234 | -85.4% | -0.2000% | 8.5% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00204 | -89.9% | 0.1834% | -7.8% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00195 | 92.5% | 0.1807% | -7.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00187 | 96.0% | -0.1796% | 7.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00238 | 74.6% | -0.1778% | 7.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00193 | 88.3% | 0.1709% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **24,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
