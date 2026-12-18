# r2_fs88_line_item_withdrawal__swonly

Tag switches only (diagnostic: the line moved to another tag).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.21 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.21 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 985% / 47% / -97% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0082 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 2.2% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.15 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.25 | -0.25 |
| residual Sharpe after momentum and reversal | -0.21 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.22 |
| rank IC x 100 | 0.06 | -0.02 |
| IC t-stat | 0.20 | -0.08 |
| P&L t-stat, gross, unsmoothed | -0.80 | -0.80 |
| Sharpe, gross, best-net half-life | -0.13 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.13 | **-0.21** | 0.07 | 0.05 | 0.01 |
| unsmoothed (h0) | -0.25 | -0.30 | 0.08 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.05 | -0.03 | -0.02 | 0.04 | 0.09 | -0.06 | 0.03 | -0.00 | -0.06 | -0.05 | -0.06 | -0.04 | 0.11 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.25 | -1.43% | 0.46% | 3.6% |
| 2 | -0.42 | -0.27 | -1.43% | 0.39% | 3.1% |
| 5 | -0.34 | -0.20 | -1.19% | 0.36% | 2.8% |
| 10 | -0.40 | -0.26 | -1.39% | 0.33% | 2.6% |
| 20 | -0.36 | -0.22 | -1.19% | 0.31% | 2.5% |
| 40 | -0.27 | -0.13 | -0.90% | 0.28% | 2.2% |
| 60 | -0.35 | -0.20 | -1.06% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.18 | 0.18 | 0.17 | 0.10 | 0.14 | 0.10 | 0.17 | 0.19 | 0.19 | 0.15 | 0.15 | 0.19 | 0.10 | 0.12 | 0.10 | 0.09 | 0.15 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.65 | 1.54 | 1.34 | 1.47 | 1.18 | 1.54 | 1.34 |
| 2015 | 0.70 | 0.03 | -0.14 | -0.45 | -0.69 | 0.03 | -0.14 |
| 2016 | 0.01 | 0.46 | 0.30 | 1.02 | 0.82 | 0.46 | 0.30 |
| 2017 | -1.27 | -0.28 | -0.46 | -1.13 | -1.37 | -0.28 | -0.46 |
| 2018 | 3.16 | -0.23 | -0.38 | -1.31 | -1.53 | -0.23 | -0.38 |
| 2019 | 0.48 | 0.09 | -0.04 | 0.37 | 0.20 | 0.09 | -0.04 |
| 2020 | 0.56 | -0.35 | -0.51 | -0.72 | -0.91 | -0.35 | -0.51 |
| 2021 | -1.31 | -1.72 | -1.88 | -1.37 | -1.55 | -1.72 | -1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.13

- Top 1% of name-days: 985% of the gross P&L (47% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.66% against -0.43%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.46% (Sharpe -0.14; positive = its names lagged the market); long share -10%. Raw: long 4.32%, short -4.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | -0.33% | -0.15 | 0.24 |
| mid | 124% | -0.53% | -0.23 | 0.25 |
| high | -100% | 0.43% | 0.24 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACOR@2006-02-10 | ACOR | 0.325% | -75.1% | 1290 |
| EXLS@2006-10-20 | EXLS | -0.309% | 71.5% | 1878 |
| SM@2004-01-02 | SM | -0.262% | 60.7% | 1668 |
| AMD@2004-01-02 | AMD | -0.249% | 57.5% | 1280 |
| GMRK@2004-01-02 | GLF | 0.247% | -57.2% | 473 |
| CZR@2012-02-08 |  | 0.243% | -56.4% | 1521 |
| FD@2004-01-02 | M | 0.211% | -48.9% | 1857 |
| HMHC@2013-11-14 | HMHC | 0.204% | -47.3% | 1248 |
| CRI@2004-01-02 | CRI | 0.202% | -46.7% | 1878 |
| SGRY@2015-10-01 | SGRY | -0.192% | 44.6% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.03088 | -48.9% | 1.5112% | -35.0% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.02010 | -64.7% | 1.2993% | -30.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.01334 | 80.4% | -1.0720% | 24.8% |  |
| 2018-11-15 | ARNA@2004-01-02 | ARNA | -0.04957 | 21.6% | -1.0716% | 24.8% |  |
| 2018-08-28 | BRKS@2004-01-02 | BRKS | -0.02921 | 30.9% | -0.9028% | 20.9% |  |
| 2018-08-02 | CCRN@2004-01-02 | CCRN | -0.02580 | -31.6% | 0.8158% | -18.9% |  |
| 2020-03-18 | HMHC@2013-11-14 | HMHC | -0.02111 | -38.0% | 0.8019% | -18.6% |  |
| 2020-03-18 | WYNw@2006-07-19 | WYND | -0.02509 | -30.6% | 0.7664% | -17.8% |  |
| 2015-11-30 | GMRK@2004-01-02 | GLF | -0.03288 | 23.2% | -0.7642% | 17.7% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.01659 | 42.9% | -0.7121% | 16.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 440% of the gross P&L (50% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.88% against -0.84%).
- Against the market: long side 0.26% a year (Sharpe 0.19), short side -1.08% (Sharpe -0.31; positive = its names lagged the market); long share -32%. Raw: long 3.56%, short -4.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.15% | -0.07 | 0.18 |
| mid | 147% | -1.24% | -0.51 | 0.18 |
| high | -65% | 0.55% | 0.34 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARNA@2004-01-02 | ARNA | -0.370% | 44.0% | 768 |
| CRS@2004-01-02 | CRS | -0.273% | 32.5% | 1367 |
| SM@2004-01-02 | SM | -0.267% | 31.7% | 1157 |
| GNCMA@2004-01-02 |  | -0.241% | 28.7% | 763 |
| ACOR@2006-02-10 | ACOR | 0.240% | -28.6% | 890 |
| VDSI@2004-01-02 | OSPN | -0.214% | 25.5% | 1190 |
| SGRY@2015-10-01 | SGRY | -0.200% | 23.8% | 431 |
| BRKS@2004-01-02 | AZTA | -0.182% | 21.7% | 1367 |
| AIR@2004-01-02 | AIR | -0.177% | 21.1% | 1367 |
| FD@2004-01-02 | M | 0.176% | -20.9% | 1346 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.04339 | 80.4% | -3.4877% | 41.5% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | -0.03938 | -64.7% | 2.5459% | -30.3% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.02368 | 62.4% | -1.4777% | 17.6% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.02744 | -48.9% | 1.3424% | -16.0% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.02510 | 42.9% | -1.0774% | 12.8% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.03757 | 25.9% | -0.9718% | 11.6% |  |
| 2016-09-02 | DVAX@2004-02-19 | DVAX | -0.02624 | -31.6% | 0.8281% | -9.9% |  |
| 2021-06-10 | OCGN@2019-09-30 | OCGN | -0.02885 | -28.1% | 0.8119% | -9.7% |  |
| 2014-12-11 | ABCO@2004-01-02 | ABCO | -0.04496 | 18.0% | -0.8109% | 9.7% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | -0.02763 | 29.2% | -0.8070% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.05 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **48,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
