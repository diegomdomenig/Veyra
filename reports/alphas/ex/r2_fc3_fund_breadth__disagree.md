# r2_fc3_fund_breadth__disagree

The main score where its sign disagrees with the EPS SUE's (good breadth behind a weak headline and the reverse; names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.54 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.38 | 0.42 |
| residual Sharpe after momentum and reversal | 0.38 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.59 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 2.11 | 1.74 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.24 |
| Sharpe, gross, best-net half-life | 0.51 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.38** | 0.21 | 0.01 | 0.17 |
| unsmoothed (h0) | 0.38 | 0.26 | 0.21 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.09 | 0.07 | -0.05 | -0.01 | 0.35 | -0.03 | 0.30 | 0.03 | -0.28 | -0.21 | -0.24 | -0.16 | 0.40 | 0.28 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.38 | -0.53% | 1.42% | 11.3% |
| 2 | 0.03 | 0.42 | 0.08% | 0.91% | 7.2% |
| 5 | 0.13 | 0.47 | 0.37% | 0.73% | 5.8% |
| 10 | 0.16 | 0.47 | 0.46% | 0.61% | 4.8% |
| 20 | 0.19 | 0.47 | 0.50% | 0.50% | 3.9% |
| 40 | 0.24 | 0.51 | 0.61% | 0.40% | 3.2% |
| 60 | 0.25 | 0.51 | 0.60% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.13 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 | 0.15 | 0.14 | 0.15 | 0.14 | 0.15 | 0.16 | 0.15 | 0.15 | 0.14 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.13 | 0.83 | 0.09 | -0.64 | 1.13 | 0.83 |
| 2013 | -0.14 | -0.91 | -1.30 | -1.48 | -2.30 | -0.91 | -1.30 |
| 2014 | 0.18 | 0.73 | 0.37 | 1.30 | 0.53 | 0.73 | 0.37 |
| 2015 | 0.02 | 0.60 | 0.29 | 0.04 | -0.60 | 0.60 | 0.29 |
| 2016 | -0.10 | -1.53 | -1.76 | -2.01 | -2.53 | -1.53 | -1.76 |
| 2017 | 0.24 | 3.88 | 3.63 | 2.13 | 1.59 | 3.88 | 3.63 |
| 2018 | 0.38 | 1.21 | 0.90 | 1.53 | 0.93 | 1.21 | 0.90 |
| 2019 | 0.12 | -0.91 | -1.26 | 0.69 | 0.02 | -0.91 | -1.26 |
| 2020 | 0.34 | 0.65 | 0.45 | 1.02 | 0.62 | 0.65 | 0.45 |
| 2021 | 0.21 | 0.09 | -0.11 | 0.28 | -0.14 | 0.09 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 41% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.18% against 1.22%).
- Against the market: long side 0.75% a year (Sharpe 0.38), short side 0.46% (Sharpe 0.27; positive = its names lagged the market); long share 62%. Raw: long 8.62%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.14% | 0.11 | 0.29 |
| mid | 82% | 0.99% | 0.73 | 0.33 |
| high | 7% | 0.08% | 0.06 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.266% | -21.9% | 2258 |
| NVAX@2004-01-02 | NVAX | 0.234% | 19.3% | 469 |
| CPE@2004-01-02 | CPE | 0.169% | 13.9% | 292 |
| UBNT@2011-10-14 | UI | -0.114% | -9.4% | 2300 |
| DXCM@2005-04-14 | DXCM | 0.107% | 8.8% | 2432 |
| ZGNX@2010-11-23 | ZGNX | 0.097% | 7.9% | 1574 |
| PLUG@2004-01-02 | PLUG | -0.088% | -7.2% | 414 |
| FLGT@2016-09-29 | FLGT | 0.081% | 6.7% | 442 |
| CLVS@2011-11-16 | CLVS | -0.078% | -6.4% | 690 |
| NTLA@2016-05-06 | NTLA | 0.073% | 6.0% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00546 | 172.2% | 0.9408% | 7.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00500 | 134.8% | -0.6744% | -5.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00611 | 103.9% | -0.6349% | -5.2% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00949 | -50.3% | 0.4777% | 3.9% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | -0.01012 | 46.3% | -0.4689% | -3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00491 | 92.7% | -0.4554% | -3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00256 | 168.1% | 0.4297% | 3.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00724 | -57.8% | 0.4185% | 3.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.01036 | 37.1% | -0.3847% | -3.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00580 | 64.9% | 0.3764% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -15% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.28% against 1.13%).
- Against the market: long side 0.80% a year (Sharpe 0.33), short side 0.34% (Sharpe 0.15; positive = its names lagged the market); long share 70%. Raw: long 8.67%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.58% | 0.34 | 0.30 |
| mid | 65% | 0.73% | 0.40 | 0.33 |
| high | -16% | -0.18% | -0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.387% | -34.1% | 475 |
| NVAX@2004-01-02 | NVAX | 0.307% | 27.1% | 367 |
| ZGNX@2010-11-23 | ZGNX | 0.144% | 12.7% | 588 |
| CLVS@2011-11-16 | CLVS | -0.127% | -11.2% | 209 |
| SM@2004-01-02 | SM | -0.113% | -10.0% | 412 |
| RUBI@2014-04-02 | MGNI | -0.103% | -9.1% | 135 |
| CPE@2004-01-02 | CPE | 0.102% | 9.0% | 129 |
| ATRO@2004-01-02 | ATRO | 0.092% | 8.1% | 423 |
| TTPH@2013-03-20 | TTPH | 0.092% | 8.1% | 140 |
| UBNT@2011-10-14 | UI | -0.091% | -8.1% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00768 | 172.2% | 1.3235% | 11.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00843 | 134.8% | -1.1370% | -10.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00860 | 92.7% | -0.7971% | -7.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00698 | 103.9% | -0.7255% | -6.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00654 | 95.9% | -0.6275% | -5.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00940 | -57.8% | 0.5431% | 4.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00799 | 67.9% | -0.5423% | -4.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00807 | 62.9% | 0.5077% | 4.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00820 | -60.0% | 0.4922% | 4.3% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.00979 | 49.8% | -0.4878% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.17 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **21,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
