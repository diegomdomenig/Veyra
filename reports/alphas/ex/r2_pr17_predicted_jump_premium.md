# r2_pr17_predicted_jump_premium

P (quarters 1-4 with a past event 91q days back, window -9..+3) if >= 0.5, else 0.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 249% / 31% / 48% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.44 |
| residual Sharpe after momentum and reversal | 0.55 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.32 |
| rank IC x 100 | 0.19 | -0.02 |
| IC t-stat | 1.17 | -0.11 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.33 |
| Sharpe, gross, best-net half-life | 0.09 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.55** | 0.02 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.55 | 0.02 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | -0.12 | 0.10 | -0.05 | 0.07 | -0.02 | -0.02 | -0.08 | 0.10 | 0.02 | -0.01 | 0.18 | 0.06 | -0.05 | 0.09 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.52 | -3.14% | 4.29% | 34.1% |
| 2 | -0.96 | 0.26 | -2.27% | 2.64% | 20.9% |
| 5 | -1.00 | 0.07 | -1.94% | 1.83% | 14.5% |
| 10 | -1.06 | -0.09 | -1.69% | 1.29% | 10.3% |
| 20 | -0.93 | -0.08 | -1.26% | 0.90% | 7.1% |
| 40 | -0.65 | 0.03 | -0.83% | 0.63% | 5.0% |
| 60 | -0.50 | 0.09 | -0.66% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | 0.10 | 0.09 | 0.14 | 0.02 | -0.03 | -0.12 | -0.14 | -0.11 | -0.05 | -0.16 | -0.03 | 0.02 | 0.03 | 0.09 | 0.06 | 0.07 | 0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.59 | 0.01 | 1.59 | 0.01 | 0.22 | -0.28 |
| 2013 | 0.12 | 0.91 | -1.35 | 0.91 | -1.35 | -0.31 | -1.02 |
| 2014 | 0.76 | 2.43 | 0.07 | 2.43 | 0.07 | 0.40 | -0.22 |
| 2015 | 1.16 | 1.42 | -0.51 | 1.42 | -0.51 | 1.00 | 0.45 |
| 2016 | 0.24 | 1.66 | -0.07 | 1.66 | -0.07 | 1.20 | 0.58 |
| 2017 | 0.08 | 0.20 | -1.69 | 0.20 | -1.69 | 0.31 | -0.42 |
| 2018 | -0.76 | -0.43 | -2.42 | -0.43 | -2.42 | -1.22 | -1.90 |
| 2019 | 0.16 | 0.19 | -1.65 | 0.19 | -1.65 | -0.52 | -1.24 |
| 2020 | -0.50 | 0.74 | -0.49 | 0.74 | -0.49 | -1.04 | -1.56 |
| 2021 | 0.22 | -2.05 | -3.38 | -2.05 | -3.38 | 0.79 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 249% of the gross P&L (31% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.11% against 1.40%).
- Against the market: long side 1.18% a year (Sharpe 0.40), short side 0.25% (Sharpe 0.18; positive = its names lagged the market); long share 83%. Raw: long 8.99%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.02 | 0.30 |
| mid | 55% | 0.77% | 0.44 | 0.33 |
| high | 43% | 0.60% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.255% | 18.2% | 2328 |
| GIII@2004-01-02 | GIII | 0.145% | 10.3% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.141% | 10.1% | 442 |
| FSLR@2006-11-17 | FSLR | 0.139% | 9.9% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.133% | 9.5% | 405 |
| ATU@2004-01-02 | EPAC | -0.130% | -9.3% | 2517 |
| RAD@2004-01-02 | RAD | -0.124% | -8.8% | 1488 |
| WVE@2015-11-11 | WVE | 0.116% | 8.2% | 449 |
| KRYS@2017-09-20 | KRYS | 0.095% | 6.8% | 405 |
| PLAY@2014-10-10 | PLAY | -0.094% | -6.7% | 1391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00865 | 199.7% | 1.7281% | 12.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00957 | 121.7% | 1.1646% | 8.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01600 | 58.7% | 0.9385% | 6.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00751 | 124.5% | 0.9344% | 6.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00983 | 84.4% | 0.8296% | 5.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01105 | -69.2% | -0.7643% | -5.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01163 | 52.7% | 0.6130% | 4.4% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | 0.01003 | -58.3% | -0.5845% | -4.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00761 | 72.9% | 0.5542% | 4.0% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01308 | 40.7% | 0.5316% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.12 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **3,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
