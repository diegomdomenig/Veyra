# r2_al1_fda_decision_reaction_drift__ap_cont

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) without the |RZ| >= 1 threshold, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.00 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.04 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 361% / 24% / 433% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0069 / -0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.15 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.00 | 0.07 |
| residual Sharpe after momentum and reversal | 0.00 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.00 |
| rank IC x 100 | 0.19 | -0.30 |
| IC t-stat | 0.69 | -0.76 |
| P&L t-stat, gross, unsmoothed | -0.00 | 0.23 |
| Sharpe, gross, best-net half-life | 0.10 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.10 | **0.00** | 0.10 | 0.13 | 0.01 |
| unsmoothed (h0) | -0.00 | -0.03 | 0.04 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.01 | 0.02 | -0.00 | 0.01 | 0.07 | -0.08 | 0.02 | 0.01 | -0.05 | -0.00 | -0.01 | 0.00 | 0.05 | 0.01 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.00 | -2.61% | 2.37% | 18.8% |
| 2 | -0.30 | -0.01 | -1.95% | 1.65% | 13.1% |
| 5 | -0.38 | -0.13 | -2.39% | 1.30% | 10.3% |
| 10 | -0.34 | -0.13 | -2.09% | 1.05% | 8.3% |
| 20 | -0.11 | 0.06 | -0.68% | 0.81% | 6.4% |
| 40 | -0.06 | 0.10 | -0.35% | 0.65% | 5.2% |
| 60 | -0.10 | 0.05 | -0.56% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.24 | 0.15 | 0.25 | 0.12 | 0.20 | 0.20 | 0.49 | 0.53 | 0.63 | 0.68 | 0.67 | 0.62 | 0.58 | 0.57 | 0.52 | 0.45 | 0.55 | 0.55 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.97 | 0.67 | 0.54 | -0.05 | -0.40 | 0.67 | 0.54 |
| 2013 | 0.32 | 1.33 | 1.12 | 0.18 | -0.26 | 1.33 | 1.12 |
| 2014 | 0.61 | -0.14 | -0.29 | -1.31 | -1.70 | -0.14 | -0.29 |
| 2015 | 0.17 | 0.44 | 0.26 | 0.20 | -0.28 | 0.44 | 0.26 |
| 2016 | 1.30 | -0.03 | -0.18 | 0.36 | -0.00 | -0.03 | -0.18 |
| 2017 | 0.89 | -0.80 | -1.02 | 0.01 | -0.40 | -0.80 | -1.02 |
| 2018 | 0.09 | -2.00 | -2.17 | -0.60 | -1.02 | -2.00 | -2.17 |
| 2019 | -0.41 | 0.08 | -0.09 | 1.88 | 1.50 | 0.08 | -0.09 |
| 2020 | 0.09 | 1.13 | 0.99 | -0.08 | -0.48 | 1.13 | 0.99 |
| 2021 | -0.55 | -0.12 | -0.26 | -0.97 | -1.39 | -0.12 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.10

- Top 1% of name-days: 361% of the gross P&L (24% of the absolute contributions); top 10 names: 433%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.23% against 0.55%).
- Against the market: long side 0.95% a year (Sharpe 0.13), short side -0.44% (Sharpe -0.06; positive = its names lagged the market); long share 184%. Raw: long 8.82%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -141% | -0.77% | -0.27 | 0.14 |
| mid | -195% | -1.07% | -0.33 | 0.19 |
| high | 435% | 2.39% | 0.54 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HZNP@2011-07-28 | HZNP | 1.095% | 199.4% | 2015 |
| JNJ@2004-01-02 | JNJ | -0.567% | -103.3% | 2517 |
| ANAC@2010-11-24 |  | -0.561% | -102.2% | 501 |
| ABBVw@2012-12-10 | ABBV | 0.539% | 98.1% | 2035 |
| LLY@2004-01-02 | LLY | 0.508% | 92.5% | 2517 |
| ARRY@2004-01-02 |  | 0.493% | 89.8% | 1015 |
| VRTX@2004-01-02 | VRTX | 0.451% | 82.2% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.434% | 79.1% | 1648 |
| AVII@2004-01-02 | SRPT | -0.426% | -77.5% | 2328 |
| JAZZ@2007-06-01 | JAZZ | 0.412% | 75.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06322 | 55.4% | 3.5000% | 63.8% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.05808 | 56.9% | 3.3073% | 60.3% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07197 | -34.0% | 2.4457% | 44.6% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.07134 | 25.4% | -1.8145% | -33.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00887 | 199.7% | -1.7726% | -32.3% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.12349 | -12.4% | -1.5363% | -28.0% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.13491 | -11.1% | 1.5028% | 27.4% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.13205 | -11.0% | 1.4558% | 26.6% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.02871 | -44.3% | 1.2720% | 23.2% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.10973 | 11.2% | 1.2321% | 22.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 7522% of the gross P&L (33% of the absolute contributions); top 10 names: 7293%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against -0.01%).
- Against the market: long side -0.58% a year (Sharpe -0.08), short side 0.55% (Sharpe 0.07; positive = its names lagged the market); long share 1901%. Raw: long 7.01%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1483% | 0.11% | 0.03 | 0.12 |
| mid | 4825% | -0.35% | -0.10 | 0.14 |
| high | -3242% | 0.23% | 0.04 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.892% | -12313.5% | 976 |
| VRX@2004-01-02 | BHC | -0.882% | 12179.5% | 2347 |
| AMGN@2004-01-02 | AMGN | -0.767% | 10598.4% | 2347 |
| JNJ@2004-01-02 | JNJ | -0.682% | 9420.5% | 2347 |
| MRK@2004-01-02 | MRK | 0.568% | -7850.2% | 2347 |
| MYL@2004-01-02 |  | -0.463% | 6390.4% | 2077 |
| JAZZ@2007-06-01 | JAZZ | 0.427% | -5904.6% | 2347 |
| WPI@2004-01-02 |  | 0.399% | -5504.2% | 1951 |
| GILD@2004-01-02 | GILD | -0.379% | 5239.7% | 2347 |
| PFE@2004-01-02 | PFE | 0.359% | -4962.5% | 2347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07393 | 56.9% | 4.2099% | -5821.6% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.15072 | 25.4% | -3.8335% | 5301.2% |  |
| 2017-05-08 | HZNP@2011-07-28 | HZNP | 0.05928 | -35.0% | -2.0775% | 2872.9% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.09162 | -20.7% | -1.8962% | 2622.2% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08953 | -20.3% | 1.8158% | -2510.9% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.08180 | -21.9% | 1.7953% | -2482.6% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.09512 | -18.5% | 1.7615% | -2435.9% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.12078 | 14.3% | 1.7285% | -2390.3% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.11708 | -14.3% | 1.6787% | -2321.4% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.07175 | -23.4% | 1.6764% | -2318.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | -0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **75,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
