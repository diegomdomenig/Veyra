# r2_sh1_svr_level_structural__xq21

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126 residual also on Q_21: the slow part of shorting net of the last month's (Wang, Yan and Zheng: long-term flow is the informed part).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.33 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.51 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.62 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.35 | 0.41 |
| residual Sharpe after momentum and reversal | 0.33 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.59 |
| rank IC x 100 | 0.02 | 0.06 |
| IC t-stat | 0.33 | 0.97 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.14 |
| Sharpe, gross, best-net half-life | 0.53 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.21 |
| best-net half-life | 40 | 40 |
| style R² | 0.22 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.57 | **0.33** | 0.07 | 0.08 | 0.10 |
| unsmoothed (h0) | 0.35 | 0.23 | 0.05 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.11 | -0.04 | -0.03 | 0.09 | -0.07 | 0.23 | -0.29 | 0.26 | 0.01 | -0.17 | 0.00 | 0.01 | 0.02 | 0.13 | 0.22 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.35 | -1.17% | 1.34% | 10.6% |
| 2 | -0.49 | 0.41 | -0.59% | 0.83% | 6.6% |
| 5 | -0.29 | 0.44 | -0.36% | 0.65% | 5.2% |
| 10 | -0.11 | 0.50 | -0.14% | 0.53% | 4.2% |
| 20 | 0.06 | 0.57 | 0.08% | 0.43% | 3.4% |
| 40 | 0.10 | 0.53 | 0.15% | 0.35% | 2.8% |
| 60 | 0.09 | 0.48 | 0.13% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.01 | 0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.05 | -0.05 | -0.05 | -0.04 | -0.06 | -0.06 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.69 | 1.01 | 1.25 | -0.50 | 1.54 | 0.96 |
| 2013 | -0.34 | -0.01 | -0.77 | -0.98 | -2.85 | 0.58 | -0.07 |
| 2014 | -0.46 | 0.70 | 0.12 | -0.58 | -2.08 | 0.93 | 0.43 |
| 2015 | -0.19 | 0.99 | 0.37 | -0.25 | -1.90 | 1.09 | 0.56 |
| 2016 | 0.25 | 0.50 | -0.04 | 1.24 | -0.20 | 0.17 | -0.28 |
| 2017 | 0.17 | 1.80 | 1.21 | 1.04 | -0.68 | 1.64 | 1.15 |
| 2018 | -0.09 | -0.58 | -1.12 | -0.04 | -1.39 | -0.62 | -1.06 |
| 2019 | 0.20 | 2.36 | 1.69 | 2.76 | 1.13 | 1.85 | 1.30 |
| 2020 | -0.03 | -0.57 | -0.89 | -1.43 | -2.25 | -0.42 | -0.71 |
| 2021 | 0.37 | 0.77 | 0.35 | 1.69 | 0.72 | 0.52 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.57

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.67% against 0.76%).
- Against the market: long side 0.44% a year (Sharpe 0.62), short side 0.33% (Sharpe 0.44; positive = its names lagged the market); long share 57%. Raw: long 8.30%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 1.00% | 0.85 | 0.34 |
| mid | -37% | -0.28% | -0.27 | 0.34 |
| high | 5% | 0.04% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.037% | 4.9% | 2013 |
| CD@2004-01-02 | CAR | -0.031% | -4.1% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.029% | 3.8% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.028% | 3.7% | 2053 |
| USNA@2004-01-02 | USNA | -0.026% | -3.4% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.026% | -3.4% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.025% | 3.3% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.025% | 3.3% | 1741 |
| PRTA@2012-12-21 | PRTA | 0.024% | 3.2% | 1910 |
| ERI@2014-09-22 | CZR | -0.024% | -3.2% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00110 | 281.1% | 0.3086% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1964% | 2.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00137 | -91.8% | -0.1259% | -1.7% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1126% | -1.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00127 | 82.0% | 0.1043% | 1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00095 | 103.9% | 0.0986% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00032 | 295.4% | 0.0948% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 130.4% | 0.0938% | 1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00130 | -72.0% | 0.0936% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00074 | 124.5% | -0.0925% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.30% against 0.42%).
- Against the market: long side 0.37% a year (Sharpe 0.56), short side 0.05% (Sharpe 0.08; positive = its names lagged the market); long share 88%. Raw: long 8.25%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 215% | 0.91% | 0.88 | 0.35 |
| mid | -79% | -0.33% | -0.38 | 0.34 |
| high | -36% | -0.15% | -0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOH@2004-01-02 | MOH | -0.027% | -6.5% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.027% | 6.3% | 2498 |
| PBYI@2012-10-19 | PBYI | 0.025% | 6.0% | 1950 |
| CVNA@2017-04-28 | CVNA | -0.023% | -5.5% | 902 |
| ARCO@2011-04-14 | ARCO | -0.023% | -5.5% | 1464 |
| Z@2011-07-20 | Z | -0.023% | -5.4% | 2390 |
| CDIS@2004-01-02 | HLX | -0.022% | -5.3% | 1965 |
| ASPS@2009-08-10 | ASPS | 0.022% | 5.2% | 2222 |
| RIG@2004-01-02 | RIG | 0.021% | 5.1% | 1949 |
| GEVA@2011-11-04 |  | -0.021% | -5.1% | 663 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00087 | 281.1% | 0.2448% | 5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2254% | 5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1920% | 4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1216% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1090% | 2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00086 | 119.6% | 0.1032% | 2.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00107 | -91.8% | -0.0985% | -2.3% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00088 | 112.2% | -0.0982% | -2.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00090 | 106.0% | 0.0954% | 2.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00109 | 82.0% | 0.0894% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **15,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
