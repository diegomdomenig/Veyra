# r2_fq89_believable_earnings_composite__xcbop

Doubt test: rank of the composite less its daily fit on the rank of CBOP / A_lag (is it better than FQ2a alone?).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.05 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.17 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | -0.18 |
| residual Sharpe after momentum and reversal | -0.05 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.09 |
| rank IC x 100 | 0.10 | 0.35 |
| IC t-stat | 1.05 | 2.50 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.55 |
| Sharpe, gross, best-net half-life | -0.26 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.38 |
| best-net half-life | 5 | 60 |
| style R² | 0.45 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.05** | -0.14 | -0.02 | 0.14 |
| unsmoothed (h0) | -0.22 | -0.05 | -0.14 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | -0.40 | -0.07 | 0.04 | -0.26 | -0.36 | 0.09 | -0.32 | 0.09 | 0.36 | 0.26 | 0.43 | 0.34 | -0.33 | 0.45 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.22 | -1.04% | 0.42% | 3.3% |
| 2 | -0.58 | -0.25 | -1.01% | 0.32% | 2.6% |
| 5 | -0.57 | -0.26 | -0.99% | 0.29% | 2.3% |
| 10 | -0.57 | -0.27 | -0.99% | 0.28% | 2.2% |
| 20 | -0.58 | -0.28 | -1.00% | 0.27% | 2.1% |
| 40 | -0.58 | -0.29 | -1.00% | 0.26% | 2.1% |
| 60 | -0.58 | -0.28 | -0.99% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.09 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.61 | 0.07 | 0.61 | 0.07 | 0.61 | 0.19 |
| 2013 | 0.37 | 0.01 | -0.54 | 0.01 | -0.54 | -0.24 | -0.68 |
| 2014 | 0.18 | -0.34 | -0.86 | -0.34 | -0.86 | -0.37 | -0.79 |
| 2015 | 0.21 | -0.12 | -0.53 | -0.12 | -0.53 | -0.12 | -0.46 |
| 2016 | 0.34 | 1.37 | 0.98 | 1.37 | 0.98 | 1.29 | 0.98 |
| 2017 | -0.07 | -0.93 | -1.31 | -0.93 | -1.31 | -0.97 | -1.28 |
| 2018 | 0.07 | -0.13 | -0.56 | -0.13 | -0.56 | -0.19 | -0.54 |
| 2019 | 0.14 | 0.12 | -0.36 | 0.12 | -0.36 | -0.01 | -0.40 |
| 2020 | -0.89 | -2.32 | -2.61 | -2.32 | -2.61 | -2.22 | -2.46 |
| 2021 | 0.34 | 0.78 | 0.48 | 0.78 | 0.48 | 0.71 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.29% against -0.37%).
- Against the market: long side 0.19% a year (Sharpe 0.17), short side -0.58% (Sharpe -0.48; positive = its names lagged the market); long share -47%. Raw: long 8.06%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -178% | 0.67% | 0.76 | 0.32 |
| mid | 63% | -0.23% | -0.29 | 0.32 |
| high | 215% | -0.80% | -0.89 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.068% | -18.3% | 565 |
| TSLA@2010-06-29 | TSLA | -0.057% | 15.2% | 2456 |
| GME@2004-01-02 | GME | 0.047% | -12.6% | 2285 |
| ASF@2004-01-02 | NSP | 0.045% | -12.0% | 2517 |
| CPRT@2004-01-02 | CPRT | -0.045% | 11.9% | 2517 |
| CDN@2004-01-02 | CDNS | -0.044% | 11.7% | 2517 |
| DDS@2004-01-02 | DDS | 0.043% | -11.6% | 1201 |
| MNK@2013-07-01 | MNK | -0.041% | 10.9% | 1302 |
| ENPH@2012-03-30 | ENPH | -0.039% | 10.5% | 705 |
| WLL@2004-01-02 | WLL | -0.038% | 10.3% | 2040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00167 | 151.2% | 0.2526% | -6.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00063 | 295.4% | 0.1875% | -5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1627% | 4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00075 | 199.7% | -0.1504% | 4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1380% | 3.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1163% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00065 | 172.2% | -0.1112% | 3.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00109 | 101.1% | -0.1102% | 3.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00174 | 62.4% | 0.1085% | -2.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00087 | 121.7% | -0.1056% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.17 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **89,357**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
