# r2_sh3_svr_band_decomposition__fast_rev

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the fast band flipped and skipped one session: +(E2 - E10) of the as-of row d-1 (the fast band's IC turns negative from the second session on).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.05 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.16 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.48 |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -3.15 |
| annual return, net of 5 bps | -2.46% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.07 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.38 | -0.35 |
| residual Sharpe after momentum and reversal | 0.05 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.18 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.89 | 0.61 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.07 |
| Sharpe, gross, best-net half-life | -0.49 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.55 | -1.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.05 | **0.05** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.38 | -0.30 | -0.01 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | 0.04 | -0.03 | 0.00 | -0.03 | -0.02 | 0.16 | 0.04 | -0.16 | 0.04 | 0.04 | 0.00 | -0.01 | -0.04 | 0.10 | -1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.74 | -0.38 | -6.98% | 6.34% | 50.3% |
| 2 | -3.48 | -0.05 | -3.69% | 3.39% | 26.9% |
| 5 | -2.63 | -0.08 | -2.85% | 2.52% | 20.0% |
| 10 | -2.24 | -0.21 | -2.54% | 2.05% | 16.3% |
| 20 | -1.94 | -0.33 | -2.39% | 1.73% | 13.8% |
| 40 | -1.70 | -0.45 | -2.40% | 1.52% | 12.1% |
| 60 | -1.55 | -0.49 | -2.46% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.13 | 0.14 | 0.12 | 0.07 | 0.08 | 0.11 | 0.07 | 0.04 | 0.01 | 0.04 | 0.01 | 0.01 | 0.02 | 0.04 | 0.05 | 0.05 | 0.03 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.16 | -4.38 | 0.40 | -7.68 | -0.87 | -2.17 |
| 2013 | -0.08 | -0.04 | -4.92 | -0.41 | -8.68 | -0.98 | -2.45 |
| 2014 | -0.19 | -1.75 | -5.42 | -1.57 | -8.42 | -1.29 | -2.33 |
| 2015 | -0.20 | 0.26 | -3.46 | -0.61 | -7.61 | 0.46 | -0.81 |
| 2016 | 0.15 | 0.20 | -3.56 | -0.26 | -7.42 | 0.27 | -1.15 |
| 2017 | -0.22 | -1.36 | -5.38 | -1.50 | -9.54 | -0.12 | -1.47 |
| 2018 | 0.27 | 0.06 | -3.59 | -0.48 | -7.06 | -0.46 | -1.65 |
| 2019 | 0.14 | 0.98 | -2.38 | 0.56 | -5.80 | -0.44 | -1.38 |
| 2020 | 0.07 | 0.20 | -1.96 | 0.01 | -3.98 | -0.20 | -0.93 |
| 2021 | 0.21 | 0.43 | -2.55 | -0.39 | -5.91 | -1.08 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.05

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.17% against -0.05%).
- Against the market: long side 0.20% a year (Sharpe 0.32), short side -0.24% (Sharpe -0.38; positive = its names lagged the market); long share -481%. Raw: long 8.05%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | 0.04% | 0.05 | 0.36 |
| mid | 79% | -0.04% | -0.06 | 0.34 |
| high | 94% | -0.05% | -0.09 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | 74.6% | 2285 |
| CTMX@2015-10-08 | CTMX | 0.033% | -63.7% | 946 |
| LXU@2004-01-02 | LXU | 0.032% | -62.9% | 1592 |
| HP@2004-01-02 | HP | -0.027% | 52.2% | 2517 |
| IRWD@2010-02-03 | IRWD | -0.027% | 52.1% | 2517 |
| DBD@2004-01-02 | DBD | -0.026% | 50.2% | 1932 |
| MGNX@2013-10-10 | MGNX | 0.025% | -48.2% | 1742 |
| CHGO@2004-01-02 | BJRI | 0.025% | -47.9% | 2517 |
| AERI@2013-10-25 | AERI | -0.024% | 46.3% | 1723 |
| ESPR@2013-06-26 | ESPR | 0.023% | -44.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 230.9% | 0.2872% | -56.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1960% | -38.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00129 | 119.6% | 0.1542% | -30.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00105 | 146.0% | 0.1538% | -30.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00073 | 193.5% | 0.1420% | -27.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00134 | -91.8% | -0.1226% | 23.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1220% | 23.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00120 | 101.1% | -0.1213% | 23.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00106 | 112.2% | 0.1191% | -23.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00089 | 130.0% | 0.1153% | -22.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 22% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.50% against -0.39%).
- Against the market: long side 0.05% a year (Sharpe 0.09), short side -0.43% (Sharpe -0.70; positive = its names lagged the market); long share -14%. Raw: long 7.91%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.11% | 0.15 | 0.36 |
| mid | 41% | -0.16% | -0.23 | 0.34 |
| high | 87% | -0.34% | -0.68 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | 12.2% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.030% | -7.8% | 1742 |
| CTMX@2015-10-08 | CTMX | 0.027% | -7.0% | 946 |
| LXU@2004-01-02 | LXU | 0.027% | -7.0% | 1592 |
| HP@2004-01-02 | HP | -0.026% | 6.7% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.026% | -6.7% | 1762 |
| MEOH@2004-01-02 | MEOH | -0.026% | 6.6% | 2517 |
| CHEF@2011-07-28 | CHEF | -0.024% | 6.0% | 796 |
| IRWD@2010-02-03 | IRWD | -0.023% | 6.0% | 2517 |
| STRP@2013-08-01 |  | 0.023% | -5.9% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2104% | -5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00055 | 281.1% | 0.1542% | -3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1413% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1349% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1284% | 3.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1233% | -3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00086 | 140.1% | -0.1211% | 3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1174% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1164% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00063 | 168.1% | -0.1051% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.03 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **25,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
