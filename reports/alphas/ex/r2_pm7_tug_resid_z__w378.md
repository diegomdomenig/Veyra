# r2_pm7_tug_resid_z__w378

rk(Zi) - rk(Zo) over 18-1 months.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 4.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.73 | 0.10 |
| residual Sharpe after momentum and reversal | 0.78 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.23 |
| rank IC x 100 | 0.34 | 0.53 |
| IC t-stat | 4.02 | 3.62 |
| P&L t-stat, gross, unsmoothed | 2.15 | 0.28 |
| Sharpe, gross, best-net half-life | 0.76 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.78** | 0.12 | -0.05 | 0.13 |
| unsmoothed (h0) | 0.73 | 0.71 | 0.13 | -0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.17 | 0.07 | -0.04 | -0.30 | 0.32 | 0.15 | 0.16 | 0.17 | -0.13 | -0.14 | 0.02 | -0.08 | -0.04 | 0.28 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.73 | 0.17% | 0.76% | 6.1% |
| 2 | 0.32 | 0.74 | 0.52% | 0.42% | 3.3% |
| 5 | 0.37 | 0.74 | 0.60% | 0.34% | 2.7% |
| 10 | 0.38 | 0.72 | 0.61% | 0.30% | 2.4% |
| 20 | 0.38 | 0.71 | 0.61% | 0.27% | 2.2% |
| 40 | 0.41 | 0.73 | 0.64% | 0.26% | 2.1% |
| 60 | 0.44 | 0.76 | 0.69% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.35 | 0.35 | 0.36 | 0.36 | 0.37 | 0.38 | 0.37 | 0.38 | 0.37 | 0.37 | 0.36 | 0.37 | 0.37 | 0.37 | 0.38 | 0.38 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.69 | 1.37 | 1.37 | 0.79 | 1.69 | 1.37 |
| 2013 | 0.36 | 1.61 | 1.23 | 1.81 | 1.01 | 1.61 | 1.23 |
| 2014 | 0.29 | 1.41 | 1.01 | 1.52 | 0.72 | 1.41 | 1.01 |
| 2015 | 0.12 | -0.08 | -0.45 | 0.35 | -0.37 | -0.08 | -0.45 |
| 2016 | 0.35 | 2.48 | 2.11 | 2.48 | 1.82 | 2.48 | 2.11 |
| 2017 | 0.01 | 0.53 | 0.17 | 0.87 | 0.12 | 0.53 | 0.17 |
| 2018 | 1.08 | 2.37 | 2.05 | 2.59 | 1.99 | 2.37 | 2.05 |
| 2019 | 0.26 | -0.97 | -1.24 | -0.23 | -0.79 | -0.97 | -1.24 |
| 2020 | 0.15 | 0.20 | -0.07 | -0.98 | -1.45 | 0.20 | -0.07 |
| 2021 | 0.20 | -0.42 | -0.72 | -0.69 | -1.32 | -0.42 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.17% against 1.19%).
- Against the market: long side 0.40% a year (Sharpe 0.46), short side 0.79% (Sharpe 0.93; positive = its names lagged the market); long share 34%. Raw: long 8.27%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.81% | 0.97 | 0.35 |
| mid | 27% | 0.32% | 0.38 | 0.33 |
| high | 5% | 0.06% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.043% | -3.6% | 465 |
| GME@2004-01-02 | GME | 0.041% | 3.4% | 2285 |
| IMMU@2004-01-02 |  | 0.036% | 3.0% | 926 |
| W@2014-10-02 | W | 0.035% | 2.9% | 1518 |
| ICPT@2012-10-11 | ICPT | 0.034% | 2.9% | 2013 |
| TGH@2007-10-10 | TGH | 0.033% | 2.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.032% | -2.7% | 985 |
| CVNA@2017-04-28 | CVNA | 0.032% | 2.7% | 871 |
| LPSN@2004-01-02 | LPSN | 0.032% | 2.7% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.031% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00149 | 171.6% | -0.2560% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2553% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2256% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00125 | 145.0% | 0.1813% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00113 | 146.0% | -0.1655% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00097 | 170.8% | -0.1655% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00082 | 168.1% | -0.1379% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1379% | -1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00163 | 74.3% | -0.1212% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1066% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.15% against 1.19%).
- Against the market: long side 0.34% a year (Sharpe 0.39), short side 0.82% (Sharpe 0.94; positive = its names lagged the market); long share 29%. Raw: long 8.21%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.81% | 0.95 | 0.35 |
| mid | 36% | 0.42% | 0.50 | 0.33 |
| high | -4% | -0.05% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.043% | -3.6% | 465 |
| TGH@2007-10-10 | TGH | 0.035% | 2.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -2.9% | 985 |
| CVNA@2017-04-28 | CVNA | 0.032% | 2.7% | 871 |
| CGNX@2004-01-02 | CGNX | 0.030% | 2.5% | 2517 |
| MGG@2004-01-02 | MGM | -0.029% | -2.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.029% | -2.4% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.028% | 2.3% | 2013 |
| W@2014-10-02 | W | 0.028% | 2.3% | 1518 |
| NVR@2004-01-02 | NVR | 0.027% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2210% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2146% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1794% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1494% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1472% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1372% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00140 | 95.2% | -0.1334% | -1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00163 | 74.3% | -0.1212% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1181% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1172% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.30 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **18,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
