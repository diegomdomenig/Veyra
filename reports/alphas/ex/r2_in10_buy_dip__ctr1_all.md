# r2_in10_buy_dip__ctr1_all

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); control, no fall condition: signed size ln((1 + bps) / 2) on every purchase of at least $25,000, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 36% / 37% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.87 |
| residual Sharpe after momentum and reversal | 0.98 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.77 |
| rank IC x 100 | 0.40 | -0.02 |
| IC t-stat | 2.48 | -0.12 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.61 |
| Sharpe, gross, best-net half-life | 0.74 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.98** | 0.06 | -0.09 | 0.04 |
| unsmoothed (h0) | 0.89 | 0.98 | 0.06 | -0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.06 | 0.14 | -0.00 | -0.04 | -0.00 | 0.19 | 0.16 | 0.12 | 0.03 | -0.14 | -0.16 | -0.21 | -0.16 | 0.14 | 0.12 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.89 | -0.50% | 2.31% | 18.3% |
| 2 | -0.06 | 0.75 | -0.13% | 1.55% | 12.3% |
| 5 | -0.07 | 0.59 | -0.14% | 1.11% | 8.8% |
| 10 | 0.09 | 0.65 | 0.17% | 0.81% | 6.4% |
| 20 | 0.24 | 0.72 | 0.44% | 0.59% | 4.7% |
| 40 | 0.33 | 0.73 | 0.57% | 0.45% | 3.6% |
| 60 | 0.36 | 0.74 | 0.62% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.44 | 0.39 | 0.43 | 0.49 | 0.46 | 0.46 | 0.54 | 0.53 | 0.56 | 0.57 | 0.52 | 0.52 | 0.52 | 0.52 | 0.49 | 0.49 | 0.54 | 0.60 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.80 | 1.00 | 1.80 | 1.00 | 0.84 | 0.55 |
| 2013 | 0.30 | 0.09 | -1.25 | 0.09 | -1.25 | -0.20 | -0.69 |
| 2014 | 0.96 | 0.38 | -1.06 | 0.38 | -1.06 | 0.28 | -0.17 |
| 2015 | 0.89 | 0.07 | -1.01 | 0.07 | -1.01 | 1.24 | 0.82 |
| 2016 | -0.33 | 1.59 | 0.55 | 1.59 | 0.55 | 0.73 | 0.26 |
| 2017 | 0.64 | 1.06 | -0.26 | 1.06 | -0.26 | 1.10 | 0.66 |
| 2018 | 0.03 | -0.52 | -1.88 | -0.52 | -1.88 | 0.74 | 0.31 |
| 2019 | 0.74 | 1.13 | -0.13 | 1.13 | -0.13 | 1.59 | 1.20 |
| 2020 | -0.26 | 1.60 | 0.75 | 1.60 | 0.75 | 1.26 | 0.98 |
| 2021 | 0.64 | 0.78 | -0.39 | 0.78 | -0.39 | -0.56 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 107% of the gross P&L (36% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.81% against 2.05%).
- Against the market: long side 1.27% a year (Sharpe 0.54), short side 0.79% (Sharpe 0.33; positive = its names lagged the market); long share 62%. Raw: long 9.26%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.63% | 1.02 | 0.30 |
| mid | 11% | 0.22% | 0.12 | 0.29 |
| high | 10% | 0.20% | 0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.231% | 11.3% | 2230 |
| AXK@2004-01-02 | AXDX | 0.153% | 7.5% | 1247 |
| ASPS@2009-08-10 | ASPS | 0.108% | 5.2% | 2163 |
| VCG@2005-02-09 | WIN | -0.107% | -5.2% | 1308 |
| KOD@2018-10-04 | KOD | 0.105% | 5.1% | 457 |
| ATNX@2017-06-14 | ATNX | 0.094% | 4.6% | 402 |
| NVAX@2004-01-02 | NVAX | -0.092% | -4.5% | 939 |
| HIBB@2004-01-02 | HIBB | 0.091% | 4.4% | 2419 |
| ARVN@2018-09-27 | ARVN | 0.090% | 4.4% | 478 |
| EQT@2004-01-02 | EQT | 0.088% | 4.3% | 2419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01115 | 199.7% | 2.2279% | 10.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00881 | 95.1% | 0.8378% | 4.1% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.01755 | 35.5% | -0.6230% | -3.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00785 | 67.6% | 0.5305% | 2.6% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01040 | 39.3% | -0.4086% | -2.0% |  |
| 2020-07-27 | OMAM@2014-10-09 | BSIG | 0.02450 | 16.2% | 0.3968% | 1.9% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01226 | -32.3% | 0.3965% | 1.9% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02028 | 18.1% | 0.3676% | 1.8% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.00814 | 44.1% | 0.3587% | 1.8% |  |
| 2015-01-28 | BBG@2004-12-10 | BBG | -0.02011 | -17.0% | 0.3420% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **41,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
