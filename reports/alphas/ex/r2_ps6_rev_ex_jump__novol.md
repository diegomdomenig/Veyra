# r2_ps6_rev_ex_jump__novol

PS6 main without the volume condition (jumps = |z| > 3 alone).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.57 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 13% / 7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 13.1% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.50 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.61 | 0.50 |
| residual Sharpe after momentum and reversal | 0.57 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.54 |
| rank IC x 100 | -0.06 | 0.05 |
| IC t-stat | -0.53 | 0.31 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.58 |
| Sharpe, gross, best-net half-life | 0.50 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.73 | **0.57** | -0.12 | 0.26 | 0.22 |
| unsmoothed (h0) | 0.61 | 0.33 | -0.02 | 0.29 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.25 | 0.01 | -0.05 | 0.04 | 0.11 | -0.51 | -0.26 | -0.24 | -0.31 | 0.19 | 0.26 | 0.17 | 0.08 | -0.18 | 0.44 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.39 | 0.61 | -6.02% | 7.32% | 58.1% |
| 2 | -1.09 | 0.68 | -2.70% | 4.13% | 32.8% |
| 5 | -0.61 | 0.73 | -1.46% | 2.96% | 23.5% |
| 10 | -0.30 | 0.70 | -0.74% | 2.22% | 17.7% |
| 20 | -0.21 | 0.50 | -0.56% | 1.65% | 13.1% |
| 40 | -0.24 | 0.25 | -0.73% | 1.23% | 9.7% |
| 60 | -0.29 | 0.12 | -0.92% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.02 | 0.00 | -0.07 | -0.11 | -0.10 | -0.10 | -0.07 | -0.01 | 0.08 | 0.05 | 0.05 | 0.03 | -0.03 | -0.05 | -0.07 | -0.15 | -0.19 | -0.19 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.81 | -1.22 | 1.87 | -3.52 | 1.63 | 0.66 |
| 2013 | 0.40 | 1.97 | -0.51 | 3.43 | -2.73 | 0.87 | -0.34 |
| 2014 | -0.10 | -0.19 | -1.88 | -0.05 | -4.71 | -0.75 | -1.63 |
| 2015 | -0.17 | 0.15 | -1.26 | 0.74 | -3.12 | -0.75 | -1.41 |
| 2016 | -0.53 | 0.65 | -1.00 | -0.77 | -4.96 | 1.41 | 0.46 |
| 2017 | 0.35 | 2.63 | 0.69 | 1.97 | -2.82 | 1.71 | 0.68 |
| 2018 | -0.11 | 0.27 | -1.61 | 0.44 | -3.87 | -0.21 | -1.10 |
| 2019 | -0.47 | 2.10 | 0.42 | -0.15 | -4.17 | 2.23 | 1.35 |
| 2020 | -0.00 | 0.13 | -0.57 | 0.64 | -0.77 | -0.05 | -0.43 |
| 2021 | 0.06 | 0.92 | -0.06 | 0.48 | -1.85 | 0.72 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.73

- Top 1% of name-days: 76% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.83% against 1.75%).
- Against the market: long side 1.08% a year (Sharpe 0.84), short side 0.68% (Sharpe 0.54; positive = its names lagged the market); long share 61%. Raw: long 8.92%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.13% | 0.12 | 0.34 |
| mid | 49% | 0.87% | 0.80 | 0.34 |
| high | 43% | 0.76% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.056% | 3.2% | 1742 |
| ICPT@2004-01-02 | ICPT | -0.046% | -2.6% | 2014 |
| GME@2004-01-02 | GME | 0.038% | 2.1% | 2285 |
| CRBP@2015-04-16 | CRBP | 0.031% | 1.8% | 859 |
| LRN@2007-12-13 | LRN | -0.028% | -1.6% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.5% | 1319 |
| RAD@2004-01-02 | RAD | 0.026% | 1.5% | 1488 |
| OMI@2004-01-02 | OMI | 0.026% | 1.5% | 2367 |
| UAUA@2006-02-02 | UAL | 0.026% | 1.5% | 2517 |
| IPOC@2020-06-12 | CLOV | -0.025% | -1.4% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00146 | 281.1% | -0.4106% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2879% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00126 | 171.6% | 0.2156% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00106 | 199.7% | -0.2114% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00134 | 134.8% | 0.1808% | 1.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00078 | 229.0% | -0.1795% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00156 | 112.4% | -0.1752% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00166 | 96.0% | -0.1595% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00111 | 140.1% | 0.1556% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 130.4% | 0.1513% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.59% against 1.55%).
- Against the market: long side 0.82% a year (Sharpe 0.63), short side 0.72% (Sharpe 0.55; positive = its names lagged the market); long share 53%. Raw: long 8.68%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.21% | 0.20 | 0.33 |
| mid | 36% | 0.55% | 0.50 | 0.34 |
| high | 50% | 0.78% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHRS@2014-11-06 | CHRS | 0.033% | 2.1% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.032% | 2.1% | 1742 |
| OSTK@2004-01-02 | OSTK | 0.032% | 2.1% | 2180 |
| NAHC@2005-04-21 | HOLI | 0.031% | 2.0% | 2390 |
| CD@2004-01-02 | CAR | -0.031% | -2.0% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.030% | -1.9% | 2013 |
| WVE@2015-11-11 | WVE | 0.029% | 1.9% | 632 |
| CLVS@2011-11-16 | CLVS | 0.027% | 1.8% | 1913 |
| KRA@2009-12-17 | KRA | -0.027% | -1.8% | 2517 |
| HA@2004-01-02 | HA | -0.027% | -1.7% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2176% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00137 | 121.7% | -0.1670% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1569% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00155 | 99.8% | -0.1549% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1258% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1242% | 0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00054 | 229.0% | -0.1241% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1225% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1171% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1148% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.03 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **2,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
