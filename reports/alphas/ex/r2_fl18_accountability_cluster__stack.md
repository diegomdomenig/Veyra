# r2_fl18_accountability_cluster__stack

FL18 stacked: the warnings alone plus the clusters (a warning paired with a 5.02 within 63 sessions counts twice), each weighted by distinct warning kinds in the 126 sessions to it, held flat for 126 sessions; z-transformed so the extra weight sizes the shorts.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.74 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.70 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -96% / 30% / -18% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.59 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 1.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.57 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.75 | 0.54 |
| residual Sharpe after momentum and reversal | 0.74 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.57 |
| rank IC x 100 | -0.46 | 0.03 |
| IC t-stat | -2.59 | 0.27 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.65 |
| Sharpe, gross, best-net half-life | 0.77 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.40 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.77 | **0.74** | 0.04 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.75 | 0.73 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.17 | 0.07 | -0.00 | -0.15 | 0.04 | -0.00 | -0.04 | 0.14 | -0.01 | 0.01 | 0.05 | 0.06 | -0.02 | 0.06 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.75 | 1.12% | 0.53% | 4.2% |
| 2 | 0.50 | 0.77 | 1.23% | 0.42% | 3.4% |
| 5 | 0.50 | 0.77 | 1.24% | 0.39% | 3.1% |
| 10 | 0.51 | 0.77 | 1.23% | 0.37% | 2.9% |
| 20 | 0.49 | 0.75 | 1.16% | 0.35% | 2.8% |
| 40 | 0.42 | 0.68 | 0.94% | 0.33% | 2.6% |
| 60 | 0.38 | 0.65 | 0.81% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.46 | -0.48 | -0.48 | -0.48 | -0.45 | -0.45 | -0.45 | -0.44 | -0.43 | -0.44 | -0.44 | -0.45 | -0.43 | -0.44 | -0.43 | -0.41 | -0.40 | -0.40 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | -1.26 | -1.59 | -1.39 | -1.78 | -1.26 | -1.59 |
| 2013 | -0.23 | 0.71 | 0.34 | 0.80 | 0.34 | 0.71 | 0.34 |
| 2014 | -0.87 | 2.25 | 1.93 | 2.10 | 1.69 | 2.25 | 1.93 |
| 2015 | -0.55 | 0.47 | 0.18 | 0.63 | 0.26 | 0.47 | 0.18 |
| 2016 | 0.09 | 0.43 | 0.18 | 0.29 | -0.01 | 0.43 | 0.18 |
| 2017 | -0.34 | -0.25 | -0.53 | -0.22 | -0.56 | -0.25 | -0.53 |
| 2018 | 0.37 | 2.32 | 2.04 | 1.89 | 1.57 | 2.32 | 2.04 |
| 2019 | -0.07 | 0.08 | -0.22 | 0.77 | 0.40 | 0.08 | -0.22 |
| 2020 | -0.24 | 1.01 | 0.77 | 0.98 | 0.70 | 1.01 | 0.77 |
| 2021 | -2.03 | 1.38 | 1.20 | 1.29 | 1.08 | 1.38 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.77

- Top 1% of name-days: -96% of the gross P&L (30% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.61% against 1.85%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 1.83% (Sharpe 0.62; positive = its names lagged the market); long share -0%. Raw: long 7.86%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.14% | 0.68 | 0.41 |
| mid | 44% | 0.82% | 0.52 | 0.33 |
| high | -6% | -0.11% | -0.09 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.168% | -9.1% | 547 |
| MARA@2014-07-28 | MARA | -0.166% | -9.0% | 251 |
| APPY@2007-08-28 | RIOT | 0.141% | 7.6% | 439 |
| FLR@2004-01-02 | FLR | -0.126% | -6.8% | 2517 |
| PTC@2004-01-02 | PAR | -0.108% | -5.8% | 442 |
| PUMP@2017-03-17 | PUMP | 0.103% | 5.6% | 525 |
| FD@2004-01-02 | M | -0.097% | -5.2% | 2496 |
| SOLR@2008-07-24 |  | 0.095% | 5.1% | 506 |
| ERI@2014-09-22 | CZR | -0.095% | -5.1% | 1177 |
| TRNE@2019-05-03 | DM | 0.092% | 4.9% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00428 | 199.7% | -0.8552% | -4.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00900 | 64.9% | -0.5836% | -3.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00766 | 72.5% | -0.5555% | -3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00575 | 85.8% | -0.4932% | -2.7% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00738 | -64.1% | 0.4725% | 2.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00502 | -85.4% | 0.4285% | 2.3% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00461 | -92.8% | 0.4275% | 2.3% | yes |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.00998 | -41.8% | 0.4168% | 2.3% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.00993 | -41.2% | 0.4086% | 2.2% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00902 | 42.4% | -0.3824% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -102% of the gross P&L (31% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.65% against 1.89%).
- Against the market: long side -0.11% a year (Sharpe -0.07), short side 1.97% (Sharpe 0.64; positive = its names lagged the market); long share -6%. Raw: long 7.76%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.07% | 0.62 | 0.41 |
| mid | 56% | 1.06% | 0.66 | 0.33 |
| high | -12% | -0.23% | -0.17 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.181% | -9.6% | 547 |
| MARA@2014-07-28 | MARA | -0.164% | -8.7% | 251 |
| APPY@2007-08-28 | RIOT | 0.155% | 8.2% | 439 |
| FLR@2004-01-02 | FLR | -0.109% | -5.8% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.108% | 5.7% | 442 |
| PTC@2004-01-02 | PAR | -0.107% | -5.6% | 442 |
| DXPE@2004-01-02 | DXPE | -0.102% | -5.4% | 2161 |
| ANF@2004-01-02 | ANF | -0.102% | -5.4% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.102% | 5.4% | 525 |
| CWH@2016-10-07 | CWH | 0.101% | 5.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00431 | 199.7% | -0.8613% | -4.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00956 | 72.5% | -0.6933% | -3.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00962 | 64.9% | -0.6239% | -3.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00778 | -75.9% | 0.5906% | 3.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00586 | 85.8% | -0.5025% | -2.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00656 | 76.2% | -0.4997% | -2.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00515 | -85.4% | 0.4394% | 2.3% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00679 | -64.1% | 0.4346% | 2.3% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.00902 | 45.2% | -0.4080% | -2.2% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.00982 | -41.2% | 0.4040% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.40 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **13,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
