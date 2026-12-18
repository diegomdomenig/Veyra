# r2_sh3_svr_band_decomposition__dev

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; mid + slow: -(E10 - E168), the recent level against the stock's own long-run level.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.84 |
| residual Sharpe after momentum and reversal | 0.91 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.00 |
| rank IC x 100 | 0.02 | 0.06 |
| IC t-stat | 0.29 | 0.76 |
| P&L t-stat, gross, unsmoothed | 3.26 | 2.60 |
| Sharpe, gross, best-net half-life | 1.06 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **0.91** | 0.03 | 0.07 | 0.05 |
| unsmoothed (h0) | 1.08 | 0.91 | 0.03 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | 0.03 | -0.01 | 0.02 | 0.11 | 0.05 | -0.18 | -0.10 | 0.12 | -0.07 | 0.01 | -0.05 | 0.02 | 0.06 | 0.11 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 1.08 | -0.68% | 1.79% | 14.2% |
| 2 | -0.04 | 0.97 | -0.06% | 1.02% | 8.1% |
| 5 | 0.18 | 0.99 | 0.23% | 0.76% | 6.1% |
| 10 | 0.33 | 1.01 | 0.42% | 0.61% | 4.8% |
| 20 | 0.46 | 1.04 | 0.59% | 0.49% | 3.9% |
| 40 | 0.56 | 1.06 | 0.74% | 0.41% | 3.2% |
| 60 | 0.59 | 1.06 | 0.79% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.00 | 0.00 | 0.02 | 0.04 | 0.04 | 0.04 | 0.05 | 0.06 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.84 | -0.49 | 1.84 | -0.49 | 1.99 | 1.42 |
| 2013 | 0.30 | 1.45 | -1.13 | 1.45 | -1.13 | -0.28 | -0.93 |
| 2014 | 0.67 | 3.23 | 1.26 | 3.23 | 1.26 | 1.35 | 0.84 |
| 2015 | -0.11 | -0.27 | -2.18 | -0.27 | -2.18 | -1.31 | -1.87 |
| 2016 | -0.05 | 1.41 | -0.35 | 1.41 | -0.35 | 2.23 | 1.74 |
| 2017 | 0.03 | 2.25 | 0.25 | 2.25 | 0.25 | 2.37 | 1.86 |
| 2018 | -0.22 | 0.46 | -1.34 | 0.46 | -1.34 | 0.88 | 0.36 |
| 2019 | -0.16 | -0.30 | -1.92 | -0.30 | -1.92 | 1.00 | 0.48 |
| 2020 | -0.03 | 0.52 | -0.34 | 0.52 | -0.34 | 0.35 | 0.03 |
| 2021 | -0.17 | 1.56 | 0.12 | 1.56 | 0.12 | 2.34 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.56% against 1.36%).
- Against the market: long side 0.85% a year (Sharpe 1.24), short side 0.51% (Sharpe 0.73; positive = its names lagged the market); long share 63%. Raw: long 8.71%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.10% | -0.12 | 0.35 |
| mid | 53% | 0.72% | 0.93 | 0.34 |
| high | 54% | 0.73% | 1.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.036% | -2.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.034% | -2.5% | 1574 |
| AGIO@2013-07-24 | AGIO | 0.029% | 2.2% | 1868 |
| HEES@2006-01-31 | HEES | 0.028% | 2.1% | 2412 |
| GME@2004-01-02 | GME | 0.025% | 1.9% | 2285 |
| ESPR@2013-06-26 | ESPR | -0.025% | -1.8% | 1762 |
| DDS@2004-01-02 | DDS | 0.025% | 1.8% | 2517 |
| TCBI@2004-01-02 | TCBI | -0.025% | -1.8% | 2517 |
| OMI@2004-01-02 | OMI | 0.024% | 1.8% | 2367 |
| IPOA@2017-09-29 | SPCE | -0.023% | -1.7% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2466% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2173% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1566% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1454% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1367% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1350% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1278% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00082 | 146.0% | -0.1196% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00100 | 114.4% | 0.1148% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1091% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.07 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **24,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
