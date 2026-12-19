# r2_fq83_knn_peer_value_gap__ctrl_sic_plag21

Doubt test: __ctrl_sic with market cap 21 sessions old.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.08 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -150% / 12% / 250% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -2.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0047 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -1.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | 0.05 |
| residual Sharpe after momentum and reversal | 0.34 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.03 |
| rank IC x 100 | -0.47 | -0.61 |
| IC t-stat | -2.50 | -2.66 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.15 |
| Sharpe, gross, best-net half-life | -0.07 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.09 |
| best-net half-life | 20 | 40 |
| style R² | 0.72 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **0.34** | -0.56 | -0.07 | 0.47 |
| unsmoothed (h0) | -0.06 | 0.34 | -0.56 | -0.07 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.39 | -0.06 | 0.10 | -0.12 | -0.65 | 0.06 | -0.53 | 0.03 | 0.42 | 0.40 | 0.49 | 0.40 | -0.41 | 0.72 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.06 | -1.03% | 0.55% | 4.4% |
| 2 | -0.25 | -0.08 | -0.91% | 0.36% | 2.9% |
| 5 | -0.24 | -0.09 | -0.89% | 0.32% | 2.6% |
| 10 | -0.23 | -0.08 | -0.83% | 0.30% | 2.4% |
| 20 | -0.22 | -0.07 | -0.79% | 0.29% | 2.3% |
| 40 | -0.22 | -0.07 | -0.78% | 0.29% | 2.3% |
| 60 | -0.23 | -0.07 | -0.78% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.48 | -0.48 | -0.49 | -0.50 | -0.49 | -0.50 | -0.50 | -0.51 | -0.50 | -0.50 | -0.51 | -0.50 | -0.50 | -0.50 | -0.50 | -0.52 | -0.51 | -0.51 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.43 | 0.06 | 0.43 | 0.06 | 0.18 | -0.07 |
| 2013 | 0.34 | 0.80 | 0.41 | 0.80 | 0.41 | 0.69 | 0.42 |
| 2014 | 0.42 | 1.12 | 0.76 | 1.12 | 0.76 | 1.29 | 1.05 |
| 2015 | -0.82 | -0.25 | -0.52 | -0.25 | -0.52 | -0.29 | -0.47 |
| 2016 | 0.55 | 1.85 | 1.56 | 1.85 | 1.56 | 1.96 | 1.77 |
| 2017 | -0.96 | -1.34 | -1.62 | -1.34 | -1.62 | -1.40 | -1.59 |
| 2018 | -1.21 | -1.30 | -1.53 | -1.30 | -1.53 | -1.18 | -1.35 |
| 2019 | -1.15 | -0.06 | -0.26 | -0.06 | -0.26 | -0.18 | -0.32 |
| 2020 | -2.01 | -1.86 | -2.02 | -1.86 | -2.02 | -1.85 | -1.96 |
| 2021 | 0.26 | 1.39 | 1.25 | 1.39 | 1.25 | 1.41 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: -150% of the gross P&L (12% of the absolute contributions); top 10 names: 250%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.29% against -0.23%).
- Against the market: long side 1.07% a year (Sharpe 0.61), short side -1.29% (Sharpe -0.45; positive = its names lagged the market); long share -490%. Raw: long 8.93%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -428% | 0.99% | 0.83 | 0.33 |
| mid | 180% | -0.42% | -0.24 | 0.34 |
| high | 348% | -0.81% | -0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.115% | 49.6% | 565 |
| GME@2004-01-02 | GME | 0.094% | -40.4% | 2262 |
| ENPH@2012-03-30 | ENPH | -0.083% | 35.6% | 989 |
| EXAS@2004-01-02 | EXAS | -0.076% | 33.0% | 1882 |
| DXCM@2005-04-14 | DXCM | -0.073% | 31.6% | 2479 |
| UBNT@2011-10-14 | UI | -0.070% | 30.3% | 2307 |
| MPWR@2004-11-19 | MPWR | -0.066% | 28.3% | 2468 |
| IMMU@2004-01-02 | IMMU | -0.064% | 27.7% | 662 |
| AAON@2004-01-02 | AAON | -0.063% | 27.2% | 2466 |
| DPZ@2004-07-13 | DPZ | -0.063% | 27.1% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00258 | 172.2% | -0.4440% | 19.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00272 | 151.2% | -0.4110% | 17.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00223 | 134.8% | 0.3012% | -13.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00160 | 170.8% | -0.2738% | 11.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00238 | 103.9% | 0.2476% | -10.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00224 | 97.6% | -0.2190% | 9.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00209 | 99.8% | -0.2085% | 9.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00220 | 92.7% | 0.2035% | -8.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00166 | 114.4% | -0.1903% | 8.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00266 | 67.9% | 0.1808% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.51 | -0.84 |

## Trials

Trials in this window, every evaluation counted: **80,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
