# r2_pa5_two_level_resid__1530_l0_c6

__1530_l0 with clusters of about 6 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.46 / 1.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 1.21% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.41 | 1.21 |
| residual Sharpe after momentum and reversal | 1.32 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.46 | 1.26 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 2.51 | 2.38 |
| P&L t-stat, gross, unsmoothed | 3.39 | 3.02 |
| Sharpe, gross, best-net half-life | 1.02 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.41 | **1.32** | -0.01 | 0.60 | 0.65 |
| unsmoothed (h0) | 1.41 | 1.32 | -0.01 | 0.60 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | -0.03 | -0.10 | 0.07 | 0.25 | -0.46 | -0.53 | -0.12 | -0.28 | 0.20 | 0.32 | 0.21 | 0.24 | -0.08 | 0.63 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.41 | -3.93% | 7.55% | 60.0% |
| 2 | -0.25 | 1.38 | -0.69% | 4.23% | 33.6% |
| 5 | 0.17 | 1.38 | 0.46% | 3.07% | 24.4% |
| 10 | 0.33 | 1.30 | 0.88% | 2.37% | 18.8% |
| 20 | 0.34 | 1.02 | 0.91% | 1.61% | 12.7% |
| 40 | 0.14 | 0.67 | 0.38% | 1.24% | 9.8% |
| 60 | 0.14 | 0.57 | 0.41% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.02 | -0.01 | 0.03 | 0.00 | -0.01 | -0.03 | 0.03 | 0.06 | 0.09 | 0.05 | 0.06 | 0.05 | 0.02 | 0.01 | -0.00 | 0.02 | -0.09 | -0.19 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 3.06 | -2.76 | 3.06 | -2.76 | 2.78 | 1.87 |
| 2013 | 0.26 | 1.67 | -5.17 | 1.67 | -5.17 | 0.37 | -0.71 |
| 2014 | 0.35 | 1.50 | -3.40 | 1.50 | -3.40 | 0.93 | -0.16 |
| 2015 | 0.45 | 1.64 | -3.21 | 1.64 | -3.21 | -1.01 | -1.83 |
| 2016 | -0.05 | 1.15 | -3.17 | 1.15 | -3.17 | 2.62 | 1.68 |
| 2017 | 0.71 | 2.67 | -3.84 | 2.67 | -3.84 | 1.18 | 0.06 |
| 2018 | 0.19 | 1.77 | -3.12 | 1.77 | -3.12 | -0.69 | -1.59 |
| 2019 | -0.11 | -0.18 | -5.27 | -0.18 | -5.27 | 1.16 | 0.27 |
| 2020 | 0.87 | 2.43 | 1.28 | 2.43 | 1.28 | 1.73 | 1.42 |
| 2021 | 0.02 | 1.02 | -1.77 | 1.02 | -1.77 | 1.32 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.41

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.46 (return a year 3.85% against 3.88%).
- Against the market: long side 2.08% a year (Sharpe 1.29), short side 1.80% (Sharpe 1.25; positive = its names lagged the market); long share 54%. Raw: long 9.96%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.56% | 1.48 | 0.30 |
| mid | 32% | 1.23% | 0.98 | 0.33 |
| high | 28% | 1.09% | 0.96 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.043% | 1.1% | 1923 |
| GCO@2004-01-02 | GCO | 0.043% | 1.1% | 2120 |
| CWEI@2004-01-02 |  | -0.039% | -1.0% | 1108 |
| GLNG@2004-01-02 | GLNG | 0.035% | 0.9% | 2067 |
| SGMO@2004-01-02 | SGMO | 0.033% | 0.8% | 1569 |
| ARVN@2018-09-27 | ARVN | -0.027% | -0.7% | 186 |
| DB@2004-01-02 | DB | -0.027% | -0.7% | 2333 |
| FLT@2010-12-15 | FLT | 0.025% | 0.7% | 1882 |
| W@2014-10-02 | W | -0.025% | -0.6% | 1305 |
| WNC@2004-01-02 | WNC | 0.025% | 0.6% | 1777 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1538% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00122 | 121.7% | 0.1487% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1370% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00137 | 99.8% | 0.1363% | 0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00147 | 89.7% | -0.1322% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00138 | 95.1% | -0.1309% | -0.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1302% | 0.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00134 | -84.5% | 0.1129% | 0.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1125% | 0.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00143 | 74.1% | 0.1058% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.22 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **12,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
