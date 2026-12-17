# r2_ps11_voltime_rev__1530_hi

__1530 only after heavy volume (av_5 > 0.5: the volume clock is shorter), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.01 / -0.71 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.42 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 23% / -33% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 10.8% |
| cost-model cost a year | 4.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 0.94% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.25 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.29 | -0.46 |
| residual Sharpe after momentum and reversal | 0.01 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.28 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.34 | 0.40 |
| P&L t-stat, gross, unsmoothed | -0.88 | -1.50 |
| Sharpe, gross, best-net half-life | 0.25 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.46 |
| best-net half-life | 20 | 10 |
| style R² | 0.41 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.39 | **0.01** | -0.13 | 0.44 | 0.42 |
| unsmoothed (h0) | -0.29 | -0.71 | 0.03 | 0.67 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.25 | -0.02 | -0.07 | 0.04 | 0.17 | -0.35 | -0.46 | -0.08 | -0.25 | 0.15 | 0.21 | 0.16 | 0.06 | -0.06 | 0.41 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.68 | -0.29 | -15.00% | 13.13% | 104.2% |
| 2 | -1.36 | 0.08 | -5.97% | 6.06% | 48.1% |
| 5 | -0.76 | 0.33 | -2.56% | 3.45% | 27.3% |
| 10 | -0.49 | 0.39 | -1.32% | 2.14% | 17.0% |
| 20 | -0.43 | 0.25 | -1.02% | 1.36% | 10.8% |
| 40 | -0.44 | 0.09 | -1.02% | 0.97% | 7.7% |
| 60 | -0.48 | -0.01 | -1.13% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.07 | -0.04 | -0.02 | -0.04 | -0.04 | 0.01 | -0.05 | -0.07 | -0.04 | -0.14 | -0.01 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.43 | 0.25 | -0.65 | -4.32 | 1.18 | 0.32 |
| 2013 | -0.11 | -1.72 | -3.14 | -3.12 | -6.74 | -1.32 | -2.36 |
| 2014 | 0.29 | -0.31 | -1.50 | 0.23 | -3.05 | -0.71 | -1.56 |
| 2015 | -0.08 | -0.67 | -1.69 | -1.53 | -4.61 | -0.49 | -1.22 |
| 2016 | -0.15 | -0.69 | -1.79 | 0.51 | -2.07 | -0.69 | -1.54 |
| 2017 | -0.19 | 0.69 | -0.57 | -1.16 | -4.58 | 0.87 | -0.03 |
| 2018 | 0.50 | 1.07 | -0.07 | 2.27 | -0.69 | 0.00 | -0.81 |
| 2019 | 0.08 | 0.41 | -0.68 | -0.54 | -3.30 | 0.58 | -0.24 |
| 2020 | 0.19 | 1.07 | 0.60 | -0.05 | -1.38 | 0.99 | 0.58 |
| 2021 | -0.12 | 1.23 | 0.55 | -0.25 | -1.97 | 0.85 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.39

- Top 1% of name-days: 180% of the gross P&L (23% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.10% against 1.07%).
- Against the market: long side -0.31% a year (Sharpe -0.16), short side 1.38% (Sharpe 0.56; positive = its names lagged the market); long share -29%. Raw: long 7.52%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.26% | 0.19 | 0.35 |
| mid | 2% | 0.02% | 0.02 | 0.36 |
| high | 74% | 0.79% | 0.62 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.127% | -11.9% | 838 |
| OSTK@2004-01-02 | OSTK | -0.104% | -9.8% | 2179 |
| SGMS@2004-01-02 | SGMS | -0.072% | -6.8% | 2517 |
| FCEL@2004-01-02 | FCEL | 0.057% | 5.3% | 251 |
| EROS@2013-11-13 | EROS | -0.053% | -4.9% | 947 |
| CYTK@2004-04-29 | CYTK | 0.051% | 4.8% | 1320 |
| LEAP@2005-06-29 |  | -0.051% | -4.8% | 564 |
| INHX@2004-06-04 |  | 0.051% | 4.7% | 38 |
| VIR@2019-10-11 | VIR | -0.050% | -4.7% | 245 |
| PANL@2004-01-02 | OLED | -0.050% | -4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00478 | 121.7% | 0.5811% | 5.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00464 | 112.4% | -0.5216% | -4.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00345 | 140.1% | 0.4841% | 4.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00914 | -41.2% | 0.3765% | 3.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00446 | -81.2% | 0.3616% | 3.4% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00350 | 99.8% | 0.3491% | 3.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00358 | 96.0% | -0.3436% | -3.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00460 | 74.3% | -0.3418% | -3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00349 | 95.2% | -0.3319% | -3.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00529 | -62.2% | -0.3286% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.55% against -1.62%).
- Against the market: long side -2.50% a year (Sharpe -0.59), short side 0.88% (Sharpe 0.18; positive = its names lagged the market); long share 154%. Raw: long 5.36%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | -1.37% | -0.44 | 0.37 |
| mid | -14% | 0.22% | 0.07 | 0.36 |
| high | 29% | -0.48% | -0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.177% | 10.9% | 288 |
| RETA@2016-05-26 | RETA | -0.176% | 10.9% | 142 |
| ITCI@2014-01-31 | ITCI | 0.146% | -9.0% | 246 |
| AER@2006-11-21 | AER | -0.133% | 8.2% | 274 |
| AVII@2004-01-02 | SRPT | 0.128% | -7.9% | 464 |
| NVTL@2004-01-02 | INSG | -0.123% | 7.5% | 81 |
| GBX@2004-01-02 | GBX | -0.119% | 7.4% | 333 |
| KRYS@2017-09-20 | KRYS | 0.117% | -7.2% | 83 |
| EDIT@2016-02-03 | EDIT | -0.117% | 7.2% | 221 |
| LEAP@2005-06-29 |  | -0.117% | 7.2% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02177 | 73.9% | 1.6081% | -9.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00777 | 193.5% | 1.5040% | -9.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01370 | 99.8% | 1.3670% | -8.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01007 | 121.7% | 1.2247% | -7.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00998 | 112.4% | -1.1220% | 6.9% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01532 | 72.4% | -1.1089% | 6.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01000 | 95.2% | -0.9523% | 5.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00961 | 85.8% | -0.8243% | 5.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00888 | 92.6% | 0.8220% | -5.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00945 | 83.4% | 0.7884% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **3,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
