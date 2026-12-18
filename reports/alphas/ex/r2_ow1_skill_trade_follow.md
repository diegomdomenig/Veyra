# r2_ow1_skill_trade_follow

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); sum (sk - 0.5) x tau, L = 12, ROLL, live 100 sessions (catalogue).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 18% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.16 |
| residual Sharpe after momentum and reversal | 0.49 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.08 |
| rank IC x 100 | 0.10 | 0.05 |
| IC t-stat | 2.17 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.50 |
| Sharpe, gross, best-net half-life | 0.30 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.49** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.49 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.09 | 0.05 | -0.01 | -0.02 | -0.06 | 0.10 | -0.06 | 0.01 | 0.04 | 0.02 | 0.06 | 0.04 | -0.08 | 0.03 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.42 | -0.52% | 0.90% | 7.1% |
| 2 | -0.24 | 0.36 | -0.36% | 0.66% | 5.2% |
| 5 | -0.24 | 0.30 | -0.36% | 0.56% | 4.5% |
| 10 | -0.31 | 0.19 | -0.46% | 0.50% | 4.0% |
| 20 | -0.42 | 0.05 | -0.63% | 0.45% | 3.6% |
| 40 | -0.47 | -0.04 | -0.71% | 0.40% | 3.2% |
| 60 | -0.47 | -0.06 | -0.72% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.09 | 0.10 | 0.10 | 0.08 | 0.08 | 0.06 | 0.06 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.38 | -1.36 | -0.38 | -1.36 | -0.14 | -0.79 |
| 2013 | 0.16 | 2.11 | 1.25 | 2.11 | 1.25 | 2.02 | 1.45 |
| 2014 | 0.37 | 1.58 | 0.74 | 1.58 | 0.74 | 1.61 | 0.99 |
| 2015 | 0.19 | -1.34 | -2.15 | -1.34 | -2.15 | -1.22 | -1.78 |
| 2016 | -0.01 | -1.08 | -1.87 | -1.08 | -1.87 | -0.98 | -1.57 |
| 2017 | -0.23 | -1.49 | -2.27 | -1.49 | -2.27 | -1.40 | -1.97 |
| 2018 | 0.18 | 1.39 | 0.56 | 1.39 | 0.56 | 1.41 | 0.81 |
| 2019 | 0.02 | -0.01 | -0.77 | -0.01 | -0.77 | -0.43 | -0.96 |
| 2020 | 0.20 | 1.15 | 0.52 | 1.15 | 0.52 | 0.70 | 0.25 |
| 2021 | 0.43 | 1.78 | 1.17 | 1.78 | 1.17 | 1.27 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 30% of the gross P&L (18% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.50% against 0.63%).
- Against the market: long side 0.32% a year (Sharpe 0.21), short side 0.28% (Sharpe 0.18; positive = its names lagged the market); long share 53%. Raw: long 8.17%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.24% | -0.25 | 0.34 |
| mid | 93% | 0.58% | 0.59 | 0.37 |
| high | 46% | 0.29% | 0.37 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.070% | 11.2% | 985 |
| GPAC@2015-10-29 | PRPL | -0.058% | -9.2% | 442 |
| CSIQ@2006-11-09 | CSIQ | -0.057% | -9.1% | 2142 |
| GME@2004-01-02 | GME | 0.053% | 8.5% | 2285 |
| INSM@2004-01-02 | INSM | 0.051% | 8.1% | 2055 |
| CD@2004-01-02 | CAR | 0.051% | 8.1% | 2517 |
| IRTC@2016-10-20 | IRTC | -0.047% | -7.5% | 1048 |
| CARSw@2017-05-18 | CARS | -0.045% | -7.2% | 461 |
| INGN@2014-02-14 | INGN | 0.045% | 7.2% | 1616 |
| LJPC@2004-01-02 | LJPC | -0.044% | -7.1% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00245 | 110.5% | 0.2709% | 4.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00228 | 109.7% | 0.2496% | 4.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00230 | 103.9% | 0.2385% | 3.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00240 | 95.9% | 0.2302% | 3.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00246 | 92.5% | -0.2276% | -3.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00260 | 87.3% | 0.2266% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00172 | 130.4% | -0.2247% | -3.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00241 | 85.3% | 0.2059% | 3.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00220 | 92.8% | 0.2038% | 3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00186 | 103.9% | 0.1930% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.16 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **15,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
