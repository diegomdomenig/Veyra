# r2_ps33_clv_resid__perp_z_k5

CLV net of z alone, 2^(-j/2) over the 5 newest full days.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / 9% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.77 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 0.62 |
| residual Sharpe after momentum and reversal | 1.24 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.59 |
| rank IC x 100 | -0.14 | -0.29 |
| IC t-stat | -1.76 | -2.57 |
| P&L t-stat, gross, unsmoothed | 3.63 | 1.90 |
| Sharpe, gross, best-net half-life | 0.29 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **1.24** | -0.05 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.25 | 1.24 | -0.05 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | 0.03 | -0.08 | -0.00 | 0.25 | -0.45 | -0.10 | -0.35 | -0.12 | 0.25 | 0.24 | 0.16 | 0.20 | -0.19 | 0.38 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.77 | 1.25 | -7.38% | 9.07% | 72.0% |
| 2 | -1.91 | 1.18 | -2.89% | 4.43% | 35.1% |
| 5 | -1.03 | 1.07 | -1.57% | 2.96% | 23.5% |
| 10 | -0.64 | 0.85 | -1.02% | 2.13% | 16.9% |
| 20 | -0.45 | 0.56 | -0.79% | 1.52% | 12.1% |
| 40 | -0.32 | 0.38 | -0.61% | 1.10% | 8.8% |
| 60 | -0.28 | 0.29 | -0.58% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.11 | -0.14 | -0.19 | -0.12 | -0.06 | -0.11 | -0.13 | -0.15 | -0.07 | -0.01 | -0.07 | -0.06 | 0.00 | -0.03 | -0.14 | -0.18 | -0.20 | -0.26 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 2.30 | -5.78 | 2.30 | -5.78 | 2.42 | 1.62 |
| 2013 | -0.15 | 2.92 | -6.64 | 2.92 | -6.64 | 2.02 | 1.17 |
| 2014 | 0.01 | 1.64 | -6.74 | 1.64 | -6.74 | 0.49 | -0.32 |
| 2015 | 0.43 | 2.68 | -3.45 | 2.68 | -3.45 | -1.19 | -1.75 |
| 2016 | -0.41 | 0.74 | -5.74 | 0.74 | -5.74 | 0.68 | -0.10 |
| 2017 | -0.18 | 0.50 | -7.48 | 0.50 | -7.48 | 0.19 | -0.49 |
| 2018 | -0.26 | -0.40 | -8.20 | -0.40 | -8.20 | -1.72 | -2.29 |
| 2019 | -0.04 | 0.74 | -6.32 | 0.74 | -6.32 | 0.48 | -0.03 |
| 2020 | -0.16 | 1.40 | -2.28 | 1.40 | -2.28 | -0.62 | -1.07 |
| 2021 | -0.56 | 1.11 | -3.23 | 1.11 | -3.23 | 1.53 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.88% against 1.94%).
- Against the market: long side 0.98% a year (Sharpe 1.16), short side 0.96% (Sharpe 1.06; positive = its names lagged the market); long share 51%. Raw: long 8.87%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.53% | 0.56 | 0.34 |
| mid | 28% | 0.55% | 0.62 | 0.34 |
| high | 44% | 0.86% | 1.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.053% | 2.7% | 2279 |
| CZR@2012-02-08 |  | -0.031% | -1.6% | 1816 |
| AAOI@2013-09-26 | AAOI | 0.028% | 1.4% | 1550 |
| CVM@2004-01-02 | CVM | 0.025% | 1.3% | 585 |
| CLNE@2007-05-25 | CLNE | 0.025% | 1.3% | 1130 |
| OMAM@2014-10-09 | BSIG | 0.024% | 1.3% | 1087 |
| DERM@2014-10-03 |  | 0.024% | 1.2% | 746 |
| ONCE@2015-01-30 |  | -0.024% | -1.2% | 974 |
| CRBP@2015-04-16 | CRBP | 0.024% | 1.2% | 853 |
| PENN@2004-01-02 | PENN | 0.023% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2219% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00161 | 120.1% | -0.1929% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1673% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00152 | 92.7% | 0.1411% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1382% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00133 | 95.2% | 0.1265% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00043 | 281.1% | -0.1221% | -0.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00196 | -61.9% | 0.1215% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00088 | 134.8% | 0.1191% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00108 | 109.7% | 0.1187% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.13 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **80,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
