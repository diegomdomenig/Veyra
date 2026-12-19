# r2_pa59_ll_overnight_peer_gap__bal_p2

PA59 balanced legs (ON-t) with the peer leg at twice the own leg's weight.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.54 |
| Sharpe, net, traded one session later | -1.52 |
| Sharpe, net of the cost model ($100M) | -3.14 |
| annual return, net of 5 bps | -2.19% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.71 |
| residual Sharpe after momentum and reversal | 0.86 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.18 | 0.15 |
| IC t-stat | 2.91 | 2.17 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.47 |
| Sharpe, gross, best-net half-life | -0.09 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.35 | -1.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.86** | 0.02 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.88 | 0.86 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | 0.04 | 0.01 | -0.03 | -0.10 | 0.36 | 0.14 | 0.10 | 0.09 | -0.20 | -0.19 | -0.10 | -0.07 | 0.13 | 0.20 | -1.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.54 | 0.88 | -15.25% | 16.08% | 127.6% |
| 2 | -7.44 | 0.21 | -9.65% | 9.67% | 76.8% |
| 5 | -5.21 | -0.20 | -6.92% | 6.41% | 50.9% |
| 10 | -3.77 | -0.33 | -5.22% | 4.51% | 35.8% |
| 20 | -2.56 | -0.28 | -3.78% | 3.12% | 24.7% |
| 40 | -1.71 | -0.17 | -2.70% | 2.17% | 17.2% |
| 60 | -1.35 | -0.09 | -2.19% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.01 | -0.13 | 0.03 | 0.01 | 0.00 | 0.01 | -0.00 | -0.04 | -0.05 | -0.10 | 0.04 | -0.00 | -0.15 | 0.04 | -0.03 | 0.03 | -0.04 | -0.11 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.23 | -17.55 | 0.23 | -17.55 | 0.51 | -1.25 |
| 2013 | 0.34 | 1.79 | -16.99 | 1.79 | -16.99 | 1.14 | -0.92 |
| 2014 | 0.13 | 0.19 | -15.38 | 0.19 | -15.38 | -1.45 | -3.17 |
| 2015 | 0.08 | -0.20 | -13.65 | -0.20 | -13.65 | 0.85 | -0.37 |
| 2016 | -0.02 | 0.81 | -12.87 | 0.81 | -12.87 | -1.24 | -2.74 |
| 2017 | 0.35 | 2.57 | -13.39 | 2.57 | -13.39 | 0.81 | -0.99 |
| 2018 | 0.12 | 0.88 | -14.23 | 0.88 | -14.23 | 0.04 | -1.63 |
| 2019 | 0.54 | 2.38 | -12.52 | 2.38 | -12.52 | 0.25 | -1.28 |
| 2020 | 0.37 | 1.24 | -7.60 | 1.24 | -7.60 | 0.03 | -0.63 |
| 2021 | -0.09 | -0.27 | -11.20 | -0.27 | -11.20 | -1.25 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.07% against 1.08%).
- Against the market: long side 0.34% a year (Sharpe 0.41), short side 0.74% (Sharpe 0.91; positive = its names lagged the market); long share 31%. Raw: long 8.22%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.38% | 0.55 | 0.29 |
| mid | 32% | 0.34% | 0.48 | 0.32 |
| high | 33% | 0.36% | 0.43 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.038% | 3.5% | 542 |
| FD@2004-01-02 | M | 0.036% | 3.4% | 2492 |
| ECA@2004-01-02 | ECA | 0.029% | 2.7% | 1862 |
| TDSC@2004-01-02 | DDD | -0.028% | -2.6% | 2430 |
| BWS@2004-01-02 | CAL | 0.028% | 2.6% | 2517 |
| COUP@2016-10-06 | COUP | -0.025% | -2.4% | 942 |
| KRA@2009-12-17 | KRA | 0.025% | 2.3% | 2517 |
| HEES@2006-01-31 | HEES | 0.024% | 2.2% | 2265 |
| EXPR@2010-05-13 | EXPR | -0.024% | -2.2% | 1822 |
| VRX@2004-01-02 | BHC | 0.023% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1947% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1840% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00103 | 146.0% | -0.1497% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00086 | 168.1% | 0.1439% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1330% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1259% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00097 | 114.4% | 0.1106% | 1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00090 | 121.7% | -0.1090% | -1.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00112 | 87.0% | 0.0974% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00032 | 295.4% | -0.0932% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.14 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **89,105**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
