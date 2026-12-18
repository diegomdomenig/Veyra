# r2_xs18_ea_drift_news_silence__a0

Entry at a (the release session): S times 1 + SIL + 0.5 NOC with SIL = no non-LIST article known by 15:30 of a; decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 19% / -18% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.56 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 5.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.50 |
| residual Sharpe after momentum and reversal | 0.50 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.55 |
| rank IC x 100 | 0.46 | 0.54 |
| IC t-stat | 5.56 | 5.62 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.56 |
| Sharpe, gross, best-net half-life | 0.49 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.50** | 0.45 | 0.03 | 0.47 |
| unsmoothed (h0) | 0.65 | 0.50 | 0.45 | 0.03 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.17 | 0.05 | -0.04 | 0.07 | 0.69 | -0.07 | 0.46 | 0.11 | -0.42 | -0.41 | -0.23 | -0.29 | 0.54 | 0.73 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.65 | -0.51% | 2.19% | 17.4% |
| 2 | -0.10 | 0.47 | -0.29% | 1.41% | 11.2% |
| 5 | 0.01 | 0.44 | 0.02% | 0.96% | 7.7% |
| 10 | 0.12 | 0.44 | 0.34% | 0.66% | 5.2% |
| 20 | 0.21 | 0.47 | 0.60% | 0.47% | 3.8% |
| 40 | 0.27 | 0.48 | 0.77% | 0.37% | 3.0% |
| 60 | 0.28 | 0.49 | 0.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.43 | 0.40 | 0.41 | 0.42 | 0.44 | 0.43 | 0.44 | 0.42 | 0.40 | 0.40 | 0.40 | 0.43 | 0.40 | 0.37 | 0.36 | 0.34 | 0.34 | 0.34 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.64 | -0.70 | 0.64 | -0.70 | 0.43 | 0.12 |
| 2013 | 0.13 | -0.12 | -1.57 | -0.12 | -1.57 | -1.15 | -1.57 |
| 2014 | 0.35 | 1.18 | -0.40 | 1.18 | -0.40 | 1.48 | 1.03 |
| 2015 | 0.68 | 1.54 | 0.67 | 1.54 | 0.67 | 1.68 | 1.45 |
| 2016 | 0.35 | -1.57 | -2.50 | -1.57 | -2.50 | -1.36 | -1.56 |
| 2017 | 0.90 | 2.06 | 1.09 | 2.06 | 1.09 | 1.32 | 1.06 |
| 2018 | 0.68 | 1.36 | 0.15 | 1.36 | 0.15 | 1.60 | 1.33 |
| 2019 | 0.38 | 0.29 | -0.63 | 0.29 | -0.63 | -0.49 | -0.71 |
| 2020 | 0.28 | 0.47 | 0.05 | 0.47 | 0.05 | 0.84 | 0.72 |
| 2021 | 0.76 | 1.42 | 0.71 | 1.42 | 0.71 | 0.76 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -22% of the gross P&L (19% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.08% against 1.93%).
- Against the market: long side 1.55% a year (Sharpe 0.67), short side 0.34% (Sharpe 0.16; positive = its names lagged the market); long share 82%. Raw: long 9.43%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.27% | 0.96 | 0.31 |
| mid | 3% | 0.05% | 0.03 | 0.33 |
| high | 32% | 0.61% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.145% | -7.5% | 1298 |
| CVM@2004-01-02 | CVM | 0.111% | 5.8% | 314 |
| STRP@2013-08-01 | STRP | -0.110% | -5.7% | 347 |
| ACIA@2016-05-13 |  | 0.080% | 4.2% | 640 |
| KNDI@2008-03-18 | KNDI | -0.074% | -3.8% | 632 |
| PRGS@2004-01-02 | PRGS | -0.072% | -3.7% | 1600 |
| APPY@2007-08-28 | RIOT | -0.071% | -3.7% | 203 |
| ADBE@2004-01-02 | ADBE | 0.069% | 3.6% | 1601 |
| ZS@2018-03-16 | ZS | -0.068% | -3.5% | 421 |
| URBN@2004-01-02 | URBN | -0.066% | -3.4% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00492 | 151.2% | -0.7443% | -3.9% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02263 | 31.5% | 0.7117% | 3.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02176 | 22.9% | 0.4989% | 2.6% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02308 | 20.1% | 0.4628% | 2.4% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01469 | 28.1% | -0.4125% | -2.1% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.02696 | 14.1% | -0.3790% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00364 | 98.0% | 0.3570% | 1.9% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00574 | 57.4% | -0.3294% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00261 | 121.7% | -0.3181% | -1.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01106 | 27.8% | -0.3073% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.35 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **27,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
