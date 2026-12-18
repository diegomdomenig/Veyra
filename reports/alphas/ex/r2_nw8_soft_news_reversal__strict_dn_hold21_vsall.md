# r2_nw8_soft_news_reversal__strict_dn_hold21_vsall

__dn_hold21_vsall with no rumour, short-seller, insider, hedge-fund or IPO item on k.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 598% / 18% / 131% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -2.05 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0035 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.07 |
| residual Sharpe after momentum and reversal | 0.30 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.11 |
| rank IC x 100 | -0.35 | -0.03 |
| IC t-stat | -2.05 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.21 |
| Sharpe, gross, best-net half-life | 0.25 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.30** | -0.07 | 0.02 | 0.04 |
| unsmoothed (h0) | -0.02 | -0.17 | -0.02 | 0.13 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.20 | -0.21 | 0.19 | 0.22 | -0.17 | -0.04 | -0.02 | -0.21 | 0.07 | 0.05 | -0.12 | -0.06 | 0.08 | 0.20 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.02 | -1.95% | 1.65% | 13.1% |
| 2 | -0.83 | -0.19 | -1.78% | 1.11% | 8.8% |
| 5 | -0.73 | -0.16 | -1.48% | 0.91% | 7.2% |
| 10 | -0.57 | -0.04 | -1.07% | 0.74% | 5.8% |
| 20 | -0.33 | 0.15 | -0.57% | 0.57% | 4.5% |
| 40 | -0.18 | 0.24 | -0.29% | 0.44% | 3.5% |
| 60 | -0.15 | 0.25 | -0.24% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.39 | -0.36 | -0.35 | -0.35 | -0.31 | -0.31 | -0.29 | -0.26 | -0.21 | -0.21 | -0.27 | -0.31 | -0.33 | -0.27 | -0.25 | -0.27 | -0.29 | -0.25 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.07 | -0.33 | -2.02 | -2.99 | 0.07 | -0.33 |
| 2013 | -0.11 | 2.85 | 2.31 | 1.77 | 0.72 | 2.85 | 2.31 |
| 2014 | -0.85 | 1.77 | 1.15 | 0.57 | -0.62 | 1.77 | 1.15 |
| 2015 | -0.47 | -0.89 | -1.37 | -0.43 | -1.36 | -0.89 | -1.37 |
| 2016 | 0.29 | -0.66 | -1.04 | -0.66 | -1.52 | -0.66 | -1.04 |
| 2017 | -0.80 | -0.24 | -0.71 | -0.27 | -1.27 | -0.24 | -0.71 |
| 2018 | -0.36 | -0.90 | -1.30 | -1.09 | -1.88 | -0.90 | -1.30 |
| 2019 | -0.32 | -0.46 | -0.82 | -0.59 | -1.43 | -0.46 | -0.82 |
| 2020 | -0.50 | 2.09 | 1.74 | 2.65 | 2.10 | 2.09 | 1.74 |
| 2021 | -0.08 | -0.40 | -0.72 | -1.17 | -1.90 | -0.40 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: 598% of the gross P&L (18% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.35% against 0.41%).
- Against the market: long side 0.22% a year (Sharpe 0.14), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 54%. Raw: long 8.09%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 0.72% | 0.56 | 0.21 |
| mid | -169% | -0.69% | -0.53 | 0.29 |
| high | 92% | 0.38% | 0.33 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.133% | 32.7% | 2162 |
| NVAX@2004-01-02 | NVAX | 0.132% | 32.4% | 985 |
| MSFT@2004-01-02 | MSFT | 0.095% | 23.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.087% | 21.4% | 2517 |
| BVSN@2004-01-02 | BVSN | -0.069% | -16.9% | 231 |
| MAXR@2017-10-10 | MAXR | -0.066% | -16.2% | 756 |
| GM@2010-11-18 | GM | 0.060% | 14.8% | 2517 |
| DALw@2007-04-26 | DAL | 0.054% | 13.4% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.054% | 13.2% | 336 |
| ZM@2019-04-18 | ZM | 0.053% | 13.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-31 | MAXR@2017-10-10 | MAXR | 0.01140 | -44.9% | -0.5120% | -12.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00543 | -81.2% | -0.4405% | -10.8% | yes |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00928 | 47.2% | 0.4378% | 10.8% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01125 | 37.5% | 0.4219% | 10.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00482 | 81.1% | 0.3907% | 9.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00233 | 130.4% | 0.3033% | 7.5% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00808 | -34.6% | -0.2796% | -6.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00350 | 72.9% | 0.2550% | 6.3% |  |
| 2016-04-04 | VA@2014-11-14 | VA | 0.00585 | 41.7% | 0.2440% | 6.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00188 | 120.1% | 0.2258% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -7200% of the gross P&L (32% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.09% against -0.05%).
- Against the market: long side -0.15% a year (Sharpe -0.06), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 337%. Raw: long 7.78%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | -0.07% | -0.06 | 0.19 |
| mid | 1036% | -0.54% | -0.35 | 0.26 |
| high | -1078% | 0.56% | 0.33 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNN@2004-01-02 | WYNN | -0.118% | 227.5% | 2505 |
| AIMT@2015-08-06 |  | 0.111% | -215.1% | 940 |
| FSLR@2006-11-17 | FSLR | -0.100% | 192.5% | 2505 |
| FB@2012-05-18 | FB | 0.098% | -189.7% | 2150 |
| UAUA@2006-02-02 | UAL | 0.097% | -187.1% | 2505 |
| TWTR@2013-11-07 | TWTR | -0.096% | 185.8% | 1791 |
| ARIA@2004-01-02 |  | 0.094% | -180.6% | 1250 |
| HA@2004-01-02 | HA | -0.090% | 172.9% | 2358 |
| CGC@2018-05-24 | CGC | -0.087% | 168.4% | 652 |
| ARRY@2004-01-02 |  | 0.086% | -166.1% | 1018 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00750 | 171.6% | 1.2867% | -248.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00935 | 92.6% | 0.8663% | -167.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00995 | -81.2% | -0.8080% | 156.2% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00961 | 72.9% | 0.6998% | -135.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00915 | 71.9% | 0.6580% | -127.2% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00967 | -58.4% | -0.5649% | 109.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00711 | -71.0% | -0.5046% | 97.5% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.01117 | -44.3% | -0.4951% | 95.7% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00806 | 56.9% | 0.4590% | -88.7% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00864 | -49.5% | -0.4274% | 82.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.22 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **65,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
