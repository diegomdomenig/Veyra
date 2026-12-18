# r2_sh13_long_seller_selloff_rebound__1530_hvrise_lowa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30: as __1530_hvfall_lowa on the high-volume risers (mirror).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.52** |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.65 / 1.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 33% / 7% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0103 / 4.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.62 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.41% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.52 | 1.47 |
| residual Sharpe after momentum and reversal | 1.65 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.44 |
| rank IC x 100 | 0.08 | -0.04 |
| IC t-stat | 0.55 | -0.28 |
| P&L t-stat, gross, unsmoothed | 4.51 | 4.55 |
| Sharpe, gross, best-net half-life | 0.54 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.52 | **1.65** | -0.03 | -0.10 | 0.02 |
| unsmoothed (h0) | 1.52 | 1.65 | -0.03 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.34 | -0.31 | -0.39 | 0.13 | -0.05 | -0.25 | -0.08 | 0.16 | 0.02 | 0.50 | -0.04 | -0.02 | 0.14 | 0.11 | -0.06 | 0.37 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.62 | 1.52 | -11.43% | 16.00% | 127.0% |
| 2 | -1.96 | 0.80 | -4.17% | 5.64% | 44.7% |
| 5 | -1.43 | 0.38 | -2.64% | 3.09% | 24.5% |
| 10 | -1.09 | 0.23 | -1.89% | 2.03% | 16.1% |
| 20 | -0.72 | 0.27 | -1.20% | 1.40% | 11.1% |
| 40 | -0.36 | 0.43 | -0.58% | 1.02% | 8.1% |
| 60 | -0.15 | 0.54 | -0.24% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.21 | -0.02 | 0.11 | 0.24 | 0.00 | 0.27 | -0.02 | -0.04 | 0.06 | 0.11 | 0.23 | 0.16 | 0.18 | 0.19 | 0.22 | 0.04 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 4.49 | -2.26 | 4.49 | -2.26 | 1.78 | 1.05 |
| 2013 | 0.13 | 2.19 | -5.33 | 2.19 | -5.33 | -0.25 | -1.13 |
| 2014 | 0.38 | 1.77 | -4.54 | 1.77 | -4.54 | 1.65 | 0.87 |
| 2015 | 0.06 | 2.79 | -3.15 | 2.79 | -3.15 | 0.95 | 0.24 |
| 2016 | -0.65 | 0.63 | -5.06 | 0.63 | -5.06 | 1.02 | 0.27 |
| 2017 | -0.68 | 0.75 | -5.05 | 0.75 | -5.05 | 0.59 | -0.22 |
| 2018 | -0.13 | 1.00 | -5.27 | 1.00 | -5.27 | 1.40 | 0.61 |
| 2019 | 0.64 | 4.16 | -1.75 | 4.16 | -1.75 | 1.39 | 0.71 |
| 2020 | 0.21 | 0.38 | -2.72 | 0.38 | -2.72 | -2.04 | -2.60 |
| 2021 | 0.48 | 0.10 | -3.83 | 0.10 | -3.83 | 0.21 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.52

- Top 1% of name-days: 187% of the gross P&L (33% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 4.58% against 4.82%).
- Against the market: long side 4.94% a year (Sharpe 1.44), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 103%. Raw: long 12.83%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 2.51% | 1.37 | 0.36 |
| mid | 37% | 1.77% | 0.98 | 0.34 |
| high | 11% | 0.53% | 0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.143% | -3.0% | 2175 |
| MLNX@2007-02-08 |  | 0.131% | 2.7% | 2092 |
| MSTR@2004-01-02 | MSTR | 0.108% | 2.2% | 2478 |
| PRVB@2018-07-24 | PRVB | -0.092% | -1.9% | 444 |
| CLVS@2011-11-16 | CLVS | 0.089% | 1.8% | 1913 |
| GME@2004-01-02 | GME | 0.085% | 1.8% | 2285 |
| NCLH@2013-01-18 | NCLH | 0.083% | 1.7% | 2014 |
| RIMM@2004-01-02 | BB | 0.082% | 1.7% | 2307 |
| BPA@2004-01-02 | ANIP | -0.077% | -1.6% | 1528 |
| ACOR@2006-02-10 | ACOR | 0.077% | 1.6% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.02723 | 33.2% | 0.9042% | 1.9% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.05469 | -16.1% | -0.8806% | -1.8% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | 0.01965 | 37.7% | 0.7406% | 1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00664 | 103.9% | 0.6895% | 1.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.01234 | 52.1% | 0.6433% | 1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00751 | 85.3% | 0.6403% | 1.3% |  |
| 2017-11-27 | BPA@2004-01-02 | ANIP | 0.05926 | -10.6% | -0.6263% | -1.3% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.02341 | 26.4% | 0.6170% | 1.3% |  |
| 2019-12-02 | ARWR@2004-09-03 | ARWR | 0.04554 | -13.3% | -0.6037% | -1.3% |  |
| 2018-12-26 | SPPI@2004-01-02 | SPPI | 0.03698 | 15.6% | 0.5765% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **43,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
