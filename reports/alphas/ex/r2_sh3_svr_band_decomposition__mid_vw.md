# r2_sh3_svr_band_decomposition__mid_vw

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; mid band on volume-weighted means: -(Evw10 - Evw42).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.29 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.06 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.91 |
| residual Sharpe after momentum and reversal | 0.96 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.07 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.48 | 1.55 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.80 |
| Sharpe, gross, best-net half-life | 0.72 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **0.96** | 0.02 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.10 | 0.96 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.14 | 0.05 | 0.00 | -0.01 | 0.13 | 0.11 | -0.17 | -0.04 | 0.10 | -0.06 | -0.03 | -0.06 | -0.04 | 0.05 | 0.13 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 1.10 | -1.15% | 2.10% | 16.6% |
| 2 | -0.55 | 0.81 | -0.61% | 1.25% | 9.9% |
| 5 | -0.34 | 0.73 | -0.38% | 0.95% | 7.6% |
| 10 | -0.21 | 0.68 | -0.24% | 0.77% | 6.1% |
| 20 | -0.09 | 0.65 | -0.11% | 0.64% | 5.0% |
| 40 | 0.09 | 0.70 | 0.12% | 0.54% | 4.3% |
| 60 | 0.17 | 0.72 | 0.23% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.03 | 0.04 | 0.04 | 0.06 | 0.05 | 0.05 | 0.06 | 0.07 | 0.07 | 0.05 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 2.06 | -0.61 | 2.06 | -0.61 | 2.04 | 1.36 |
| 2013 | 0.48 | 2.41 | -0.69 | 2.41 | -0.69 | -0.24 | -1.00 |
| 2014 | 0.82 | 3.45 | 1.20 | 3.45 | 1.20 | 0.84 | 0.27 |
| 2015 | 0.21 | 1.55 | -0.92 | 1.55 | -0.92 | -0.70 | -1.40 |
| 2016 | -0.05 | 0.82 | -1.45 | 0.82 | -1.45 | 1.67 | 1.03 |
| 2017 | 0.06 | 2.06 | -0.63 | 2.06 | -0.63 | 1.14 | 0.53 |
| 2018 | -0.22 | -0.32 | -2.53 | -0.32 | -2.53 | 0.41 | -0.27 |
| 2019 | -0.11 | -0.77 | -2.90 | -0.77 | -2.90 | 0.55 | -0.03 |
| 2020 | -0.14 | 0.65 | -0.74 | 0.65 | -0.74 | -0.01 | -0.37 |
| 2021 | -0.21 | 0.21 | -1.64 | 0.21 | -1.64 | 1.96 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.37% against 1.20%).
- Against the market: long side 0.85% a year (Sharpe 1.34), short side 0.34% (Sharpe 0.54; positive = its names lagged the market); long share 72%. Raw: long 8.72%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.03 | 0.36 |
| mid | 40% | 0.47% | 0.73 | 0.34 |
| high | 62% | 0.74% | 1.36 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.036% | -3.0% | 1574 |
| CTMX@2015-10-08 | CTMX | -0.035% | -2.9% | 946 |
| TCBI@2004-01-02 | TCBI | -0.027% | -2.2% | 2517 |
| AERI@2013-10-25 | AERI | 0.027% | 2.2% | 1723 |
| ITMN@2004-01-02 |  | 0.026% | 2.2% | 691 |
| CMTL@2004-01-02 | CMTL | 0.025% | 2.1% | 2517 |
| HEES@2006-01-31 | HEES | 0.024% | 2.0% | 2412 |
| AGIO@2013-07-24 | AGIO | 0.024% | 2.0% | 1868 |
| HP@2004-01-02 | HP | 0.024% | 2.0% | 2517 |
| IIVI@2004-01-02 | IIVI | 0.023% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2454% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2009% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1894% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1455% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1389% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1246% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00105 | 114.4% | 0.1201% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1189% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1125% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00088 | 121.7% | -0.1066% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.09 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **25,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
