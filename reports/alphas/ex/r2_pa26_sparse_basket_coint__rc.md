# r2_pa26_sparse_basket_coint__rc

PA26 with candidates ranked by residual correlation (15 principal components out) instead of raw return correlation.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.00 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.53% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.77 |
| residual Sharpe after momentum and reversal | 0.79 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.84 |
| rank IC x 100 | -0.03 | -0.09 |
| IC t-stat | -0.32 | -0.86 |
| P&L t-stat, gross, unsmoothed | 2.72 | 2.39 |
| Sharpe, gross, best-net half-life | 0.59 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **0.79** | -0.13 | 0.29 | 0.44 |
| unsmoothed (h0) | 0.90 | 0.68 | -0.11 | 0.33 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | -0.03 | -0.13 | 0.09 | 0.17 | -0.50 | -0.29 | -0.14 | -0.35 | 0.23 | 0.26 | 0.22 | 0.18 | -0.13 | 0.48 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | 0.90 | -2.61% | 4.14% | 32.8% |
| 2 | -0.32 | 0.93 | -0.60% | 2.09% | 16.6% |
| 5 | -0.16 | 0.76 | -0.29% | 1.44% | 11.4% |
| 10 | -0.06 | 0.59 | -0.11% | 0.98% | 7.8% |
| 20 | -0.09 | 0.37 | -0.19% | 0.71% | 5.6% |
| 40 | -0.18 | 0.17 | -0.42% | 0.56% | 4.4% |
| 60 | -0.25 | 0.06 | -0.62% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.01 | -0.05 | -0.02 | 0.03 | 0.01 | -0.04 | -0.05 | -0.02 | -0.01 | -0.05 | -0.05 | -0.11 | -0.14 | -0.14 | -0.16 | -0.17 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.91 | 1.24 | 3.35 | 0.12 | 2.88 | 2.12 |
| 2013 | -0.17 | 0.25 | -2.00 | 0.25 | -4.17 | -0.25 | -1.22 |
| 2014 | -0.33 | -0.95 | -2.70 | -1.59 | -4.98 | -0.74 | -1.52 |
| 2015 | -0.11 | -0.36 | -2.18 | -0.22 | -3.57 | -0.84 | -1.73 |
| 2016 | 0.29 | 2.29 | 0.64 | 2.29 | -0.80 | 2.27 | 1.47 |
| 2017 | 0.06 | 0.36 | -1.60 | 0.77 | -3.05 | 0.10 | -0.85 |
| 2018 | -0.43 | -0.85 | -2.69 | -0.33 | -3.79 | -0.84 | -1.66 |
| 2019 | 0.20 | 1.57 | -0.03 | 1.21 | -1.83 | 1.13 | 0.32 |
| 2020 | -0.16 | 1.65 | 1.03 | 1.52 | 0.46 | 0.83 | 0.48 |
| 2021 | -0.16 | 1.70 | 0.62 | 1.54 | -0.44 | 1.01 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.82% against 1.75%).
- Against the market: long side 0.96% a year (Sharpe 0.88), short side 0.80% (Sharpe 0.80; positive = its names lagged the market); long share 55%. Raw: long 8.83%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.52% | 0.56 | 0.33 |
| mid | 48% | 0.84% | 0.96 | 0.33 |
| high | 22% | 0.39% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.049% | 2.8% | 815 |
| DXCM@2005-04-14 | DXCM | -0.043% | -2.4% | 2095 |
| MU@2004-01-02 | MU | -0.035% | -2.0% | 2246 |
| SPSC@2010-04-22 | SPSC | -0.034% | -1.9% | 1163 |
| ICPT@2012-10-11 | ICPT | -0.033% | -1.9% | 1533 |
| INSP@2018-05-03 | INSP | 0.030% | 1.7% | 624 |
| FARO@2004-01-02 | FARO | 0.028% | 1.6% | 2148 |
| FLEX@2004-01-02 | FLEX | 0.027% | 1.5% | 2335 |
| AMC@2013-12-18 | AMC | -0.027% | -1.5% | 1279 |
| GCO@2004-01-02 | GCO | 0.026% | 1.5% | 2239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00116 | 281.1% | -0.3250% | -1.9% |  |
| 2020-04-06 | SGMS@2004-01-02 | SGMS | -0.01098 | 27.6% | -0.3030% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00122 | 193.5% | -0.2369% | -1.4% |  |
| 2020-04-06 | ATNX@2017-06-14 | ATNX | -0.01618 | 14.3% | -0.2322% | -1.3% |  |
| 2020-04-06 | BCC@2013-02-06 | BCC | 0.01246 | 16.6% | 0.2068% | 1.2% |  |
| 2020-04-06 | TTD@2016-09-21 | TTD | 0.01039 | 18.5% | 0.1921% | 1.1% |  |
| 2020-04-06 | RCII@2004-01-02 | RCII | 0.01261 | 15.1% | 0.1908% | 1.1% |  |
| 2020-04-06 | FARO@2004-01-02 | FARO | 0.01785 | 10.7% | 0.1905% | 1.1% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.01614 | 11.3% | 0.1821% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00182 | 99.8% | 0.1811% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.73% against 1.77%).
- Against the market: long side 0.96% a year (Sharpe 0.80), short side 0.81% (Sharpe 0.77; positive = its names lagged the market); long share 54%. Raw: long 8.84%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.64% | 0.70 | 0.33 |
| mid | 47% | 0.83% | 0.74 | 0.33 |
| high | 17% | 0.30% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | 0.198% | 11.2% | 787 |
| FLEX@2004-01-02 | FLEX | 0.064% | 3.6% | 2241 |
| SQ@2015-11-19 | SQ | 0.046% | 2.6% | 1094 |
| DXCM@2005-04-14 | DXCM | -0.045% | -2.5% | 1953 |
| FLXN@2014-02-12 | FLXN | 0.045% | 2.5% | 952 |
| AIT@2004-01-02 | AIT | -0.044% | -2.5% | 1982 |
| SPSC@2010-04-22 | SPSC | -0.039% | -2.2% | 1076 |
| HELE@2004-01-02 | HELE | 0.039% | 2.2% | 2038 |
| MU@2004-01-02 | MU | -0.038% | -2.1% | 2136 |
| FARO@2004-01-02 | FARO | 0.036% | 2.1% | 2011 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01693 | 99.8% | 1.6897% | 9.5% |  |
| 2020-04-06 | SGMS@2004-01-02 | SGMS | -0.01319 | 27.6% | -0.3641% | -2.1% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | 0.01120 | 30.9% | 0.3463% | 2.0% |  |
| 2020-04-01 | IMMU@2004-01-02 | IMMU | -0.01321 | -24.8% | 0.3274% | 1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00110 | 281.1% | -0.3081% | -1.7% |  |
| 2020-04-06 | BCC@2013-02-06 | BCC | 0.01809 | 16.6% | 0.3003% | 1.7% |  |
| 2020-04-06 | CDAY@2018-04-26 | CDAY | 0.02154 | 13.4% | 0.2890% | 1.6% |  |
| 2020-04-03 | SGMS@2004-01-02 | SGMS | -0.01476 | -19.3% | 0.2841% | 1.6% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.02457 | 11.3% | 0.2771% | 1.6% |  |
| 2020-03-31 | PE@2014-05-23 | PE | 0.01402 | 19.1% | 0.2682% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.01 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **59,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
