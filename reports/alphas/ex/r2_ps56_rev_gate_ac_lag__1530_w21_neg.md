# r2_ps56_rev_gate_ac_lag__1530_w21_neg

__1530_w21, the fade side only (rho_1 < 0).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 5.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | 0.0092 / 5.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.52 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 17.4% |
| cost-model cost a year | 6.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 0.78 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.32 | 0.71 |
| residual Sharpe after momentum and reversal | 1.14 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 0.83 |
| rank IC x 100 | 0.65 | 0.64 |
| IC t-stat | 5.55 | 4.43 |
| P&L t-stat, gross, unsmoothed | 3.58 | 2.28 |
| Sharpe, gross, best-net half-life | 0.43 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.32 | **1.14** | 0.01 | 0.16 | 0.07 |
| unsmoothed (h0) | 1.32 | 1.14 | 0.01 | 0.16 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.31 | 0.03 | -0.09 | 0.07 | 0.19 | -0.60 | -0.45 | -0.23 | -0.33 | 0.25 | 0.32 | 0.18 | 0.22 | -0.13 | 0.68 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.52 | 1.32 | -12.56% | 15.31% | 121.5% |
| 2 | -2.29 | 1.27 | -6.73% | 10.22% | 81.1% |
| 5 | -1.25 | 1.10 | -3.83% | 6.93% | 55.0% |
| 10 | -0.74 | 0.99 | -2.23% | 4.97% | 39.5% |
| 20 | -0.48 | 0.79 | -1.43% | 3.54% | 28.1% |
| 40 | -0.35 | 0.57 | -1.07% | 2.58% | 20.5% |
| 60 | -0.35 | 0.43 | -1.08% | 2.19% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.04 | -0.05 | 0.01 | -0.14 | -0.09 | -0.03 | -0.04 | -0.09 | -0.15 | -0.01 | 0.06 | 0.04 | 0.02 | -0.07 | -0.10 | -0.01 | 0.04 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.08 | -11.51 | -0.08 | -11.51 | 2.44 | 1.25 |
| 2013 | 0.63 | 2.02 | -9.70 | 2.02 | -9.70 | 0.54 | -0.76 |
| 2014 | 0.75 | 0.90 | -7.91 | 0.90 | -7.91 | -0.69 | -1.68 |
| 2015 | 0.98 | 1.96 | -6.20 | 1.96 | -6.20 | -0.96 | -1.71 |
| 2016 | 1.22 | 2.88 | -4.12 | 2.88 | -4.12 | 1.86 | 0.78 |
| 2017 | 0.78 | 1.61 | -8.64 | 1.61 | -8.64 | -0.42 | -1.54 |
| 2018 | 0.38 | 1.88 | -7.26 | 1.88 | -7.26 | 0.43 | -0.53 |
| 2019 | 0.51 | 1.22 | -7.79 | 1.22 | -7.79 | 1.20 | 0.20 |
| 2020 | 0.80 | 1.05 | -2.44 | 1.05 | -2.44 | 0.89 | 0.49 |
| 2021 | 0.37 | 1.10 | -4.33 | 1.10 | -4.33 | -0.18 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.32

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 3.13% against 3.00%).
- Against the market: long side 1.40% a year (Sharpe 1.16), short side 1.60% (Sharpe 1.30; positive = its names lagged the market); long share 47%. Raw: long 9.29%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.32% | 2.19 | 0.33 |
| mid | 18% | 0.55% | 0.52 | 0.33 |
| high | 4% | 0.13% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDOT@2010-07-22 | GDOT | 0.033% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.0% | 2013 |
| HA@2004-01-02 | HA | 0.030% | 1.0% | 2370 |
| SCHN@2004-01-02 | SCHN | 0.029% | 1.0% | 2517 |
| INT@2004-01-02 | INT | 0.028% | 0.9% | 2517 |
| AMHC@2004-01-02 | TVTY | 0.027% | 0.9% | 2517 |
| GES@2004-01-02 | GES | 0.026% | 0.9% | 2517 |
| WOR@2004-01-02 | WOR | 0.026% | 0.9% | 2517 |
| SEAS@2013-04-19 | SEAS | -0.026% | -0.9% | 1932 |
| TTS@2012-08-22 | TTS | 0.025% | 0.8% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2065% | -0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00068 | 281.1% | -0.1911% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00089 | 168.1% | -0.1496% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00115 | 130.0% | -0.1489% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1442% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00114 | 124.5% | 0.1425% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1152% | 0.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00113 | 101.1% | -0.1138% | -0.4% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00152 | 72.4% | -0.1100% | -0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00114 | 95.9% | -0.1096% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.45 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **67,545**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
