# r2_xs18_ea_drift_news_silence__a0_base

Entry at a, no multiplier; decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 19% / -18% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 5.41 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 5.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.49 |
| residual Sharpe after momentum and reversal | 0.51 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.54 |
| rank IC x 100 | 0.46 | 0.54 |
| IC t-stat | 5.41 | 5.50 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.55 |
| Sharpe, gross, best-net half-life | 0.48 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.51** | 0.46 | 0.03 | 0.49 |
| unsmoothed (h0) | 0.65 | 0.51 | 0.46 | 0.03 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.05 | 0.06 | 0.70 | -0.07 | 0.47 | 0.11 | -0.43 | -0.41 | -0.24 | -0.30 | 0.54 | 0.74 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.65 | -0.46% | 2.18% | 17.3% |
| 2 | -0.09 | 0.48 | -0.26% | 1.41% | 11.2% |
| 5 | 0.02 | 0.45 | 0.07% | 0.96% | 7.6% |
| 10 | 0.13 | 0.44 | 0.36% | 0.66% | 5.2% |
| 20 | 0.21 | 0.46 | 0.60% | 0.47% | 3.7% |
| 40 | 0.26 | 0.47 | 0.76% | 0.37% | 2.9% |
| 60 | 0.28 | 0.48 | 0.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.43 | 0.42 | 0.42 | 0.44 | 0.44 | 0.43 | 0.43 | 0.41 | 0.39 | 0.39 | 0.40 | 0.42 | 0.40 | 0.38 | 0.37 | 0.35 | 0.36 | 0.34 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.56 | -0.74 | 0.56 | -0.74 | 0.53 | 0.23 |
| 2013 | 0.04 | -0.28 | -1.75 | -0.28 | -1.75 | -1.16 | -1.57 |
| 2014 | 0.39 | 1.19 | -0.36 | 1.19 | -0.36 | 1.63 | 1.19 |
| 2015 | 0.69 | 1.56 | 0.67 | 1.56 | 0.67 | 1.64 | 1.42 |
| 2016 | 0.29 | -1.57 | -2.50 | -1.57 | -2.50 | -1.45 | -1.65 |
| 2017 | 0.91 | 2.24 | 1.26 | 2.24 | 1.26 | 1.34 | 1.09 |
| 2018 | 0.56 | 1.46 | 0.28 | 1.46 | 0.28 | 1.54 | 1.27 |
| 2019 | 0.41 | 0.15 | -0.74 | 0.15 | -0.74 | -0.41 | -0.63 |
| 2020 | 0.33 | 0.42 | 0.00 | 0.42 | 0.00 | 0.82 | 0.70 |
| 2021 | 0.84 | 1.65 | 0.93 | 1.65 | 0.93 | 0.69 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -17% of the gross P&L (19% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.09% against 1.97%).
- Against the market: long side 1.60% a year (Sharpe 0.67), short side 0.34% (Sharpe 0.16; positive = its names lagged the market); long share 83%. Raw: long 9.48%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.29% | 1.02 | 0.30 |
| mid | 3% | 0.05% | 0.04 | 0.33 |
| high | 32% | 0.62% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.138% | -7.0% | 1298 |
| STRP@2013-08-01 | STRP | -0.111% | -5.6% | 347 |
| CVM@2004-01-02 | CVM | 0.087% | 4.4% | 314 |
| ACIA@2016-05-13 |  | 0.080% | 4.1% | 640 |
| PRGS@2004-01-02 | PRGS | -0.080% | -4.0% | 1600 |
| ADBE@2004-01-02 | ADBE | 0.071% | 3.6% | 1601 |
| ZS@2018-03-16 | ZS | -0.069% | -3.5% | 421 |
| BBBY@2004-01-02 | BBBY | -0.068% | -3.5% | 1406 |
| DBRN@2004-01-02 | ASNA | -0.066% | -3.3% | 790 |
| STZ@2004-01-02 | STZ | -0.063% | -3.2% | 1600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00488 | 151.2% | -0.7385% | -3.8% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02244 | 31.5% | 0.7057% | 3.6% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02896 | 14.1% | -0.4071% | -2.1% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01955 | 20.1% | 0.3920% | 2.0% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01620 | 22.9% | 0.3716% | 1.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01310 | 27.8% | -0.3640% | -1.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00369 | 98.0% | 0.3620% | 1.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00596 | 57.4% | -0.3420% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00303 | 108.0% | -0.3278% | -1.7% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.01417 | 21.6% | -0.3057% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.37 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **27,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
