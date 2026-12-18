# r2_fc1_growth_accel_sur__acc2_small

__acc2 in the less liquid half only (names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.14 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.50 |
| residual Sharpe after momentum and reversal | 0.61 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.53 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 4.14 | 4.07 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.63 |
| Sharpe, gross, best-net half-life | 0.52 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.61** | 0.19 | -0.04 | 0.17 |
| unsmoothed (h0) | 0.65 | 0.61 | 0.19 | -0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.02 | -0.03 | 0.03 | -0.05 | 0.44 | 0.04 | 0.06 | 0.16 | -0.16 | -0.19 | -0.10 | -0.08 | 0.13 | 0.25 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.65 | -0.02% | 1.15% | 9.1% |
| 2 | 0.01 | 0.50 | 0.03% | 0.76% | 6.0% |
| 5 | 0.03 | 0.42 | 0.06% | 0.59% | 4.7% |
| 10 | 0.08 | 0.42 | 0.17% | 0.49% | 3.9% |
| 20 | 0.18 | 0.49 | 0.40% | 0.43% | 3.4% |
| 40 | 0.23 | 0.52 | 0.53% | 0.39% | 3.1% |
| 60 | 0.23 | 0.51 | 0.54% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.26 | 0.27 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.25 | 0.23 | 0.22 | 0.20 | 0.17 | 0.17 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.20 | 1.37 | 2.20 | 1.37 | 2.72 | 2.38 |
| 2013 | 0.28 | 0.60 | -0.33 | 0.60 | -0.33 | 1.04 | 0.65 |
| 2014 | 0.13 | 0.61 | -0.23 | 0.61 | -0.23 | 1.22 | 0.86 |
| 2015 | 0.40 | 1.02 | 0.31 | 1.02 | 0.31 | 0.47 | 0.19 |
| 2016 | 0.25 | -0.22 | -0.98 | -0.22 | -0.98 | -0.59 | -0.90 |
| 2017 | 0.23 | 2.01 | 1.26 | 2.01 | 1.26 | 1.11 | 0.81 |
| 2018 | 0.17 | 0.03 | -0.83 | 0.03 | -0.83 | -2.12 | -2.48 |
| 2019 | 0.16 | 0.48 | -0.17 | 0.48 | -0.17 | -0.33 | -0.64 |
| 2020 | 0.35 | 0.34 | -0.05 | 0.34 | -0.05 | 0.35 | 0.16 |
| 2021 | 0.25 | 0.33 | -0.36 | 0.33 | -0.36 | 1.80 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -24% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.33% against 1.38%).
- Against the market: long side 1.27% a year (Sharpe 0.56), short side 0.11% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 9.14%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.92% | 0.54 | 0.66 |
| mid | 33% | 0.45% | 0.39 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.079% | 5.7% | 633 |
| ZONA@2004-01-02 | RPRX | 0.073% | 5.3% | 595 |
| MGNX@2013-10-10 | MGNX | 0.071% | 5.2% | 1474 |
| MNTA@2004-06-22 | MNTA | -0.067% | -4.8% | 1906 |
| GHL@2004-05-06 | GHL | -0.066% | -4.8% | 2111 |
| CENX@2004-01-02 | CENX | 0.066% | 4.8% | 1275 |
| OMER@2009-10-08 | OMER | -0.065% | -4.7% | 1556 |
| OSUR@2004-01-02 | OSUR | 0.062% | 4.5% | 1268 |
| ZOLT@2004-01-02 |  | -0.062% | -4.5% | 455 |
| ENTA@2013-03-21 | ENTA | 0.059% | 4.3% | 1789 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00322 | 230.9% | 0.7434% | 5.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00549 | 130.4% | 0.7156% | 5.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00333 | 170.8% | 0.5686% | 4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00323 | 172.2% | 0.5558% | 4.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00401 | 120.1% | -0.4810% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00243 | 151.2% | 0.3678% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00262 | 130.0% | -0.3400% | -2.5% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00541 | -60.9% | -0.3290% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00173 | 168.1% | -0.2908% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00286 | 95.1% | -0.2714% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.34 | -4.58 |

## Trials

Trials in this window, every evaluation counted: **56,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
