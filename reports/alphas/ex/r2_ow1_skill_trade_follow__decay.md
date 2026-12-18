# r2_ow1_skill_trade_follow__decay

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); linear decay over the 100 live sessions.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 18% / 17% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.18 |
| residual Sharpe after momentum and reversal | 0.51 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.09 |
| rank IC x 100 | 0.10 | 0.05 |
| IC t-stat | 2.11 | 1.02 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.55 |
| Sharpe, gross, best-net half-life | 0.34 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.41 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.51** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.51 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.09 | 0.04 | -0.01 | -0.02 | -0.06 | 0.10 | -0.06 | 0.01 | 0.04 | 0.02 | 0.06 | 0.03 | -0.08 | 0.03 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.43 | -0.60% | 0.99% | 7.9% |
| 2 | -0.24 | 0.39 | -0.36% | 0.69% | 5.5% |
| 5 | -0.22 | 0.34 | -0.33% | 0.59% | 4.6% |
| 10 | -0.28 | 0.23 | -0.43% | 0.52% | 4.1% |
| 20 | -0.39 | 0.08 | -0.59% | 0.46% | 3.6% |
| 40 | -0.45 | -0.01 | -0.68% | 0.40% | 3.2% |
| 60 | -0.45 | -0.04 | -0.69% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.11 | 0.10 | 0.11 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.09 | 0.10 | 0.10 | 0.08 | 0.08 | 0.06 | 0.06 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.54 | -1.61 | -0.54 | -1.61 | -0.27 | -0.95 |
| 2013 | 0.16 | 2.08 | 1.13 | 2.08 | 1.13 | 1.99 | 1.39 |
| 2014 | 0.38 | 1.68 | 0.77 | 1.68 | 0.77 | 1.83 | 1.20 |
| 2015 | 0.18 | -1.34 | -2.24 | -1.34 | -2.24 | -1.18 | -1.76 |
| 2016 | -0.03 | -1.09 | -1.93 | -1.09 | -1.93 | -1.10 | -1.70 |
| 2017 | -0.22 | -1.43 | -2.27 | -1.43 | -2.27 | -1.36 | -1.95 |
| 2018 | 0.18 | 1.44 | 0.55 | 1.44 | 0.55 | 1.43 | 0.81 |
| 2019 | 0.01 | -0.00 | -0.84 | -0.00 | -0.84 | -0.31 | -0.86 |
| 2020 | 0.20 | 1.14 | 0.45 | 1.14 | 0.45 | 0.79 | 0.32 |
| 2021 | 0.44 | 1.88 | 1.22 | 1.88 | 1.22 | 1.31 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: 25% of the gross P&L (18% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.51% against 0.65%).
- Against the market: long side 0.33% a year (Sharpe 0.22), short side 0.30% (Sharpe 0.19; positive = its names lagged the market); long share 52%. Raw: long 8.18%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.19% | -0.19 | 0.34 |
| mid | 88% | 0.57% | 0.58 | 0.37 |
| high | 41% | 0.27% | 0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.069% | 10.7% | 985 |
| CSIQ@2006-11-09 | CSIQ | -0.056% | -8.7% | 2142 |
| CD@2004-01-02 | CAR | 0.055% | 8.6% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.055% | -8.5% | 442 |
| INSM@2004-01-02 | INSM | 0.051% | 7.9% | 2055 |
| GME@2004-01-02 | GME | 0.050% | 7.7% | 2285 |
| CARSw@2017-05-18 | CARS | -0.048% | -7.4% | 461 |
| IRTC@2016-10-20 | IRTC | -0.046% | -7.1% | 1048 |
| SSRI@2004-01-02 | SSRM | 0.045% | 7.0% | 2372 |
| INGN@2014-02-14 | INGN | 0.045% | 7.0% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00247 | 109.7% | 0.2707% | 4.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00228 | 110.5% | 0.2523% | 3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00237 | 103.9% | 0.2458% | 3.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00249 | 92.5% | -0.2306% | -3.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00263 | 87.3% | 0.2294% | 3.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00233 | 95.9% | 0.2234% | 3.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00228 | 92.8% | 0.2117% | 3.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00244 | 85.3% | 0.2084% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00157 | 130.4% | -0.2045% | -3.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00189 | 103.9% | 0.1964% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.15 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **16,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
