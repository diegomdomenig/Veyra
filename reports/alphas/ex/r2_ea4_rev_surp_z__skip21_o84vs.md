# r2_ea4_rev_surp_z__skip21_o84vs

EA4 own scale, inverse-volatility sizing, held from 21 to 83 sessions after the release only (the event study puts the drift in a+22 ... a+63).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 17% / 19% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0066 / 5.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.78 |
| residual Sharpe after momentum and reversal | 0.80 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.79 |
| rank IC x 100 | 0.46 | 0.50 |
| IC t-stat | 5.33 | 5.40 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.29 |
| Sharpe, gross, best-net half-life | 0.59 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.80** | 0.25 | -0.00 | 0.33 |
| unsmoothed (h0) | 0.87 | 0.80 | 0.25 | -0.00 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.17 | 0.07 | -0.07 | 0.09 | 0.67 | -0.02 | 0.42 | 0.11 | -0.39 | -0.34 | -0.28 | -0.26 | 0.42 | 0.60 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.87 | -0.16% | 1.64% | 13.0% |
| 2 | -0.13 | 0.61 | -0.22% | 1.08% | 8.5% |
| 5 | -0.11 | 0.48 | -0.19% | 0.75% | 6.0% |
| 10 | -0.03 | 0.44 | -0.05% | 0.55% | 4.4% |
| 20 | 0.09 | 0.49 | 0.15% | 0.44% | 3.5% |
| 40 | 0.22 | 0.56 | 0.38% | 0.37% | 2.9% |
| 60 | 0.28 | 0.59 | 0.51% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.41 | 0.38 | 0.38 | 0.38 | 0.38 | 0.35 | 0.33 | 0.38 | 0.37 | 0.36 | 0.36 | 0.37 | 0.40 | 0.36 | 0.37 | 0.36 | 0.35 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.15 | -0.98 | -1.76 | -0.98 | -1.76 | -0.69 | -1.08 |
| 2014 | 0.32 | 1.92 | 0.45 | 1.92 | 0.45 | 2.31 | 1.69 |
| 2015 | 0.92 | 1.66 | 0.69 | 1.66 | 0.69 | 1.43 | 1.06 |
| 2016 | 0.15 | -1.07 | -2.08 | -1.07 | -2.08 | -2.10 | -2.44 |
| 2017 | 0.60 | 2.34 | 1.10 | 2.34 | 1.10 | 2.28 | 1.86 |
| 2018 | 0.50 | 1.05 | -0.09 | 1.05 | -0.09 | 1.52 | 1.12 |
| 2019 | -0.17 | 0.12 | -0.94 | 0.12 | -0.94 | -0.87 | -1.23 |
| 2020 | 0.80 | 1.35 | 0.67 | 1.35 | 0.67 | 0.81 | 0.59 |
| 2021 | 0.75 | 1.87 | 0.63 | 1.87 | 0.63 | 2.00 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 2% of the gross P&L (17% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.69% against 1.69%).
- Against the market: long side 1.55% a year (Sharpe 0.81), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 7.53%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.38% | 0.37 | 0.25 |
| mid | 30% | 0.51% | 0.52 | 0.27 |
| high | 47% | 0.80% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZQK@2004-01-02 | ZQK | 0.077% | 4.6% | 157 |
| STMP@2004-01-02 |  | 0.071% | 4.2% | 1288 |
| TITN@2007-12-06 | TITN | -0.069% | -4.1% | 500 |
| GME@2004-01-02 | GME | -0.063% | -3.7% | 1238 |
| VEEV@2013-10-16 | VEEV | 0.056% | 3.3% | 1178 |
| NVDA@2004-01-02 | NVDA | 0.055% | 3.3% | 1314 |
| RHAT@2004-01-02 |  | 0.049% | 2.9% | 976 |
| ICUI@2004-01-02 | ICUI | 0.048% | 2.9% | 1315 |
| VRTU@2007-08-03 | VRTU | 0.048% | 2.8% | 907 |
| CMTL@2004-01-02 | CMTL | 0.047% | 2.8% | 1310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-11 | SYMC@2004-01-02 | SYMC | -0.01415 | -33.1% | 0.4684% | 2.8% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | 0.00683 | 44.4% | 0.3029% | 1.8% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00684 | 42.1% | -0.2879% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2717% | 1.6% |  |
| 2013-08-06 | TITN@2007-12-06 | TITN | 0.03730 | -7.1% | -0.2634% | -1.6% |  |
| 2021-11-17 | STNE@2018-10-25 | STNE | -0.00749 | -34.6% | 0.2592% | 1.5% |  |
| 2013-07-24 | RHAT@2004-01-02 | RHT | 0.07002 | 3.6% | 0.2512% | 1.5% |  |
| 2013-07-16 | MW@2004-01-02 | MW | 0.11016 | -2.2% | -0.2463% | -1.5% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00510 | -45.3% | 0.2312% | 1.4% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | 0.00646 | -35.7% | -0.2311% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.37 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **31,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
