# r2_ow67_13d_first_fast__small_h3

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, H = 3.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.03 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -815% / 53% / -445% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -4.03 |
| annual return, net of 5 bps | -3.09% |
| daily turnover | 21.2% |
| cost-model cost a year | 40.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.21.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.05 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.02 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.06 |
| rank IC x 100 | 0.82 | 0.06 |
| IC t-stat | 2.28 | 0.27 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.16 |
| Sharpe, gross, best-net half-life | -0.03 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.34 |
| best-net half-life | 2 | 60 |
| style R² | 0.01 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.03 | **0.02** | -0.08 | -0.10 | 0.00 |
| unsmoothed (h0) | -0.04 | -0.01 | -0.05 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.00 | 0.01 | 0.01 | -0.02 | -0.05 | 0.02 | -0.02 | 0.03 | 0.01 | -0.01 | -0.01 | -0.02 | 0.01 | 0.01 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.04 | -4.09% | 3.70% | 29.4% |
| 2 | -0.37 | -0.03 | -3.09% | 2.67% | 21.2% |
| 5 | -0.64 | -0.40 | -5.08% | 1.68% | 13.3% |
| 10 | -0.84 | -0.63 | -5.00% | 0.99% | 7.8% |
| 20 | -0.64 | -0.45 | -2.93% | 0.62% | 4.9% |
| 40 | -0.52 | -0.34 | -2.19% | 0.51% | 4.1% |
| 60 | -0.47 | -0.29 | -1.93% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.62 | 0.34 | 0.52 | 0.40 | 0.39 | -0.03 | 0.02 | 0.39 | 0.28 | 0.47 | 0.46 | 0.60 | 0.54 | 0.72 | 1.08 | 1.06 | 0.99 | 0.77 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -2.29 | -2.59 | -0.62 | -1.19 | -2.29 | -2.59 |
| 2013 | -0.08 | 0.59 | 0.12 | 0.64 | -0.12 | 0.59 | 0.12 |
| 2014 | 2.20 | 0.69 | 0.27 | -0.01 | -0.79 | 0.69 | 0.27 |
| 2015 | 1.51 | 0.21 | -0.17 | -0.19 | -0.84 | 0.21 | -0.17 |
| 2016 | 0.88 | 1.77 | 1.38 | 1.33 | 0.70 | 1.77 | 1.38 |
| 2017 | -0.37 | 0.34 | 0.04 | 0.21 | -0.27 | 0.34 | 0.04 |
| 2018 | -0.73 | 1.00 | 0.57 | 0.79 | 0.24 | 1.00 | 0.57 |
| 2019 | 1.00 | -1.15 | -1.58 | -0.88 | -1.43 | -1.15 | -1.58 |
| 2020 | 0.32 | -1.34 | -1.56 | -1.62 | -1.92 | -1.34 | -1.56 |
| 2021 | 3.44 | 0.40 | 0.08 | 0.93 | 0.46 | 0.40 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.03

- Top 1% of name-days: -815% of the gross P&L (53% of the absolute contributions); top 10 names: -445%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.22% against -0.25%).
- Against the market: long side 0.02% a year (Sharpe 0.00), short side -0.24% (Sharpe -0.09; positive = its names lagged the market); long share -8%. Raw: long 5.09%, short -5.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -163% | 0.41% | 0.06 | 0.30 |
| mid | 384% | -0.97% | -0.18 | 0.24 |
| high | -121% | 0.30% | 0.20 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.813% | 323.4% | 1747 |
| CWEI@2004-01-02 |  | 0.774% | -307.6% | 919 |
| BSFT@2010-06-16 |  | 0.692% | -275.3% | 1087 |
| SWIR@2004-01-02 | SWIR | 0.603% | -239.7% | 1343 |
| GORO@2010-08-30 | GORO | -0.502% | 199.6% | 320 |
| GLNG@2004-01-02 | GLNG | -0.498% | 198.0% | 1747 |
| CRSP@2016-10-19 | CRSP | 0.470% | -186.8% | 656 |
| EROS@2013-11-13 | EROS | -0.458% | 182.2% | 717 |
| KNL@2004-12-14 |  | 0.429% | -170.6% | 1670 |
| LXU@2004-01-02 | LXU | 0.424% | -168.7% | 1119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 226.5% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32370 | 17.3% | 5.5934% | -222.7% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35795 | -15.5% | -5.5571% | 221.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.06391 | -73.9% | -4.7230% | 188.0% |  |
| 2014-11-05 | BSFT@2010-06-16 | BSFT | 0.26045 | 17.8% | 4.6268% | -184.2% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.21325 | -21.2% | -4.5152% | 179.7% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.19052 | -20.1% | -3.8233% | 152.2% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.15440 | 22.6% | 3.4945% | -139.1% |  |
| 2018-12-04 | NCS@2004-01-02 | NCS | 0.33974 | -9.9% | -3.3655% | 134.0% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.10194 | -31.4% | -3.2032% | 127.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -97% of the gross P&L (54% of the absolute contributions); top 10 names: 457%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.29% against -0.29%).
- Against the market: long side -1.82% a year (Sharpe -0.24), short side 1.55% (Sharpe 0.66; positive = its names lagged the market); long share 689%. Raw: long 1.10%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -146% | 0.42% | 0.07 | 0.17 |
| mid | 605% | -1.76% | -0.38 | 0.13 |
| high | -359% | 1.04% | 0.79 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.771% | 265.4% | 1017 |
| VRTU@2007-08-03 |  | -0.621% | 213.9% | 563 |
| AXON@2015-06-11 | AXON | 0.593% | -204.2% | 92 |
| BNFT@2013-09-18 | BNFT | -0.515% | 177.5% | 578 |
| CAND@2004-01-02 | ICON | -0.493% | 169.8% | 590 |
| CWEI@2004-01-02 | CWEI | 0.481% | -165.5% | 536 |
| CUTR@2004-03-31 | CUTR | 0.417% | -143.5% | 401 |
| GLNG@2004-01-02 | GLNG | -0.405% | 139.3% | 1017 |
| GORO@2010-08-30 | GORO | -0.401% | 138.2% | 193 |
| FINL@2004-01-02 |  | 0.390% | -134.2% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 257.1% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 196.3% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 191.7% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -151.0% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -128.6% |  |
| 2016-03-29 | CWEI@2004-01-02 | CWEI | 0.23370 | 13.7% | 3.2076% | -110.6% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | -99.9% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27161 | 10.6% | 2.8683% | -98.9% |  |
| 2013-04-15 | GORO@2010-08-30 | GORO | 0.28046 | -9.9% | -2.7889% | 96.2% |  |
| 2017-08-09 | WMS@2014-07-25 | WMS | 0.35429 | -7.8% | -2.7556% | 95.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.29 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **54,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
