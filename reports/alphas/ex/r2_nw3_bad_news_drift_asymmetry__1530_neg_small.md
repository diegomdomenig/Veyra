# r2_nw3_bad_news_drift_asymmetry__1530_neg_small

[1530] __1530_neg in the small half (market-cap rank > 1,000).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.01 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.01 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3717% / 31% / 821% |
| rank IC (1 session ahead), mean | -0.0148 |
| IC information ratio, annualised | -1.87 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0185 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 3.3% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.07 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | -0.42 | -0.33 |
| residual Sharpe after momentum and reversal | 0.01 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.08 |
| rank IC x 100 | -1.48 | -1.24 |
| IC t-stat | -2.21 | -2.42 |
| P&L t-stat, gross, unsmoothed | -1.32 | -1.15 |
| Sharpe, gross, best-net half-life | -0.03 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.12 |
| best-net half-life | 40 | 10 |
| style R² | 0.04 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.03 | **0.01** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.42 | -0.19 | -0.01 | -0.11 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.02 | 0.03 | -0.12 | -0.10 | -0.01 | 0.03 | -0.02 | 0.06 | 0.04 | 0.05 | 0.10 | 0.05 | -0.05 | 0.04 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.42 | -1.28% | 0.67% | 5.3% |
| 2 | -0.52 | -0.15 | -0.83% | 0.55% | 4.3% |
| 5 | -0.43 | -0.10 | -0.78% | 0.54% | 4.3% |
| 10 | -0.39 | -0.10 | -0.81% | 0.51% | 4.1% |
| 20 | -0.39 | -0.17 | -1.07% | 0.46% | 3.6% |
| 40 | -0.28 | -0.03 | -0.71% | 0.42% | 3.3% |
| 60 | -0.36 | -0.11 | -0.90% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.48 | -1.48 | -1.03 | -1.67 | -2.02 | -1.71 | -2.09 | -1.10 | -1.02 | -1.70 | -0.75 | -0.59 | -0.76 | -1.10 | -0.50 | -0.56 | -0.45 | -0.08 | -0.43 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -3.10 | -0.41 | -0.75 | -0.48 | -1.17 | -0.41 | -0.75 |
| 2013 | 0.36 | -0.97 | -1.26 | -0.81 | -2.06 | -0.97 | -1.26 |
| 2014 | 3.84 | -0.11 | -0.36 | -1.62 | -2.42 | -0.11 | -0.36 |
| 2015 | -0.38 | -0.24 | -0.49 | 0.55 | 0.07 | -0.24 | -0.49 |
| 2016 | -2.44 | 0.50 | 0.29 | -0.44 | -1.04 | 0.50 | 0.29 |
| 2017 | -2.57 | 0.10 | -0.17 | 1.31 | 0.29 | 0.10 | -0.17 |
| 2018 | -3.11 | 0.61 | 0.35 | -0.34 | -0.96 | 0.61 | 0.35 |
| 2019 | -3.69 | -0.68 | -0.88 | -1.31 | -1.65 | -0.68 | -0.88 |
| 2020 | -0.63 | 0.23 | 0.02 | -1.22 | -1.40 | 0.23 | 0.02 |
| 2021 | -4.26 | 0.03 | -0.22 | 0.06 | -0.49 | 0.03 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.03

- Top 1% of name-days: 3717% of the gross P&L (31% of the absolute contributions); top 10 names: 821%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.08%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side -0.13% (Sharpe -0.04; positive = its names lagged the market); long share -32%. Raw: long 6.49%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -779% | 0.65% | 0.37 | 0.37 |
| mid | 1002% | -0.84% | -0.43 | 0.29 |
| high | -123% | 0.10% | 0.10 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.223% | 265.7% | 1540 |
| AXSM@2015-11-19 | AXSM | -0.209% | 249.3% | 446 |
| CDLX@2018-02-09 | CDLX | -0.141% | 168.3% | 446 |
| ARIA@2004-01-02 |  | -0.118% | 140.2% | 1048 |
| GCO@2004-01-02 | GCO | 0.106% | -126.0% | 2033 |
| TLRY@2018-07-19 | TLRY | -0.103% | 122.4% | 446 |
| WFII@2004-01-02 | KTOS | -0.101% | 120.5% | 981 |
| WCC@2004-01-02 | WCC | 0.099% | -118.4% | 2033 |
| EOLS@2018-02-08 | EOLS | 0.099% | -117.7% | 135 |
| YELP@2012-03-02 | YELP | -0.098% | 116.3% | 1760 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00606 | 295.4% | -1.7910% | 213.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.01425 | 70.5% | -1.0050% | 119.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.01304 | 69.6% | -0.9081% | 108.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01479 | -59.5% | 0.8804% | -104.9% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | -0.01356 | 51.5% | -0.6987% | 83.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01089 | -61.8% | 0.6735% | -80.3% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01128 | 56.9% | -0.6420% | 76.5% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01441 | 42.9% | -0.6179% | 73.6% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.01457 | -42.1% | 0.6140% | -73.2% |  |
| 2019-12-09 | FATE@2013-10-01 | FATE | -0.01428 | 41.3% | -0.5904% | 70.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 170% of the gross P&L (43% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.38% against -0.59%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side -0.52% (Sharpe -0.25; positive = its names lagged the market); long share 13%. Raw: long 0.86%, short -1.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | -0.28% | -0.31 | 0.04 |
| mid | 63% | -0.37% | -0.28 | 0.04 |
| high | -10% | 0.06% | 0.11 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -0.147% | 24.8% | 98 |
| TLRY@2018-07-19 | TLRY | -0.114% | 19.2% | 64 |
| FPRX@2013-09-18 | FPRX | -0.107% | 18.1% | 110 |
| AL@2011-04-19 | AL | -0.102% | 17.2% | 245 |
| ATRA@2014-10-16 | ATRA | -0.090% | 15.1% | 172 |
| NITE@2004-01-02 | KCG | -0.083% | 14.0% | 9 |
| CHGO@2004-01-02 | BJRI | 0.077% | -13.0% | 245 |
| CMTL@2004-01-02 | CMTL | -0.072% | 12.2% | 245 |
| GES@2004-01-02 | GES | -0.066% | 11.2% | 245 |
| MNTA@2004-06-22 | MNTA | 0.065% | -11.0% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.01050 | 124.5% | -1.3076% | 22.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01286 | 99.8% | -1.2833% | 21.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01450 | 57.0% | -0.8262% | 14.0% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.01208 | 65.2% | -0.7871% | 13.3% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01118 | 55.9% | -0.6248% | 10.6% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.01447 | -41.2% | 0.5968% | -10.1% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.01043 | 56.7% | -0.5918% | 10.0% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | -0.01482 | -38.7% | 0.5730% | -9.7% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.01230 | 45.4% | -0.5578% | 9.4% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.01402 | -36.5% | 0.5119% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.92 | -1.21 | -1.40 |

## Trials

Trials in this window, every evaluation counted: **35,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
