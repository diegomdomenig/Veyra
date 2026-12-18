# r2_fl31_voluntary_disclosure_abnormal__sil_small

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1; the less liquid half only (63-session dollar-volume rank through t-1).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 18% / 56% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.16 |
| residual Sharpe after momentum and reversal | 0.37 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.38 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.38 | 1.40 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.50 |
| Sharpe, gross, best-net half-life | 0.36 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.37** | 0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.16 | 0.05 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.10 | -0.07 | 0.12 | -0.20 | 0.07 | -0.00 | -0.03 | 0.07 | 0.01 | -0.04 | 0.04 | -0.04 | -0.03 | 0.07 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.20 | -1.44% | 1.72% | 13.7% |
| 2 | -0.19 | 0.33 | -0.50% | 1.12% | 8.9% |
| 5 | -0.08 | 0.36 | -0.21% | 0.89% | 7.0% |
| 10 | -0.04 | 0.34 | -0.10% | 0.72% | 5.7% |
| 20 | 0.01 | 0.33 | 0.02% | 0.57% | 4.6% |
| 40 | 0.06 | 0.34 | 0.14% | 0.46% | 3.6% |
| 60 | 0.09 | 0.36 | 0.22% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.08 | 0.05 | 0.05 | 0.06 | 0.09 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.10 | 0.07 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -1.35 | -1.64 | -0.36 | -1.24 | -1.35 | -1.64 |
| 2013 | 0.12 | -0.07 | -0.40 | -0.08 | -1.03 | -0.07 | -0.40 |
| 2014 | -0.04 | 1.70 | 1.37 | -0.46 | -1.36 | 1.70 | 1.37 |
| 2015 | -0.11 | 0.85 | 0.59 | 0.51 | -0.28 | 0.85 | 0.59 |
| 2016 | 0.06 | 0.85 | 0.56 | 0.66 | -0.12 | 0.85 | 0.56 |
| 2017 | -0.03 | -0.72 | -1.04 | -1.05 | -1.83 | -0.72 | -1.04 |
| 2018 | 0.28 | 2.48 | 2.18 | 1.71 | 0.94 | 2.48 | 2.18 |
| 2019 | -0.12 | 0.85 | 0.60 | 0.13 | -0.55 | 0.85 | 0.60 |
| 2020 | -0.14 | -0.85 | -1.06 | -0.43 | -0.96 | -0.85 | -1.06 |
| 2021 | 0.48 | 0.58 | 0.33 | 1.62 | 0.92 | 0.58 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: 61% of the gross P&L (18% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.78% against 0.88%).
- Against the market: long side 0.25% a year (Sharpe 0.09), short side 0.64% (Sharpe 0.23; positive = its names lagged the market); long share 28%. Raw: long 8.12%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 178% | 1.57% | 0.75 | 0.63 |
| mid | -83% | -0.73% | -0.48 | 0.36 |
| high | 5% | 0.04% | 0.28 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.143% | 16.2% | 694 |
| FOLD@2007-05-31 | FOLD | 0.126% | 14.3% | 1782 |
| ESPR@2013-06-26 | ESPR | 0.124% | 14.0% | 1525 |
| IPAR@2004-01-02 | IPAR | 0.108% | 12.2% | 2319 |
| BXC@2004-12-14 | BXC | 0.097% | 11.0% | 217 |
| ALNY@2004-05-28 | ALNY | -0.097% | -11.0% | 2484 |
| CRC@2014-12-01 | CRC | -0.096% | -10.8% | 762 |
| PETS@2004-01-23 | PETS | -0.095% | -10.8% | 2517 |
| OMI@2004-01-02 | OMI | 0.095% | 10.7% | 506 |
| TROX@2012-06-18 | TROX | 0.094% | 10.6% | 1240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00505 | 171.6% | -0.8660% | -9.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00962 | 86.9% | 0.8354% | 9.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00765 | 92.5% | -0.7079% | -8.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00510 | 121.7% | 0.6206% | 7.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00755 | -81.4% | 0.6145% | 7.0% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00569 | 106.0% | 0.6025% | 6.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00893 | -62.9% | 0.5620% | 6.4% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00712 | 71.9% | 0.5120% | 5.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00818 | 58.6% | -0.4797% | -5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00237 | 193.5% | -0.4583% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.54% against 0.53%).
- Against the market: long side -0.58% a year (Sharpe -0.19), short side 1.13% (Sharpe 0.37; positive = its names lagged the market); long share -106%. Raw: long 7.29%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 183% | 0.98% | 0.44 | 0.64 |
| mid | -84% | -0.45% | -0.26 | 0.36 |
| high | 1% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.214% | 40.2% | 1103 |
| MGNX@2013-10-10 | MGNX | 0.209% | 39.2% | 620 |
| NLNK@2011-11-11 | NLNK | -0.178% | -33.4% | 896 |
| ITCI@2014-01-31 | ITCI | -0.123% | -23.1% | 1395 |
| CCXI@2012-02-08 | CCXI | 0.118% | 22.2% | 229 |
| ZONA@2004-01-02 | RPRX | 0.118% | 22.1% | 673 |
| SPPI@2004-01-02 | SPPI | 0.114% | 21.3% | 978 |
| TROX@2012-06-18 | TROX | 0.112% | 20.9% | 709 |
| VNDA@2006-04-12 | VNDA | -0.105% | -19.7% | 2097 |
| DVAX@2004-02-19 | DVAX | -0.102% | -19.2% | 776 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00832 | 230.9% | 1.9213% | 36.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00561 | 193.5% | -1.0859% | -20.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00407 | 172.2% | -0.7018% | -13.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00398 | 171.6% | -0.6835% | -12.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00798 | -85.4% | -0.6814% | -12.8% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00612 | 106.0% | 0.6490% | 12.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00555 | 96.0% | 0.5324% | 10.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00549 | 95.9% | -0.5267% | -9.9% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00730 | 71.9% | 0.5251% | 9.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00634 | -81.2% | -0.5146% | -9.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.00 | 6.58 |

## Trials

Trials in this window, every evaluation counted: **32,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
