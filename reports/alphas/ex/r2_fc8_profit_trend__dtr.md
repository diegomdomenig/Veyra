# r2_fc8_profit_trend__dtr

Trend of the year-on-year changes: sum_j b_j (y[j] - y[j+4]) / 42 = (1.5 d0 + 0.5 d1 - 0.5 d2 - 1.5 d3) / 42 (recent changes against older ones).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -221% / 12% / -64% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.23 |
| residual Sharpe after momentum and reversal | 0.12 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.26 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 3.92 | 3.79 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.74 |
| Sharpe, gross, best-net half-life | 0.16 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.10 |
| best-net half-life | 2 | 0 |
| style R² | 0.25 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.12** | 0.19 | -0.05 | 0.22 |
| unsmoothed (h0) | 0.20 | 0.12 | 0.19 | -0.05 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.01 | 0.04 | -0.06 | -0.10 | 0.39 | 0.09 | -0.04 | 0.20 | -0.17 | -0.12 | -0.07 | -0.01 | 0.12 | 0.25 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.20 | -0.36% | 0.47% | 3.7% |
| 2 | -0.19 | 0.16 | -0.35% | 0.40% | 3.2% |
| 5 | -0.21 | 0.13 | -0.38% | 0.37% | 3.0% |
| 10 | -0.23 | 0.10 | -0.42% | 0.35% | 2.8% |
| 20 | -0.27 | 0.05 | -0.49% | 0.34% | 2.7% |
| 40 | -0.33 | -0.01 | -0.61% | 0.33% | 2.6% |
| 60 | -0.36 | -0.05 | -0.66% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.33 | 0.31 | 0.32 | 0.32 | 0.32 | 0.33 | 0.32 | 0.30 | 0.29 | 0.28 | 0.28 | 0.27 | 0.27 | 0.26 | 0.28 | 0.28 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.24 | 2.31 | 1.87 | 2.31 | 1.87 | 2.33 | 1.95 |
| 2013 | 0.06 | -0.50 | -1.12 | -0.50 | -1.12 | -0.40 | -0.95 |
| 2014 | 0.19 | 0.12 | -0.45 | 0.12 | -0.45 | 0.10 | -0.40 |
| 2015 | 0.13 | 0.36 | -0.17 | 0.36 | -0.17 | 0.31 | -0.17 |
| 2016 | 0.21 | -0.63 | -1.16 | -0.63 | -1.16 | -0.79 | -1.25 |
| 2017 | 0.56 | 1.98 | 1.48 | 1.98 | 1.48 | 2.02 | 1.57 |
| 2018 | 0.18 | -0.30 | -0.77 | -0.30 | -0.77 | -0.21 | -0.63 |
| 2019 | -0.06 | -0.91 | -1.37 | -0.91 | -1.37 | -1.11 | -1.53 |
| 2020 | 0.24 | -0.94 | -1.18 | -0.94 | -1.18 | -1.06 | -1.28 |
| 2021 | 0.72 | 1.10 | 0.79 | 1.10 | 0.79 | 1.12 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -221% of the gross P&L (12% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.41% against 0.36%).
- Against the market: long side 1.24% a year (Sharpe 0.66), short side -0.89% (Sharpe -0.55; positive = its names lagged the market); long share 353%. Raw: long 9.11%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.20% | 0.21 | 0.31 |
| mid | -59% | -0.21% | -0.22 | 0.32 |
| high | 103% | 0.37% | 0.39 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.150% | -41.8% | 2285 |
| IRTC@2016-10-20 | IRTC | -0.069% | -19.1% | 797 |
| NAV@2004-01-02 |  | -0.068% | -19.1% | 2167 |
| MU@2004-01-02 | MU | 0.065% | 18.0% | 2308 |
| TASR@2004-01-02 | AXON | -0.055% | -15.4% | 2115 |
| NIHD@2004-01-02 | NIHD | 0.053% | 14.7% | 383 |
| VRTX@2004-01-02 | VRTX | -0.052% | -14.5% | 2225 |
| SFIX@2017-11-17 | SFIX | -0.050% | -13.9% | 566 |
| TUP@2004-01-02 | TUP | 0.050% | 13.8% | 2216 |
| RH@2012-11-02 | RH | 0.050% | 13.8% | 1775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00303 | 134.8% | -0.4082% | -11.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00222 | 151.2% | 0.3361% | 9.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00279 | 103.9% | -0.2898% | -8.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00302 | 92.7% | -0.2802% | -7.8% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00499 | 51.7% | 0.2581% | 7.2% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00861 | -29.8% | -0.2566% | -7.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00298 | 67.9% | -0.2022% | -5.6% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | -0.00610 | -32.5% | 0.1983% | 5.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00139 | 130.0% | -0.1806% | -5.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00301 | -60.0% | 0.1805% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.13 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **48,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
