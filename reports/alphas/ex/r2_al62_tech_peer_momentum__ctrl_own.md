# r2_al62_tech_peer_momentum__ctrl_own

AL62 control: the company's own industry-adjusted return summed over rows t-21 .. t-1 (short-term momentum; negative = reversal), on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.88 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / -0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -255% / 16% / 142% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.69% / -1.93% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.88 | -0.65 |
| residual Sharpe after momentum and reversal | -0.06 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.04 |
| rank IC x 100 | -0.25 | -0.27 |
| IC t-stat | -1.32 | -1.26 |
| P&L t-stat, gross, unsmoothed | -2.42 | -2.06 |
| Sharpe, gross, best-net half-life | 0.14 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **-0.06** | 0.87 | -0.18 | 0.60 |
| unsmoothed (h0) | -0.88 | -0.58 | 0.13 | -0.71 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.19 | 0.10 | 0.08 | -0.06 | -0.11 | 0.69 | 0.08 | 0.25 | 0.31 | -0.27 | -0.30 | -0.24 | -0.22 | 0.20 | 0.61 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | -0.88 | -7.30% | 3.52% | 28.0% |
| 2 | -1.42 | -0.91 | -5.46% | 1.71% | 13.6% |
| 5 | -1.20 | -0.80 | -4.62% | 1.28% | 10.2% |
| 10 | -0.91 | -0.59 | -3.66% | 1.04% | 8.3% |
| 20 | -0.51 | -0.26 | -2.25% | 0.84% | 6.7% |
| 40 | -0.18 | 0.01 | -0.88% | 0.69% | 5.5% |
| 60 | -0.03 | 0.14 | -0.15% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.27 | -0.23 | -0.23 | -0.22 | -0.19 | -0.12 | -0.10 | -0.11 | -0.09 | -0.12 | 0.04 | 0.12 | 0.18 | 0.15 | 0.15 | 0.14 | 0.21 | 0.28 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | -0.81 | -0.99 | -1.43 | -2.85 | -0.81 | -0.99 |
| 2013 | -0.10 | 1.41 | 1.15 | 1.05 | -0.53 | 1.41 | 1.15 |
| 2014 | -0.25 | 0.19 | 0.00 | -0.37 | -1.61 | 0.19 | 0.00 |
| 2015 | 0.30 | 0.78 | 0.61 | -0.20 | -1.28 | 0.78 | 0.61 |
| 2016 | -1.30 | -1.72 | -1.95 | -2.65 | -3.93 | -1.72 | -1.95 |
| 2017 | -0.29 | 0.92 | 0.72 | -0.80 | -2.06 | 0.92 | 0.72 |
| 2018 | 0.50 | 1.00 | 0.82 | -0.50 | -1.87 | 1.00 | 0.82 |
| 2019 | -0.20 | -0.57 | -0.76 | -0.35 | -1.48 | -0.57 | -0.76 |
| 2020 | -0.43 | 0.03 | -0.09 | -1.82 | -2.32 | 0.03 | -0.09 |
| 2021 | -0.10 | 0.49 | 0.33 | -0.92 | -1.73 | 0.49 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -255% of the gross P&L (16% of the absolute contributions); top 10 names: 142%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.65% against 0.74%).
- Against the market: long side 2.69% a year (Sharpe 0.59), short side -1.93% (Sharpe -0.61; positive = its names lagged the market); long share 356%. Raw: long 10.53%, short -9.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -80% | -0.59% | -0.33 | 0.26 |
| mid | 111% | 0.82% | 0.31 | 0.32 |
| high | 70% | 0.51% | 0.19 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.302% | 40.9% | 2014 |
| AVII@2004-01-02 | SRPT | 0.248% | 33.6% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.124% | 16.9% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.123% | 16.7% | 903 |
| AXSM@2015-11-19 | AXSM | 0.123% | 16.6% | 695 |
| TROX@2012-06-18 | TROX | 0.122% | 16.6% | 1342 |
| PCYC@2004-01-02 |  | 0.115% | 15.7% | 857 |
| ENPH@2012-03-30 | ENPH | 0.109% | 14.7% | 989 |
| MGNX@2013-10-10 | MGNX | -0.108% | -14.7% | 1742 |
| INHX@2004-06-04 |  | -0.108% | -14.6% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00921 | 281.1% | 2.5878% | 35.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01092 | 199.7% | 2.1812% | 29.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00430 | 295.4% | -1.2717% | -17.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00778 | 140.1% | -1.0900% | -14.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00645 | 130.0% | -0.8391% | -11.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00850 | 76.3% | -0.6491% | -8.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00372 | 171.6% | -0.6376% | -8.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00496 | 120.1% | 0.5958% | 8.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00914 | 61.6% | 0.5628% | 7.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00391 | 130.4% | -0.5100% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.88

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.95 (return a year -3.69% against -3.53%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side -3.50% (Sharpe -1.07; positive = its names lagged the market); long share 1%. Raw: long 7.84%, short -11.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -1.18% | -0.76 | 0.27 |
| mid | 24% | -0.85% | -0.48 | 0.31 |
| high | 42% | -1.49% | -0.70 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | -0.122% | 3.4% | 1953 |
| PTCT@2013-06-20 | PTCT | -0.113% | 3.2% | 1826 |
| MXWL@2004-01-02 | MXWL | 0.095% | -2.7% | 901 |
| VECO@2004-01-02 | VECO | -0.089% | 2.5% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.085% | -2.4% | 2014 |
| TDSC@2004-01-02 | DDD | 0.082% | -2.3% | 2434 |
| MNK@2013-07-01 | MNK | 0.080% | -2.3% | 1302 |
| CYTK@2004-04-29 | CYTK | -0.076% | 2.2% | 1155 |
| SNTA@2007-02-06 | MDGL | -0.075% | 2.1% | 1319 |
| ARRY@2004-01-02 |  | 0.074% | -2.1% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00327 | 281.1% | 0.9200% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00306 | 295.4% | 0.9035% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00352 | 193.5% | 0.6809% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00298 | 199.7% | 0.5948% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00341 | 170.8% | -0.5828% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00385 | 130.4% | -0.5024% | 1.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00583 | 78.6% | 0.4586% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00316 | 140.1% | -0.4432% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00287 | 145.0% | -0.4155% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00241 | 171.6% | -0.4139% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.16 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **54,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
