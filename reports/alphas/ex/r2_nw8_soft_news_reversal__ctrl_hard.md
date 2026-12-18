# r2_nw8_soft_news_reversal__ctrl_hard

Contrast: the main's score where k had a non-LIST hard corporate (CORP) article.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.29 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 205% / 28% / -6% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.26% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.40 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.17 | 0.12 |
| residual Sharpe after momentum and reversal | 0.29 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.37 |
| rank IC x 100 | -0.01 | -0.05 |
| IC t-stat | -0.15 | -0.94 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.37 |
| Sharpe, gross, best-net half-life | 0.08 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.52 |
| best-net half-life | 20 | 20 |
| style R² | 0.42 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.29** | -0.16 | 0.25 | 0.22 |
| unsmoothed (h0) | 0.17 | -0.11 | -0.13 | 0.58 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.30 | -0.01 | -0.10 | 0.07 | 0.16 | -0.51 | -0.17 | -0.17 | -0.29 | 0.26 | 0.26 | 0.17 | 0.18 | -0.16 | 0.42 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | 0.17 | -9.15% | 9.84% | 78.1% |
| 2 | -1.00 | 0.35 | -3.56% | 4.55% | 36.1% |
| 5 | -0.67 | 0.43 | -1.69% | 2.54% | 20.2% |
| 10 | -0.59 | 0.29 | -1.20% | 1.53% | 12.2% |
| 20 | -0.56 | 0.08 | -1.06% | 0.97% | 7.7% |
| 40 | -0.59 | -0.12 | -1.17% | 0.69% | 5.5% |
| 60 | -0.59 | -0.19 | -1.25% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.06 | -0.04 | -0.08 | -0.07 | -0.07 | -0.08 | -0.04 | 0.00 | -0.05 | -0.04 | -0.03 | -0.08 | -0.08 | -0.11 | -0.03 | 0.03 | 0.05 | 0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.50 | 0.06 | 1.78 | -0.74 | 0.58 | -0.19 |
| 2013 | -0.14 | -0.23 | -1.86 | -1.04 | -3.78 | -0.48 | -1.46 |
| 2014 | 0.12 | 0.68 | -0.77 | 1.00 | -1.54 | 0.14 | -0.67 |
| 2015 | -0.31 | -0.57 | -1.78 | -1.05 | -3.12 | -0.66 | -1.39 |
| 2016 | -0.06 | 1.10 | -0.25 | 1.07 | -0.80 | 0.88 | 0.10 |
| 2017 | -0.06 | -1.14 | -2.59 | -1.11 | -3.18 | -1.48 | -2.31 |
| 2018 | 0.24 | 0.72 | -0.44 | 1.62 | -0.28 | 0.31 | -0.42 |
| 2019 | 0.13 | 0.43 | -0.70 | 0.04 | -1.64 | 0.58 | -0.09 |
| 2020 | -0.35 | 0.50 | -0.12 | -0.79 | -1.89 | 0.64 | 0.26 |
| 2021 | -0.00 | 1.12 | 0.17 | 0.85 | -0.84 | -0.44 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: 205% of the gross P&L (28% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.02% against 1.10%).
- Against the market: long side 0.48% a year (Sharpe 0.23), short side 0.62% (Sharpe 0.29; positive = its names lagged the market); long share 43%. Raw: long 8.34%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.60% | 0.45 | 0.28 |
| mid | 8% | 0.09% | 0.06 | 0.32 |
| high | 38% | 0.42% | 0.30 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.127% | -11.5% | 791 |
| GME@2004-01-02 | GME | -0.099% | -9.0% | 2206 |
| OMER@2009-10-08 | OMER | 0.089% | 8.0% | 1742 |
| RIMM@2004-01-02 | BB | -0.082% | -7.5% | 2307 |
| RECN@2004-01-02 | RGP | 0.079% | 7.2% | 2327 |
| REVG@2017-01-27 | REVG | 0.074% | 6.7% | 519 |
| TLRY@2018-07-19 | TLRY | 0.071% | 6.4% | 485 |
| CMN@2004-01-02 |  | -0.069% | -6.3% | 2390 |
| VRX@2004-01-02 | BHC | -0.069% | -6.2% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.068% | 6.2% | 405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00929 | 57.0% | -0.5297% | -4.8% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.01238 | -39.7% | 0.4910% | 4.5% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | 0.01257 | 35.1% | 0.4414% | 4.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00824 | 51.7% | 0.4262% | 3.9% |  |
| 2018-01-04 | INSY@2013-05-02 | INSY | -0.01613 | -26.3% | 0.4244% | 3.9% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.01939 | -21.1% | -0.4081% | -3.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00486 | 83.9% | 0.4075% | 3.7% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.00997 | -40.7% | -0.4055% | -3.7% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | -0.01230 | 31.5% | -0.3870% | -3.5% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | 0.02278 | -16.8% | -0.3820% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 165% of the gross P&L (18% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.54% against 0.94%).
- Against the market: long side 0.20% a year (Sharpe 0.05), short side 0.73% (Sharpe 0.18; positive = its names lagged the market); long share 22%. Raw: long 8.27%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.73% | 0.24 | 0.26 |
| mid | 29% | 0.27% | 0.08 | 0.31 |
| high | -7% | -0.06% | -0.02 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.491% | -52.3% | 68 |
| AVII@2004-01-02 | SRPT | 0.371% | 39.5% | 385 |
| HRTX@2014-01-23 | HRTX | 0.273% | 29.1% | 196 |
| INSY@2013-05-02 | INSY | -0.265% | -28.2% | 179 |
| DSW@2005-06-29 | DBI | 0.208% | 22.2% | 197 |
| RAD@2004-01-02 | RAD | -0.186% | -19.8% | 204 |
| VRNT@2004-01-02 | VRNT | 0.181% | 19.3% | 203 |
| CARA@2014-01-31 | CARA | -0.176% | -18.8% | 140 |
| GCO@2004-01-02 | GCO | 0.175% | 18.6% | 228 |
| AMBA@2012-10-10 | AMBA | -0.155% | -16.6% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03979 | 73.9% | 2.9384% | 31.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.04731 | 57.0% | -2.6966% | -28.8% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | -0.06718 | -23.5% | 1.5782% | 16.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01699 | 85.2% | 1.4467% | 15.5% |  |
| 2016-01-04 | TDSC@2004-01-02 | DDD | 0.10840 | 13.1% | 1.4221% | 15.2% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | -0.03858 | 29.7% | -1.1448% | -12.2% |  |
| 2020-06-24 | ABM@2004-01-02 | ABM | -0.16892 | -6.4% | 1.0844% | 11.6% |  |
| 2015-09-25 | HRTX@2014-01-23 | HRTX | -0.06224 | -17.2% | 1.0720% | 11.4% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | 0.05998 | 17.8% | 1.0675% | 11.4% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.03084 | -32.3% | -0.9977% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.08 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **64,073**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
