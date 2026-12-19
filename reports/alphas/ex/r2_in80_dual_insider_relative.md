# r2_in80_dual_insider_relative

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.11** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -491% / 17% / 93% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0021 / -2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.11 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.11 | 0.12 |
| residual Sharpe after momentum and reversal | -0.01 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.18 |
| rank IC x 100 | 0.15 | 0.00 |
| IC t-stat | 1.66 | 0.04 |
| P&L t-stat, gross, unsmoothed | -0.33 | 0.37 |
| Sharpe, gross, best-net half-life | -0.34 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.41 |
| best-net half-life | 40 | 60 |
| style R² | 0.25 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.11 | **-0.01** | -0.10 | 0.02 | 0.14 |
| unsmoothed (h0) | -0.11 | -0.01 | -0.10 | 0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.14 | -0.04 | 0.05 | 0.00 | -0.45 | -0.01 | -0.20 | -0.11 | 0.23 | 0.22 | 0.14 | 0.21 | -0.18 | 0.25 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.11 | -1.21% | 0.82% | 6.5% |
| 2 | -0.92 | -0.23 | -1.17% | 0.63% | 5.0% |
| 5 | -0.92 | -0.29 | -1.16% | 0.55% | 4.3% |
| 10 | -0.90 | -0.32 | -1.13% | 0.49% | 3.9% |
| 20 | -0.86 | -0.32 | -1.07% | 0.42% | 3.4% |
| 40 | -0.84 | -0.34 | -1.04% | 0.36% | 2.8% |
| 60 | -0.86 | -0.40 | -1.07% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.13 | 0.12 | 0.10 | 0.13 | 0.15 | 0.17 | 0.16 | 0.14 | 0.16 | 0.16 | 0.15 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.30 | -0.67 | 0.30 | -0.67 | 0.06 | -0.55 |
| 2013 | 0.22 | 1.08 | -0.08 | 1.08 | -0.08 | -0.58 | -1.20 |
| 2014 | 0.04 | -0.29 | -1.31 | -0.29 | -1.31 | -1.59 | -2.13 |
| 2015 | 0.46 | -0.02 | -0.94 | -0.02 | -0.94 | -0.77 | -1.28 |
| 2016 | -0.17 | -0.61 | -1.54 | -0.61 | -1.54 | -0.18 | -0.72 |
| 2017 | 0.28 | 1.13 | 0.17 | 1.13 | 0.17 | 0.64 | 0.07 |
| 2018 | -0.08 | 0.30 | -0.57 | 0.30 | -0.57 | -0.16 | -0.72 |
| 2019 | 0.36 | -1.00 | -1.80 | -1.00 | -1.80 | 0.11 | -0.33 |
| 2020 | 0.04 | -0.51 | -1.12 | -0.51 | -1.12 | -0.67 | -1.06 |
| 2021 | 0.22 | -0.64 | -1.39 | -0.64 | -1.39 | -0.22 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.11

- Top 1% of name-days: -491% of the gross P&L (17% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against -0.14%).
- Against the market: long side 0.17% a year (Sharpe 0.17), short side -0.30% (Sharpe -0.30; positive = its names lagged the market); long share -126%. Raw: long 8.05%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 248% | -0.34% | -0.43 | 0.24 |
| mid | -278% | 0.38% | 0.44 | 0.32 |
| high | 129% | -0.18% | -0.20 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.093% | 67.3% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.048% | 34.6% | 2014 |
| USCR@2011-02-01 |  | 0.047% | -33.6% | 1490 |
| BE@2018-07-25 | BE | 0.044% | -32.0% | 547 |
| OIS@2004-01-02 | OIS | 0.042% | -30.4% | 2075 |
| STMP@2004-01-02 |  | -0.042% | 30.2% | 2475 |
| BYD@2004-01-02 | BYD | -0.040% | 29.2% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.040% | -29.1% | 1933 |
| RNG@2013-09-27 | RNG | -0.040% | 28.6% | 1616 |
| NVDA@2004-01-02 | NVDA | -0.040% | 28.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00154 | 281.1% | -0.4325% | 31.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00238 | 134.8% | -0.3208% | 23.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00179 | 146.0% | -0.2617% | 18.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00238 | 92.7% | -0.2207% | 16.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00197 | 103.9% | -0.2047% | 14.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00194 | 88.3% | 0.1710% | -12.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00183 | -89.9% | -0.1646% | 11.9% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00133 | 112.2% | -0.1486% | 10.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00211 | 67.9% | -0.1431% | 10.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00197 | -72.0% | 0.1420% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.22 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **88,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
