# r2_nw71_busy_day_distraction__busy

As main with B as a dummy: z[k] on events with B >= 0.8 only (variant d).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 24% / -20% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.20 |
| residual Sharpe after momentum and reversal | 0.17 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.36 |
| rank IC x 100 | -0.07 | 0.07 |
| IC t-stat | -1.01 | 0.99 |
| P&L t-stat, gross, unsmoothed | -1.27 | -0.66 |
| Sharpe, gross, best-net half-life | 0.27 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.17** | 0.06 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.41 | -0.35 | 0.03 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.03 | 0.06 | -0.05 | 0.04 | 0.10 | -0.07 | 0.05 | 0.09 | -0.02 | 0.00 | 0.05 | 0.02 | 0.01 | 0.04 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.41 | -4.28% | 2.34% | 18.6% |
| 2 | -0.58 | -0.20 | -2.53% | 1.55% | 12.3% |
| 5 | -0.54 | -0.21 | -2.40% | 1.34% | 10.6% |
| 10 | -0.74 | -0.42 | -3.33% | 1.27% | 10.1% |
| 20 | -0.49 | -0.20 | -2.22% | 1.07% | 8.5% |
| 40 | -0.02 | 0.24 | -0.05% | 0.42% | 3.4% |
| 60 | 0.01 | 0.27 | 0.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.00 | 0.03 | 0.08 | 0.13 | 0.06 | 0.01 | -0.05 | -0.05 | -0.08 | -0.07 | 0.01 | -0.05 | -0.08 | -0.08 | -0.06 | 0.01 | -0.01 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.95 | 0.62 | -1.79 | -2.43 | 0.95 | 0.62 |
| 2013 | -0.20 | 1.11 | 0.78 | -0.30 | -1.07 | 1.11 | 0.78 |
| 2014 | -0.53 | -0.80 | -1.14 | -2.36 | -3.15 | -0.80 | -1.14 |
| 2015 | -0.06 | -1.92 | -2.20 | -1.18 | -1.80 | -1.92 | -2.20 |
| 2016 | -0.00 | 0.69 | 0.41 | 1.83 | 1.29 | 0.69 | 0.41 |
| 2017 | 0.26 | 1.82 | 1.50 | 0.33 | -0.15 | 1.82 | 1.50 |
| 2018 | -0.11 | 0.28 | 0.03 | -1.12 | -1.61 | 0.28 | 0.03 |
| 2019 | 0.12 | -0.15 | -0.41 | 0.59 | -0.03 | -0.15 | -0.41 |
| 2020 | -0.04 | 0.10 | -0.10 | -0.21 | -0.67 | 0.10 | -0.10 |
| 2021 | -0.07 | 0.74 | 0.55 | -0.68 | -1.06 | 0.74 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 61% of the gross P&L (24% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.49% against 0.67%).
- Against the market: long side 0.31% a year (Sharpe 0.14), short side 0.36% (Sharpe 0.15; positive = its names lagged the market); long share 46%. Raw: long 8.16%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.06% | -0.04 | 0.26 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | 107% | 0.72% | 0.52 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | 0.291% | 43.2% | 401 |
| NVAX@2004-01-02 | NVAX | -0.272% | -40.4% | 945 |
| CCw@2015-06-19 | CC | 0.191% | 28.3% | 1358 |
| SILK@2019-04-04 | SILK | -0.149% | -22.1% | 417 |
| PRTA@2012-12-21 | PRTA | 0.146% | 21.6% | 1484 |
| CBLK@2018-05-04 |  | 0.123% | 18.3% | 126 |
| CVM@2004-01-02 | CVM | -0.121% | -17.9% | 549 |
| TSLA@2010-06-29 | TSLA | -0.116% | -17.3% | 2517 |
| AERI@2013-10-25 | AERI | -0.115% | -17.0% | 1684 |
| TSRO@2012-06-28 |  | -0.111% | -16.5% | 1260 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-11 | UEPS@2005-08-03 | UEPS | -0.03288 | 30.5% | -1.0030% | -14.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00993 | 91.1% | 0.9045% | 13.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01127 | -75.9% | 0.8551% | 12.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00460 | 170.8% | -0.7859% | -11.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01497 | 50.0% | -0.7491% | -11.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.01286 | -57.8% | 0.7429% | 11.0% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.01289 | 49.8% | -0.6424% | -9.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00664 | 95.9% | 0.6374% | 9.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00844 | 70.0% | 0.5914% | 8.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00450 | 130.0% | 0.5846% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 56% of the gross P&L (18% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -1.70% against -1.84%).
- Against the market: long side -1.76% a year (Sharpe -0.54), short side -0.07% (Sharpe -0.02; positive = its names lagged the market); long share 96%. Raw: long 0.39%, short -2.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -60% | 1.10% | 0.49 | 0.09 |
| mid | 44% | -0.81% | -0.23 | 0.11 |
| high | 116% | -2.13% | -0.91 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.392% | 21.3% | 59 |
| TSRO@2012-06-28 | TSRO | -0.339% | 18.4% | 84 |
| FLR@2004-01-02 | FLR | -0.295% | 16.0% | 127 |
| CCXI@2012-02-08 | CCXI | 0.260% | -14.1% | 13 |
| VVUS@2004-01-02 | VVUS | -0.256% | 13.9% | 44 |
| VIR@2019-10-11 | VIR | -0.241% | 13.1% | 20 |
| RLYP@2013-11-15 | RLYP | -0.222% | 12.1% | 37 |
| PTIE@2004-01-02 | SAVA | -0.219% | 11.9% | 20 |
| NABI@2004-01-02 | VXRT | -0.214% | 11.6% | 29 |
| BIIB@2004-01-02 | BIIB | -0.207% | 11.2% | 166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.12513 | -29.3% | -3.6664% | 19.9% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.07851 | 39.2% | -3.0740% | 16.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03325 | 77.5% | -2.5784% | 14.0% |  |
| 2021-01-29 | NABI@2004-01-02 | VXRT | -0.07202 | 34.3% | -2.4707% | 13.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03749 | -61.9% | 2.3227% | -12.6% |  |
| 2020-03-13 | COTY@2013-06-13 | COTY | -0.07482 | 23.3% | -1.7458% | 9.5% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | -0.05174 | 31.5% | -1.6286% | 8.9% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.06094 | -26.7% | -1.6245% | 8.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.02773 | 57.0% | -1.5801% | 8.6% |  |
| 2020-03-13 | PYPL@2015-07-20 | PYPL | 0.10868 | 13.6% | 1.4785% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **81,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
