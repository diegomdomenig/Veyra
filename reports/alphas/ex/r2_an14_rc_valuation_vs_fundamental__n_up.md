# r2_an14_rc_valuation_vs_fundamental__n_up

Control: upgrades without a target direction (cell N, up leg) against every other universe name at 0 (ungated rank), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 211% / 16% / 23% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.44 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.58 | 0.40 |
| residual Sharpe after momentum and reversal | 0.65 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.54 |
| rank IC x 100 | 0.01 | 0.18 |
| IC t-stat | 0.14 | 1.70 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.33 |
| Sharpe, gross, best-net half-life | 0.54 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.65** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.58 | 0.65 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.27 | 0.16 | -0.07 | 0.07 | -0.15 | -0.04 | -0.26 | 0.09 | 0.06 | 0.20 | 0.22 | 0.24 | -0.11 | 0.20 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.58 | -0.43% | 0.88% | 7.0% |
| 2 | -0.26 | 0.48 | -0.32% | 0.66% | 5.2% |
| 5 | -0.20 | 0.48 | -0.24% | 0.58% | 4.6% |
| 10 | -0.10 | 0.53 | -0.13% | 0.52% | 4.1% |
| 20 | -0.03 | 0.55 | -0.04% | 0.45% | 3.6% |
| 40 | 0.02 | 0.54 | 0.03% | 0.38% | 3.0% |
| 60 | 0.06 | 0.54 | 0.08% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.05 | 0.05 | 0.03 | 0.04 | 0.03 | 0.01 | 0.02 | 0.05 | 0.06 | 0.07 | 0.10 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 1.36 | 0.35 | 1.36 | 0.35 | 1.27 | 0.76 |
| 2013 | 0.65 | 1.97 | 0.97 | 1.97 | 0.97 | 1.47 | 0.92 |
| 2014 | -0.07 | 1.05 | 0.03 | 1.05 | 0.03 | -0.20 | -0.71 |
| 2015 | 0.34 | 2.19 | 1.21 | 2.19 | 1.21 | 0.79 | 0.31 |
| 2016 | 0.14 | 0.01 | -0.92 | 0.01 | -0.92 | 0.95 | 0.50 |
| 2017 | -0.54 | -0.40 | -1.45 | -0.40 | -1.45 | 0.24 | -0.29 |
| 2018 | -0.15 | 0.61 | -0.51 | 0.61 | -0.51 | 2.65 | 2.10 |
| 2019 | -0.19 | 0.21 | -0.73 | 0.21 | -0.73 | 0.36 | -0.13 |
| 2020 | -0.38 | -0.51 | -1.26 | -0.51 | -1.26 | -1.90 | -2.37 |
| 2021 | -0.31 | 0.03 | -0.70 | 0.03 | -0.70 | 0.68 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 211% of the gross P&L (16% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.82% against 0.71%).
- Against the market: long side 0.36% a year (Sharpe 0.26), short side 0.33% (Sharpe 0.39; positive = its names lagged the market); long share 52%. Raw: long 8.24%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.32% | 0.41 | 0.21 |
| mid | 24% | 0.17% | 0.22 | 0.32 |
| high | 31% | 0.22% | 0.21 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.045% | 6.4% | 2517 |
| BOLD@2016-07-20 |  | 0.042% | 6.0% | 484 |
| TLRY@2018-07-19 | TLRY | 0.040% | 5.7% | 588 |
| GCO@2004-01-02 | GCO | -0.037% | -5.2% | 2517 |
| FTI@2004-01-02 | FTI | 0.036% | 5.1% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.035% | 5.0% | 967 |
| NFLX@2004-01-02 | NFLX | 0.035% | 4.9% | 2517 |
| DECK@2004-01-02 | DECK | -0.034% | -4.9% | 2517 |
| CLF@2004-01-02 | CLF | 0.034% | 4.8% | 2223 |
| GME@2004-01-02 | GME | -0.034% | -4.7% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00273 | 106.0% | 0.2895% | 4.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00239 | 112.4% | 0.2683% | 3.8% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00452 | -46.1% | -0.2085% | -3.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00237 | 84.4% | 0.2003% | 2.8% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00317 | 55.3% | 0.1751% | 2.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00196 | -82.8% | -0.1626% | -2.3% | yes |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00251 | 60.2% | 0.1512% | 2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00144 | 103.9% | -0.1496% | -2.1% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | 0.00368 | 38.8% | 0.1428% | 2.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00189 | 74.1% | 0.1402% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.36 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **90,057**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
