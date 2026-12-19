# r2_an34_pt_against_price__ug

As main, ungated: both legs against every other universe name at 0 (a thin event book keeps its weights under industry neutralisation).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 44% / 16% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0096 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 6.6% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 1.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.64 |
| residual Sharpe after momentum and reversal | 0.68 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.63 |
| rank IC x 100 | -0.03 | -0.12 |
| IC t-stat | -0.15 | -0.57 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.19 |
| Sharpe, gross, best-net half-life | 0.76 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.68** | 0.10 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.76 | 0.68 | 0.10 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.11 | -0.04 | 0.05 | -0.02 | 0.16 | -0.07 | 0.11 | -0.02 | -0.09 | -0.10 | -0.04 | -0.10 | 0.08 | 0.05 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.76 | 1.03% | 0.83% | 6.6% |
| 2 | 0.37 | 0.67 | 0.95% | 0.64% | 5.1% |
| 5 | 0.29 | 0.57 | 0.72% | 0.56% | 4.4% |
| 10 | 0.14 | 0.40 | 0.34% | 0.50% | 3.9% |
| 20 | -0.19 | 0.07 | -0.43% | 0.41% | 3.3% |
| 40 | -0.30 | -0.05 | -0.67% | 0.36% | 2.9% |
| 60 | -0.20 | 0.05 | -0.43% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.00 | 0.12 | 0.17 | 0.10 | 0.03 | 0.06 | 0.05 | 0.05 | 0.11 | 0.12 | 0.09 | 0.05 | 0.08 | 0.11 | 0.15 | 0.04 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.34 | -0.65 | -0.34 | -0.65 | -0.34 | -0.65 |
| 2013 | -0.58 | -0.41 | -0.92 | -0.41 | -0.92 | -0.41 | -0.92 |
| 2014 | 0.78 | 2.60 | 2.17 | 2.60 | 2.17 | 2.60 | 2.17 |
| 2015 | -0.29 | 1.10 | 0.69 | 1.10 | 0.69 | 1.10 | 0.69 |
| 2016 | 0.92 | 0.24 | -0.07 | 0.24 | -0.07 | 0.24 | -0.07 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.84 | 1.14 | 0.80 | 1.14 | 0.80 | 1.14 | 0.80 |
| 2019 | 0.35 | -0.72 | -1.14 | -0.72 | -1.14 | -0.72 | -1.14 |
| 2020 | -0.61 | 1.56 | 1.15 | 1.56 | 1.15 | 1.56 | 1.15 |
| 2021 | -0.40 | 1.35 | 0.94 | 1.35 | 0.94 | 1.35 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 134% of the gross P&L (44% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.95% against 2.01%).
- Against the market: long side 0.88% a year (Sharpe 0.37), short side 1.12% (Sharpe 0.51; positive = its names lagged the market); long share 44%. Raw: long 7.30%, short -5.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.38% | 0.28 | 0.13 |
| mid | 49% | 0.99% | 0.54 | 0.19 |
| high | 32% | 0.65% | 0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.284% | -14.1% | 975 |
| ZONA@2004-01-02 | RPRX | 0.233% | 11.6% | 566 |
| GDP@2004-01-02 | GDP | -0.164% | -8.2% | 549 |
| CLF@2004-01-02 | CLF | -0.145% | -7.2% | 1469 |
| FB@2012-05-18 | FB | 0.129% | 6.4% | 1385 |
| AUXL@2004-07-23 |  | 0.124% | 6.2% | 569 |
| WAGE@2012-05-10 |  | 0.114% | 5.7% | 733 |
| FANG@2012-10-12 | FANG | 0.108% | 5.3% | 1301 |
| LULU@2007-07-30 | LULU | 0.107% | 5.3% | 1563 |
| OIS@2004-01-02 | OIS | 0.106% | 5.3% | 1121 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02688 | 50.0% | -1.3450% | -6.7% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.02637 | 44.9% | 1.1836% | 5.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01354 | 74.3% | 1.0066% | 5.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01098 | 61.9% | 0.6800% | 3.4% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | -0.01679 | -40.0% | 0.6712% | 3.3% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.02169 | 30.5% | 0.6623% | 3.3% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.01174 | -51.3% | 0.6024% | 3.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00649 | -89.9% | -0.5831% | -2.9% | yes |
| 2015-04-27 | AERI@2013-10-25 | AERI | -0.03456 | -16.9% | 0.5827% | 2.9% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | -0.01978 | -29.2% | 0.5780% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.06 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **92,031**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
