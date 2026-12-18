# r2_nw3_bad_news_drift_asymmetry__1530_vsall_hardf

[1530] __1530_vsall on focused (one-ticker) hard articles only.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.58 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.57 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -211% / 22% / -42% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.57 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | 0.33 |
| residual Sharpe after momentum and reversal | 0.58 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.53 |
| rank IC x 100 | 0.04 | -0.03 |
| IC t-stat | 0.30 | -0.26 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.07 |
| Sharpe, gross, best-net half-life | 0.53 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.58** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.36 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.04 | 0.00 | 0.13 | -0.19 | -0.14 | 0.15 | 0.01 | 0.01 | 0.00 | -0.03 | 0.01 | 0.09 | -0.01 | -0.03 | 0.13 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.37 | -2.22% | 2.79% | 22.2% |
| 2 | -0.54 | 0.56 | -1.06% | 1.90% | 15.1% |
| 5 | -0.38 | 0.60 | -0.65% | 1.43% | 11.4% |
| 10 | -0.23 | 0.59 | -0.36% | 1.04% | 8.3% |
| 20 | -0.08 | 0.58 | -0.12% | 0.74% | 5.8% |
| 40 | 0.04 | 0.57 | 0.07% | 0.54% | 4.3% |
| 60 | 0.07 | 0.53 | 0.11% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.04 | 0.01 | 0.04 | 0.01 | -0.04 | -0.04 | -0.00 | 0.06 | 0.02 | 0.05 | -0.01 | 0.05 | 0.03 | 0.05 | 0.08 | 0.08 | 0.10 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.34 | -1.50 | 0.22 | -1.27 | -0.56 | -1.08 |
| 2013 | -0.60 | 0.62 | -0.65 | 1.55 | -0.17 | -1.60 | -2.21 |
| 2014 | 0.94 | 0.61 | -0.74 | 1.05 | -0.84 | -0.17 | -0.77 |
| 2015 | 0.59 | 1.38 | 0.25 | 0.77 | -0.77 | 0.28 | -0.28 |
| 2016 | -0.81 | -0.54 | -1.46 | 0.03 | -1.28 | 0.83 | 0.44 |
| 2017 | 0.75 | 0.73 | -0.34 | 1.00 | -0.57 | 1.34 | 0.86 |
| 2018 | 0.45 | 1.01 | -0.04 | 0.93 | -0.50 | 1.60 | 1.13 |
| 2019 | 0.16 | -1.15 | -2.04 | -3.22 | -4.49 | -0.00 | -0.48 |
| 2020 | -0.08 | 2.36 | 1.65 | 1.44 | 0.38 | 2.21 | 1.83 |
| 2021 | -0.90 | 0.87 | 0.07 | 0.56 | -0.51 | 0.00 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: -211% of the gross P&L (22% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.95% against 1.03%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 1.03% (Sharpe 0.52; positive = its names lagged the market); long share 1%. Raw: long 7.87%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.03 | 0.25 |
| mid | 56% | 0.58% | 0.51 | 0.32 |
| high | 41% | 0.43% | 0.39 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.113% | -11.0% | 525 |
| TSLA@2010-06-29 | TSLA | -0.087% | -8.5% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.073% | 7.1% | 2517 |
| OMER@2009-10-08 | OMER | -0.066% | -6.4% | 1742 |
| TGTX@2013-05-30 | TGTX | -0.062% | -6.0% | 1579 |
| ALNY@2004-05-28 | ALNY | -0.061% | -5.9% | 2517 |
| IMMU@2004-01-02 |  | -0.058% | -5.6% | 926 |
| CSIQ@2006-11-09 | CSIQ | -0.057% | -5.5% | 2142 |
| OSTK@2004-01-02 | OSTK | -0.054% | -5.3% | 2181 |
| CODX@2017-07-12 | CODX | 0.053% | 5.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00441 | 103.9% | -0.4579% | -4.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00467 | 83.9% | -0.3914% | -3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00442 | 87.0% | -0.3843% | -3.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00609 | -62.3% | 0.3792% | 3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00449 | 74.6% | -0.3350% | -3.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00750 | -44.4% | 0.3333% | 3.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00462 | 51.7% | -0.2390% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00196 | 121.7% | -0.2384% | -2.3% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.00597 | 39.2% | -0.2337% | -2.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00523 | -44.4% | 0.2322% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -381% of the gross P&L (29% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.01% against 0.82%).
- Against the market: long side -0.22% a year (Sharpe -0.17), short side 1.06% (Sharpe 0.40; positive = its names lagged the market); long share -27%. Raw: long 7.65%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.08% | -0.06 | 0.25 |
| mid | 55% | 0.45% | 0.31 | 0.31 |
| high | 54% | 0.45% | 0.32 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.121% | -14.7% | 985 |
| IMMU@2004-01-02 |  | -0.118% | -14.4% | 926 |
| PTCT@2013-06-20 | PTCT | 0.109% | 13.2% | 1826 |
| RETA@2016-05-26 | RETA | -0.108% | -13.1% | 838 |
| MRNA@2018-12-07 | MRNA | -0.094% | -11.4% | 525 |
| CODX@2017-07-12 | CODX | 0.093% | 11.3% | 442 |
| TSLA@2010-06-29 | TSLA | -0.083% | -10.1% | 2517 |
| OMER@2009-10-08 | OMER | -0.076% | -9.2% | 1742 |
| ALNY@2004-05-28 | ALNY | -0.075% | -9.1% | 2517 |
| MTSC@2004-01-02 |  | -0.072% | -8.7% | 2348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.01346 | 62.5% | -0.8415% | -10.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00465 | 134.8% | -0.6270% | -7.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00562 | 103.9% | -0.5842% | -7.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00901 | -62.3% | 0.5614% | 6.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00423 | 124.5% | -0.5267% | -6.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00417 | 121.7% | -0.5077% | -6.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00888 | 57.0% | -0.5062% | -6.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00799 | -61.9% | 0.4950% | 6.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00579 | 83.9% | -0.4855% | -5.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00535 | 87.0% | -0.4651% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **34,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
