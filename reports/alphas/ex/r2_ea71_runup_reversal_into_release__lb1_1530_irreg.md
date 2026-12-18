# r2_ea71_runup_reversal_into_release__lb1_1530_irreg

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), irregular reporters only (REG above 3 sessions or unknown), no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.87 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 28% / -5% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 4.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0156 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -4.34 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 25.4% |
| cost-model cost a year | 25.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 2.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.74 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.68 |
| residual Sharpe after momentum and reversal | 0.73 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.81 |
| rank IC x 100 | 0.40 | 0.39 |
| IC t-stat | 4.62 | 4.20 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.33 |
| Sharpe, gross, best-net half-life | 0.80 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.03 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.73** | -0.02 | 0.13 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.75 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.06 | -0.02 | 0.01 | 0.07 | -0.00 | -0.13 | 0.04 | -0.08 | -0.01 | 0.01 | -0.03 | -0.03 | -0.00 | 0.03 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.76 | -1.44% | 6.14% | 48.7% |
| 2 | 0.04 | 0.80 | 0.16% | 3.20% | 25.4% |
| 5 | -0.28 | 0.43 | -0.99% | 2.39% | 19.0% |
| 10 | -0.22 | 0.45 | -0.76% | 2.15% | 17.1% |
| 20 | -0.20 | 0.33 | -0.67% | 1.58% | 12.5% |
| 40 | -0.48 | -0.14 | -1.29% | 0.70% | 5.6% |
| 60 | -0.51 | -0.18 | -1.34% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.16 | -0.10 | 0.01 | -0.17 | -0.05 | -0.06 | -0.20 | 0.01 | -0.01 | -0.09 | -0.02 | 0.01 | 0.03 | 0.13 | -0.12 | -0.07 | 0.01 | 0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.48 | 1.72 | 0.86 | 1.31 | 0.22 | 1.72 | 0.86 |
| 2014 | 0.93 | -1.09 | -2.42 | 1.11 | -0.71 | -1.09 | -2.42 |
| 2015 | 0.50 | 2.04 | 1.23 | 1.49 | 0.42 | 2.04 | 1.23 |
| 2016 | 0.24 | 2.01 | 1.20 | 1.47 | 0.45 | 2.01 | 1.20 |
| 2017 | 0.06 | -0.04 | -0.76 | -0.40 | -1.33 | -0.04 | -0.76 |
| 2018 | 0.30 | 0.08 | -0.65 | 0.10 | -0.75 | 0.08 | -0.65 |
| 2019 | -0.17 | 0.29 | -0.43 | -0.06 | -1.00 | 0.29 | -0.43 |
| 2020 | 0.19 | 2.03 | 1.26 | 0.94 | 0.06 | 2.03 | 1.26 |
| 2021 | 0.77 | 0.04 | -0.67 | 1.26 | 0.24 | 0.04 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 42% of the gross P&L (28% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.59% against 3.46%).
- Against the market: long side 1.18% a year (Sharpe 0.32), short side 2.28% (Sharpe 0.67; positive = its names lagged the market); long share 34%. Raw: long 5.09%, short -1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.48% | 0.52 | 0.14 |
| mid | 37% | 1.29% | 0.48 | 0.13 |
| high | 20% | 0.69% | 0.34 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | -0.319% | -9.2% | 129 |
| ADPT@2014-06-25 | ADPT | -0.299% | -8.6% | 58 |
| CDLX@2018-02-09 | CDLX | 0.251% | 7.2% | 48 |
| THRX@2004-10-05 | INVA | -0.212% | -6.1% | 235 |
| METH@2004-01-09 | MEI | 0.212% | 6.1% | 41 |
| PLAN@2018-10-12 | PLAN | 0.187% | 5.4% | 19 |
| TWLO@2016-06-23 | TWLO | -0.186% | -5.4% | 172 |
| DXPE@2004-01-02 | DXPE | 0.180% | 5.2% | 312 |
| LULU@2007-07-30 | LULU | 0.158% | 4.6% | 11 |
| FHB@2016-08-04 | FHB | -0.155% | -4.5% | 165 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-26 | CRM@2004-06-23 | CRM | -0.11034 | 26.0% | -2.8737% | -8.3% |  |
| 2013-06-11 | LULU@2007-07-30 | LULU | -0.10602 | -17.5% | 1.8594% | 5.4% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.04247 | 43.1% | 1.8290% | 5.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.02468 | -57.4% | -1.4169% | -4.1% |  |
| 2019-07-22 | CADE@2017-04-13 | CADE | -0.07328 | -19.1% | 1.4014% | 4.1% |  |
| 2013-01-31 | JDSU@2004-01-02 | JDSU | 0.07772 | 17.0% | 1.3225% | 3.8% |  |
| 2013-01-25 | SCSC@2004-01-02 | SCSC | -0.08836 | -14.5% | 1.2816% | 3.7% |  |
| 2020-08-26 | PLAN@2018-10-12 | PLAN | 0.05233 | 21.6% | 1.1305% | 3.3% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | 0.02927 | -38.4% | -1.1238% | -3.3% |  |
| 2018-01-26 | FHB@2016-08-04 | FHB | 0.17206 | -6.3% | -1.0911% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 0% of the gross P&L (20% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 4.84% against 4.78%).
- Against the market: long side 1.20% a year (Sharpe 0.23), short side 3.57% (Sharpe 0.79; positive = its names lagged the market); long share 25%. Raw: long 4.70%, short 0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 3.63% | 0.75 | 0.11 |
| mid | 13% | 0.62% | 0.16 | 0.11 |
| high | 11% | 0.53% | 0.19 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.613% | 12.8% | 14 |
| CDLX@2018-02-09 | CDLX | 0.399% | 8.4% | 12 |
| ADPT@2014-06-25 | ADPT | -0.313% | -6.5% | 25 |
| CRM@2004-06-23 | CRM | -0.273% | -5.7% | 43 |
| SEDG@2015-03-26 | SEDG | 0.217% | 4.5% | 62 |
| DXPE@2004-01-02 | DXPE | 0.215% | 4.5% | 86 |
| DKS@2004-01-02 | DKS | 0.198% | 4.1% | 13 |
| INGN@2014-02-14 | INGN | -0.195% | -4.1% | 47 |
| KPTI@2013-11-06 | KPTI | 0.194% | 4.1% | 29 |
| TRIP@2011-12-21 | TRIP | 0.189% | 4.0% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.13555 | 43.1% | 5.8374% | 12.2% |  |
| 2020-03-04 | CDLX@2018-02-09 | CDLX | -0.08006 | -36.7% | 2.9397% | 6.2% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.05155 | 55.4% | -2.8539% | -6.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.04363 | -57.4% | -2.5045% | -5.2% |  |
| 2020-08-26 | CRM@2004-06-23 | CRM | -0.08969 | 26.0% | -2.3360% | -4.9% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.07657 | -29.4% | -2.2516% | -4.7% |  |
| 2021-08-12 | AZPN@2004-01-02 | AZPN | 0.15472 | -11.8% | -1.8247% | -3.8% |  |
| 2013-09-04 | FRAN@2011-07-22 | FRAN | 0.06628 | -25.9% | -1.7191% | -3.6% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.02818 | 58.3% | 1.6418% | 3.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.02556 | -64.0% | 1.6360% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.24 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **70,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
