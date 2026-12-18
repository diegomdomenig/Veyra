# r2_sh26_svr_deretailed_proxy__w1_nooffx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 1, dsv from the regression on every regressor but the off-exchange share.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.34 / 1.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.46 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -2.47 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 1.10 |
| residual Sharpe after momentum and reversal | 1.34 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.27 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.85 | 1.53 |
| P&L t-stat, gross, unsmoothed | 3.63 | 3.21 |
| Sharpe, gross, best-net half-life | 0.60 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.34** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.31 | 1.34 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | -0.03 | 0.04 | -0.01 | 0.02 | 0.11 | -0.14 | 0.03 | 0.09 | -0.08 | -0.07 | -0.07 | 0.00 | 0.07 | 0.10 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.46 | 1.31 | -11.99% | 13.12% | 104.1% |
| 2 | -4.90 | 0.79 | -5.32% | 5.93% | 47.1% |
| 5 | -2.88 | 0.61 | -3.20% | 3.63% | 28.8% |
| 10 | -1.89 | 0.56 | -2.17% | 2.57% | 20.4% |
| 20 | -1.27 | 0.53 | -1.56% | 1.96% | 15.5% |
| 40 | -0.83 | 0.56 | -1.12% | 1.63% | 12.9% |
| 60 | -0.60 | 0.60 | -0.88% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | -0.08 | -0.08 | -0.12 | -0.03 | 0.02 | -0.11 | -0.03 | -0.02 | 0.03 | 0.03 | 0.02 | 0.04 | 0.04 | 0.04 | 0.02 | -0.03 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.65 | -12.33 | 2.65 | -12.33 | 0.25 | -1.45 |
| 2013 | 0.16 | 1.85 | -15.45 | 1.85 | -15.45 | 1.36 | -0.14 |
| 2014 | 0.63 | 4.23 | -12.08 | 4.23 | -12.08 | 2.76 | 1.37 |
| 2015 | 0.55 | 3.09 | -10.84 | 3.09 | -10.84 | 0.63 | -0.86 |
| 2016 | 0.19 | 3.49 | -9.71 | 3.49 | -9.71 | -0.13 | -1.45 |
| 2017 | 0.39 | 3.15 | -11.81 | 3.15 | -11.81 | 0.95 | -0.50 |
| 2018 | -0.30 | -0.84 | -14.88 | -0.84 | -14.88 | 0.80 | -0.60 |
| 2019 | -0.36 | -1.16 | -13.78 | -1.16 | -13.78 | -0.12 | -1.35 |
| 2020 | -0.13 | 0.55 | -7.75 | 0.55 | -7.75 | 0.72 | 0.02 |
| 2021 | -0.31 | -1.52 | -12.17 | -1.52 | -12.17 | -0.61 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 1.49% against 1.37%).
- Against the market: long side 1.23% a year (Sharpe 1.81), short side 0.14% (Sharpe 0.21; positive = its names lagged the market); long share 90%. Raw: long 9.11%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.17 | 0.33 |
| mid | 49% | 0.67% | 0.96 | 0.33 |
| high | 43% | 0.58% | 1.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.042% | -3.0% | 1709 |
| TLRY@2018-07-19 | TLRY | -0.037% | -2.7% | 554 |
| SNTA@2007-02-06 | MDGL | -0.036% | -2.6% | 1219 |
| GB@2004-01-02 | ITGR | 0.031% | 2.3% | 2501 |
| PBYI@2012-10-19 | PBYI | 0.031% | 2.3% | 1918 |
| TGI@2004-01-02 | TGI | -0.028% | -2.0% | 2517 |
| YELL@2004-01-02 | YRCW | -0.028% | -2.0% | 1353 |
| GCO@2004-01-02 | GCO | -0.027% | -2.0% | 2516 |
| MUR@2004-01-02 | MUR | 0.027% | 1.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.027% | 1.9% | 2502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2080% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1944% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1587% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1480% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1433% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1429% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1244% | -0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00101 | 106.0% | -0.1076% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00072 | 146.0% | -0.1052% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00100 | 99.8% | 0.0993% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.28 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **65,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
