# r2_sh3_svr_band_decomposition__sum

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the sum of the mid, slow and base bands, each in units of its own cross-sectional standard deviation (the catalogue's fifth score).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.91 |
| residual Sharpe after momentum and reversal | 0.82 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.02 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.62 | 1.26 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.78 |
| Sharpe, gross, best-net half-life | 0.97 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.54 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.82** | 0.07 | 0.10 | 0.09 |
| unsmoothed (h0) | 1.03 | 0.82 | 0.07 | 0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.02 | -0.02 | 0.07 | -0.01 | 0.21 | -0.34 | 0.11 | 0.10 | -0.14 | 0.01 | 0.00 | 0.01 | 0.10 | 0.21 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 1.03 | -0.15% | 1.51% | 12.0% |
| 2 | 0.26 | 0.97 | 0.40% | 0.86% | 6.9% |
| 5 | 0.40 | 0.97 | 0.64% | 0.64% | 5.1% |
| 10 | 0.50 | 0.98 | 0.79% | 0.51% | 4.1% |
| 20 | 0.59 | 1.00 | 0.95% | 0.41% | 3.2% |
| 40 | 0.62 | 0.97 | 1.02% | 0.34% | 2.7% |
| 60 | 0.60 | 0.94 | 1.01% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | 0.03 | 0.05 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.46 | 0.73 | 2.46 | 0.73 | 2.58 | 2.05 |
| 2013 | 0.20 | 1.19 | -0.88 | 1.19 | -0.88 | 0.17 | -0.42 |
| 2014 | 0.65 | 3.54 | 1.94 | 3.54 | 1.94 | 2.04 | 1.57 |
| 2015 | -0.01 | 0.77 | -0.78 | 0.77 | -0.78 | 0.52 | -0.01 |
| 2016 | 0.10 | 1.49 | 0.16 | 1.49 | 0.16 | 1.65 | 1.23 |
| 2017 | 0.08 | 2.50 | 1.01 | 2.50 | 1.01 | 2.20 | 1.76 |
| 2018 | -0.47 | -0.02 | -1.30 | -0.02 | -1.30 | 0.12 | -0.30 |
| 2019 | 0.00 | 0.98 | -0.36 | 0.98 | -0.36 | 1.98 | 1.52 |
| 2020 | -0.22 | -0.43 | -1.00 | -0.43 | -1.00 | -0.47 | -0.69 |
| 2021 | 0.08 | 1.56 | 0.58 | 1.56 | 0.58 | 1.99 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.77% against 1.60%).
- Against the market: long side 1.07% a year (Sharpe 1.31), short side 0.53% (Sharpe 0.64; positive = its names lagged the market); long share 67%. Raw: long 8.95%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.47% | 0.48 | 0.34 |
| mid | 26% | 0.42% | 0.41 | 0.34 |
| high | 44% | 0.71% | 1.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.044% | -2.8% | 2517 |
| CLR@2007-05-15 | CLR | -0.038% | -2.4% | 2517 |
| HEES@2006-01-31 | HEES | 0.034% | 2.1% | 2411 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -1.9% | 1573 |
| GME@2004-01-02 | GME | 0.026% | 1.6% | 2283 |
| SGMS@2004-01-02 | SGMS | -0.025% | -1.6% | 2517 |
| W@2014-10-02 | W | -0.023% | -1.5% | 1573 |
| NXPI@2010-08-06 | NXPI | 0.023% | 1.4% | 2517 |
| VC@2011-01-10 | VC | 0.023% | 1.4% | 2515 |
| IRTC@2016-10-20 | IRTC | 0.023% | 1.4% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2060% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.2000% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1529% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1378% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1262% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00087 | 145.0% | -0.1256% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00106 | 114.4% | 0.1210% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1192% | -0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00104 | 110.5% | -0.1154% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1125% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.09 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **24,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
