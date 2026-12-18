# r2_fq53_multiple_residual_quality__ctrl_rev21_small

Control: 1-month reversal (minus the log return over t-21 .. t-1) outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 10.6% |
| cost-model cost a year | 5.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 1.57% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.59 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.57 |
| residual Sharpe after momentum and reversal | 0.52 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.62 |
| rank IC x 100 | 0.00 | 0.02 |
| IC t-stat | 0.01 | 0.18 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.82 |
| Sharpe, gross, best-net half-life | 0.77 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.29 |
| best-net half-life | 5 | 5 |
| style R² | 0.40 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.77 | **0.52** | -0.21 | 0.62 | 0.39 |
| unsmoothed (h0) | 0.74 | 0.36 | -0.15 | 0.82 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.33 | 0.04 | -0.12 | 0.03 | 0.27 | -0.28 | -0.38 | -0.05 | -0.33 | 0.17 | 0.25 | 0.15 | 0.18 | -0.03 | 0.40 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.74 | -0.80% | 3.73% | 29.6% |
| 2 | 0.27 | 0.77 | 1.08% | 1.79% | 14.2% |
| 5 | 0.37 | 0.77 | 1.45% | 1.33% | 10.6% |
| 10 | 0.30 | 0.62 | 1.20% | 1.08% | 8.6% |
| 20 | 0.07 | 0.33 | 0.30% | 0.87% | 6.9% |
| 40 | -0.18 | 0.03 | -0.85% | 0.73% | 5.8% |
| 60 | -0.32 | -0.14 | -1.59% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.01 | 0.03 | -0.03 | -0.03 | -0.05 | -0.07 | -0.03 | -0.00 | 0.03 | 0.02 | 0.01 | -0.06 | -0.10 | -0.07 | -0.10 | -0.12 | -0.16 | -0.17 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.65 | 0.85 | 2.00 | 0.38 | 1.84 | 1.25 |
| 2013 | -0.34 | -1.60 | -2.42 | -1.61 | -3.27 | -1.52 | -2.13 |
| 2014 | -0.00 | -0.35 | -0.97 | -0.40 | -1.62 | -0.42 | -0.89 |
| 2015 | -0.26 | 0.56 | 0.02 | 0.48 | -0.59 | 0.18 | -0.22 |
| 2016 | 0.41 | 1.76 | 1.13 | 1.51 | 0.26 | 1.74 | 1.27 |
| 2017 | 0.42 | 1.14 | 0.39 | 0.94 | -0.53 | 1.17 | 0.59 |
| 2018 | -0.03 | 0.35 | -0.42 | 0.79 | -0.71 | 0.32 | -0.24 |
| 2019 | 0.09 | 0.74 | 0.10 | 0.41 | -0.82 | 0.77 | 0.28 |
| 2020 | -0.15 | 1.42 | 1.16 | 1.66 | 1.20 | 1.36 | 1.14 |
| 2021 | -0.10 | 1.25 | 0.79 | 0.75 | -0.11 | 1.51 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.77

- Top 1% of name-days: 88% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.31% against 3.12%).
- Against the market: long side 1.44% a year (Sharpe 0.42), short side 1.68% (Sharpe 0.66; positive = its names lagged the market); long share 46%. Raw: long 9.30%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.27% | 0.58 | 0.60 |
| mid | 52% | 1.62% | 0.74 | 0.34 |
| high | 7% | 0.23% | 0.27 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.098% | 3.1% | 2055 |
| ICPT@2012-10-11 | ICPT | -0.075% | -2.4% | 1747 |
| TGI@2004-01-02 | TGI | 0.072% | 2.3% | 1616 |
| GBX@2004-01-02 | GBX | 0.064% | 2.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.062% | -2.0% | 1471 |
| MRTX@2013-07-15 | MRTX | -0.061% | -2.0% | 758 |
| OSTK@2004-01-02 | OSTK | -0.059% | -1.9% | 2181 |
| OCN@2004-01-02 | OCN | 0.058% | 1.9% | 756 |
| LXU@2004-01-02 | LXU | -0.058% | -1.9% | 1592 |
| PTCT@2013-06-20 | PTCT | 0.058% | 1.9% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00242 | 295.4% | -0.7146% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00252 | 281.1% | -0.7089% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00195 | 193.5% | -0.3766% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00216 | 170.8% | 0.3692% | 1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00431 | 78.6% | -0.3386% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00264 | 119.6% | 0.3159% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00241 | 130.4% | 0.3147% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00215 | 130.0% | 0.2794% | 0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00484 | 55.7% | -0.2692% | -0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00280 | 96.0% | -0.2688% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 73% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 3.38% against 3.18%).
- Against the market: long side 1.43% a year (Sharpe 0.40), short side 1.75% (Sharpe 0.67; positive = its names lagged the market); long share 45%. Raw: long 9.29%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.27% | 0.56 | 0.60 |
| mid | 51% | 1.63% | 0.71 | 0.34 |
| high | 9% | 0.28% | 0.31 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.091% | 2.9% | 1971 |
| ICPT@2012-10-11 | ICPT | -0.075% | -2.4% | 892 |
| GBX@2004-01-02 | GBX | 0.069% | 2.2% | 2517 |
| TGI@2004-01-02 | TGI | 0.069% | 2.2% | 1611 |
| PTCT@2013-06-20 | PTCT | 0.064% | 2.0% | 1549 |
| PCR@2004-01-02 | TPC | 0.061% | 1.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.060% | -1.9% | 1471 |
| LXU@2004-01-02 | LXU | -0.060% | -1.9% | 1592 |
| MED@2004-01-02 | MED | -0.058% | -1.8% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.057% | 1.8% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00237 | 295.4% | -0.7015% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00227 | 281.1% | -0.6384% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00194 | 193.5% | -0.3758% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00210 | 170.8% | 0.3582% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00276 | 119.6% | 0.3305% | 1.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00394 | 78.6% | -0.3101% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00230 | 130.4% | 0.3003% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00166 | 172.2% | -0.2852% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00512 | 55.7% | -0.2850% | -0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00403 | 68.6% | -0.2767% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **68,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
