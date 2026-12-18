# r2_fq46_intangible_adj_bp__big

The main score in the more liquid half (63-session dollar volume, previous session) only.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1051% / 12% / -522% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -1.02 |
| IC t-stat (Newey-West, 10 lags) | -3.09 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.23 |
| residual Sharpe after momentum and reversal | 0.34 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.23 |
| rank IC x 100 | -0.26 | -0.29 |
| IC t-stat | -3.09 | -2.82 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.69 |
| Sharpe, gross, best-net half-life | -0.03 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.56 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.34** | -0.32 | 0.01 | 0.42 |
| unsmoothed (h0) | 0.04 | 0.34 | -0.32 | 0.01 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | -0.16 | -0.03 | 0.08 | -0.00 | -0.61 | 0.02 | -0.42 | -0.11 | 0.34 | 0.48 | 0.33 | 0.23 | -0.27 | 0.56 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.04 | -0.69% | 0.52% | 4.1% |
| 2 | -0.29 | -0.03 | -0.65% | 0.34% | 2.7% |
| 5 | -0.31 | -0.06 | -0.69% | 0.29% | 2.3% |
| 10 | -0.33 | -0.10 | -0.74% | 0.27% | 2.2% |
| 20 | -0.35 | -0.12 | -0.77% | 0.25% | 2.0% |
| 40 | -0.35 | -0.13 | -0.77% | 0.24% | 1.9% |
| 60 | -0.35 | -0.12 | -0.75% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.25 | -0.26 | -0.26 | -0.26 | -0.27 | -0.26 | -0.26 | -0.27 | -0.27 | -0.26 | -0.25 | -0.26 | -0.26 | -0.27 | -0.27 | -0.26 | -0.27 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.51 | -0.83 | -0.51 | -0.83 | -0.56 | -0.81 |
| 2013 | -0.32 | 0.78 | 0.33 | 0.78 | 0.33 | 0.89 | 0.54 |
| 2014 | -0.13 | -0.38 | -0.78 | -0.38 | -0.78 | -0.29 | -0.59 |
| 2015 | -0.70 | -0.93 | -1.23 | -0.93 | -1.23 | -0.98 | -1.21 |
| 2016 | 0.34 | 1.68 | 1.32 | 1.68 | 1.32 | 1.67 | 1.40 |
| 2017 | -0.27 | -0.69 | -1.21 | -0.69 | -1.21 | -0.79 | -1.18 |
| 2018 | -0.07 | -0.16 | -0.55 | -0.16 | -0.55 | -0.16 | -0.46 |
| 2019 | -0.52 | -0.55 | -0.88 | -0.55 | -0.88 | -0.58 | -0.83 |
| 2020 | -0.41 | -0.14 | -0.43 | -0.14 | -0.43 | -0.50 | -0.73 |
| 2021 | -0.10 | 1.11 | 0.82 | 1.11 | 0.82 | 1.06 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 1051% of the gross P&L (12% of the absolute contributions); top 10 names: -522%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.18% against 0.08%).
- Against the market: long side 0.12% a year (Sharpe 0.06), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 151%. Raw: long 8.00%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 387% | 0.31% | 0.28 | 0.34 |
| high | -287% | -0.23% | -0.14 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LNG@2004-01-02 | LNG | -0.092% | -116.3% | 2517 |
| MU@2004-01-02 | MU | 0.084% | 105.7% | 2517 |
| RH@2012-11-02 | RH | -0.076% | -95.8% | 2054 |
| AVII@2004-01-02 | SRPT | 0.073% | 92.1% | 2224 |
| TDG@2006-03-15 | TDG | -0.071% | -89.3% | 2517 |
| URI@2004-01-02 | URI | -0.069% | -87.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.069% | -86.9% | 2517 |
| W@2014-10-02 | W | -0.065% | -81.6% | 1573 |
| MOH@2004-01-02 | MOH | -0.064% | -81.2% | 2147 |
| CNC@2004-01-02 | CNC | -0.064% | -81.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00220 | 140.1% | -0.3080% | -38.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00278 | 85.8% | -0.2388% | -30.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00192 | 108.0% | -0.2073% | -26.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00067 | 295.4% | -0.1974% | -24.9% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00369 | 50.1% | -0.1846% | -23.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00255 | 70.5% | -0.1798% | -22.7% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00387 | 44.2% | -0.1713% | -21.6% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00398 | 37.3% | 0.1487% | 18.8% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | -0.00368 | 40.1% | -0.1475% | -18.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00246 | 57.0% | 0.1404% | 17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.21 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **48,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
