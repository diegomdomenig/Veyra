# r2_in80_dual_insider_relative__mkt

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; score = sum of rel over owners (0 for names without one); market + style neutral (the comparison runs across industries).

Family IN, catalogue idea IN80; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -627% / 18% / 22% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0024 / -2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.82.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | 0.11 |
| residual Sharpe after momentum and reversal | 0.09 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.16 |
| rank IC x 100 | 0.27 | -0.15 |
| IC t-stat | 1.73 | -2.23 |
| P&L t-stat, gross, unsmoothed | -0.29 | 0.35 |
| Sharpe, gross, best-net half-life | -0.10 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **0.09** | -0.11 | 0.01 | 0.20 |
| unsmoothed (h0) | -0.10 | 0.09 | -0.11 | 0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.16 | -0.13 | -0.01 | 0.05 | 0.03 | -0.41 | -0.03 | -0.20 | -0.06 | 0.23 | 0.23 | 0.16 | 0.19 | -0.16 | 0.21 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.10 | -1.10% | 0.71% | 5.6% |
| 2 | -0.76 | -0.19 | -1.11% | 0.58% | 4.6% |
| 5 | -0.78 | -0.24 | -1.13% | 0.53% | 4.2% |
| 10 | -0.79 | -0.28 | -1.13% | 0.48% | 3.8% |
| 20 | -0.78 | -0.31 | -1.10% | 0.42% | 3.3% |
| 40 | -0.77 | -0.35 | -1.09% | 0.35% | 2.8% |
| 60 | -0.82 | -0.42 | -1.16% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.23 | 0.24 | 0.24 | 0.24 | 0.26 | 0.25 | 0.25 | 0.21 | 0.24 | 0.24 | 0.30 | 0.28 | 0.26 | 0.28 | 0.27 | 0.27 | 0.30 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.45 | -0.29 | 0.45 | -0.29 | 0.45 | -0.29 |
| 2013 | 0.23 | 1.22 | 0.33 | 1.22 | 0.33 | 1.22 | 0.33 |
| 2014 | -0.04 | -0.95 | -1.75 | -0.95 | -1.75 | -0.95 | -1.75 |
| 2015 | 0.93 | 0.01 | -0.66 | 0.01 | -0.66 | 0.01 | -0.66 |
| 2016 | 0.04 | 0.23 | -0.49 | 0.23 | -0.49 | 0.23 | -0.49 |
| 2017 | 0.19 | 0.93 | 0.20 | 0.93 | 0.20 | 0.93 | 0.20 |
| 2018 | -0.13 | -0.16 | -0.82 | -0.16 | -0.82 | -0.16 | -0.82 |
| 2019 | 0.40 | -1.09 | -1.70 | -1.09 | -1.70 | -1.09 | -1.70 |
| 2020 | -0.23 | -0.65 | -1.13 | -0.65 | -1.13 | -0.65 | -1.13 |
| 2021 | 0.68 | -0.14 | -0.75 | -0.14 | -0.75 | -0.14 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: -627% of the gross P&L (18% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against -0.14%).
- Against the market: long side 0.23% a year (Sharpe 0.21), short side -0.37% (Sharpe -0.33; positive = its names lagged the market); long share -172%. Raw: long 8.11%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 206% | -0.29% | -0.34 | 0.23 |
| mid | -294% | 0.41% | 0.42 | 0.32 |
| high | 188% | -0.26% | -0.27 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.078% | 55.8% | 2285 |
| USCR@2011-02-01 |  | 0.049% | -35.3% | 1490 |
| ICPT@2012-10-11 | ICPT | -0.048% | 34.4% | 2014 |
| BE@2018-07-25 | BE | 0.047% | -33.9% | 547 |
| STMP@2004-01-02 |  | -0.045% | 32.3% | 2475 |
| BYD@2004-01-02 | BYD | -0.044% | 31.7% | 2517 |
| OIS@2004-01-02 | OIS | 0.044% | -31.5% | 2075 |
| CONN@2004-01-02 | CONN | 0.044% | -31.4% | 1970 |
| CD@2004-01-02 | CAR | -0.042% | 30.5% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.042% | -30.5% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00157 | 281.1% | -0.4415% | 31.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00217 | 134.8% | -0.2928% | 21.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00175 | 146.0% | -0.2560% | 18.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00210 | 103.9% | -0.2181% | 15.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00217 | 92.7% | -0.2016% | 14.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00210 | 88.3% | 0.1859% | -13.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00188 | -89.9% | -0.1692% | 12.2% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00147 | 112.2% | -0.1652% | 11.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00206 | -72.0% | 0.1481% | -10.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00171 | -85.4% | 0.1460% | -10.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.30 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **88,699**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
