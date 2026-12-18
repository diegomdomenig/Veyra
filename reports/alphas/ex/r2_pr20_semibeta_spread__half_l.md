# r2_pr20_semibeta_spread__half_l

Main score in the more liquid half only (ranks 1-1,000).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 265% / 13% / -140% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.00 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.04% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.05 |
| residual Sharpe after momentum and reversal | -0.13 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.08 |
| rank IC x 100 | -0.27 | -0.30 |
| IC t-stat | -2.00 | -2.12 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.15 |
| Sharpe, gross, best-net half-life | -0.03 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.56 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **-0.13** | -0.44 | 0.47 | 0.50 |
| unsmoothed (h0) | 0.07 | -0.13 | -0.44 | 0.47 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | -0.03 | -0.03 | 0.04 | 0.18 | -0.54 | -0.39 | -0.05 | -0.20 | 0.14 | 0.28 | 0.25 | 0.22 | 0.03 | 0.56 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.07 | -1.06% | 1.09% | 8.6% |
| 2 | -0.26 | -0.03 | -0.96% | 0.61% | 4.8% |
| 5 | -0.32 | -0.12 | -1.13% | 0.47% | 3.7% |
| 10 | -0.39 | -0.20 | -1.31% | 0.40% | 3.2% |
| 20 | -0.44 | -0.26 | -1.44% | 0.35% | 2.8% |
| 40 | -0.46 | -0.28 | -1.45% | 0.32% | 2.5% |
| 60 | -0.46 | -0.29 | -1.47% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.29 | -0.28 | -0.29 | -0.30 | -0.31 | -0.31 | -0.33 | -0.33 | -0.33 | -0.33 | -0.34 | -0.35 | -0.34 | -0.34 | -0.34 | -0.33 | -0.35 | -0.33 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -0.31 | -0.75 | -0.31 | -0.75 | -0.24 | -0.53 |
| 2013 | -0.08 | 0.40 | -0.12 | 0.40 | -0.12 | 0.34 | 0.02 |
| 2014 | -0.49 | -0.76 | -1.21 | -0.76 | -1.21 | -0.70 | -0.98 |
| 2015 | -1.16 | -1.09 | -1.42 | -1.09 | -1.42 | -1.28 | -1.48 |
| 2016 | 0.32 | 0.64 | 0.23 | 0.64 | 0.23 | 0.53 | 0.26 |
| 2017 | 0.02 | -0.12 | -0.65 | -0.12 | -0.65 | 0.03 | -0.30 |
| 2018 | -0.84 | -0.65 | -1.06 | -0.65 | -1.06 | -0.72 | -0.98 |
| 2019 | 0.10 | 0.58 | 0.23 | 0.58 | 0.23 | 0.66 | 0.44 |
| 2020 | -0.08 | 1.33 | 1.14 | 1.33 | 1.14 | 0.96 | 0.82 |
| 2021 | -0.09 | -0.54 | -0.98 | -0.54 | -0.98 | -0.58 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 265% of the gross P&L (13% of the absolute contributions); top 10 names: -140%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.40% against 0.28%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 0.23% (Sharpe 0.08; positive = its names lagged the market); long share 14%. Raw: long 7.90%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.00% | 0.16 | 0.00 |
| mid | 57% | 0.16% | 0.11 | 0.36 |
| high | 42% | 0.12% | 0.04 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.087% | -31.2% | 1814 |
| SAGE@2014-07-18 | SAGE | 0.079% | 28.5% | 1175 |
| NVAX@2004-01-02 | NVAX | -0.072% | -25.8% | 906 |
| CCw@2015-06-19 | CC | -0.071% | -25.3% | 1034 |
| ARIA@2004-01-02 |  | -0.066% | -23.6% | 1129 |
| RH@2012-11-02 | RH | -0.063% | -22.5% | 2054 |
| AMC@2013-12-18 | AMC | -0.062% | -22.4% | 579 |
| SM@2004-01-02 | SM | 0.060% | 21.6% | 2287 |
| EQT@2004-01-02 | EQT | -0.056% | -20.2% | 2517 |
| DXC@2017-04-03 | DXC | -0.052% | -18.8% | 945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00314 | 199.7% | -0.6265% | -22.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00281 | 140.1% | -0.3943% | -14.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00109 | 295.4% | 0.3223% | 11.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00271 | 98.0% | -0.2659% | -9.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00327 | 74.6% | 0.2439% | 8.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00268 | -84.5% | 0.2267% | 8.1% | yes |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00350 | 61.9% | -0.2167% | -7.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00252 | 85.8% | 0.2166% | 7.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00295 | 72.9% | -0.2147% | -7.7% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | -0.00568 | 37.3% | -0.2120% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.08 | -0.22 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **5,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
