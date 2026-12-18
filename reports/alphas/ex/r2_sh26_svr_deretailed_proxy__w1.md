# r2_sh26_svr_deretailed_proxy__w1

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 1: the latest file's Z_63(dsv) alone (SH9's fastest window).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.71 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -2.46 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.20 | 1.00 |
| residual Sharpe after momentum and reversal | 1.23 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.17 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.67 | 1.35 |
| P&L t-stat, gross, unsmoothed | 3.36 | 2.94 |
| Sharpe, gross, best-net half-life | 0.55 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.20 | **1.23** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.20 | 1.23 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.20 | -0.01 | 0.05 | -0.01 | 0.03 | 0.12 | -0.14 | 0.05 | 0.07 | -0.11 | -0.09 | -0.09 | -0.02 | 0.09 | 0.12 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.71 | 1.20 | -12.10% | 13.09% | 103.9% |
| 2 | -5.04 | 0.70 | -5.41% | 5.91% | 46.9% |
| 5 | -2.98 | 0.52 | -3.29% | 3.61% | 28.7% |
| 10 | -1.96 | 0.49 | -2.24% | 2.56% | 20.3% |
| 20 | -1.32 | 0.47 | -1.61% | 1.95% | 15.4% |
| 40 | -0.86 | 0.51 | -1.17% | 1.61% | 12.8% |
| 60 | -0.63 | 0.55 | -0.93% | 1.50% | 11.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.07 | -0.07 | -0.08 | -0.11 | -0.03 | 0.02 | -0.11 | -0.03 | -0.01 | 0.02 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.03 | -0.04 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.51 | -12.80 | 2.51 | -12.80 | 0.16 | -1.57 |
| 2013 | 0.12 | 1.48 | -16.03 | 1.48 | -16.03 | 0.92 | -0.58 |
| 2014 | 0.52 | 3.53 | -12.88 | 3.53 | -12.88 | 2.93 | 1.49 |
| 2015 | 0.56 | 3.04 | -11.10 | 3.04 | -11.10 | 0.73 | -0.74 |
| 2016 | 0.18 | 3.18 | -10.08 | 3.18 | -10.08 | -0.46 | -1.75 |
| 2017 | 0.40 | 3.23 | -11.73 | 3.23 | -11.73 | 1.13 | -0.32 |
| 2018 | -0.31 | -1.02 | -15.15 | -1.02 | -15.15 | 0.89 | -0.49 |
| 2019 | -0.35 | -1.25 | -14.15 | -1.25 | -14.15 | -0.03 | -1.26 |
| 2020 | -0.09 | 0.70 | -7.74 | 0.70 | -7.74 | 0.93 | 0.27 |
| 2021 | -0.27 | -1.43 | -12.04 | -1.43 | -12.04 | -1.12 | -2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.20

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 1.36% against 1.24%).
- Against the market: long side 1.10% a year (Sharpe 1.64), short side 0.13% (Sharpe 0.20; positive = its names lagged the market); long share 89%. Raw: long 8.99%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.11 | 0.33 |
| mid | 47% | 0.58% | 0.85 | 0.33 |
| high | 47% | 0.58% | 1.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.040% | -3.2% | 1709 |
| TLRY@2018-07-19 | TLRY | -0.038% | -3.1% | 554 |
| SNTA@2007-02-06 | MDGL | -0.038% | -3.1% | 1219 |
| GB@2004-01-02 | ITGR | 0.032% | 2.6% | 2501 |
| TGI@2004-01-02 | TGI | -0.029% | -2.3% | 2517 |
| GCO@2004-01-02 | GCO | -0.029% | -2.3% | 2516 |
| YELL@2004-01-02 | YRCW | -0.029% | -2.3% | 1353 |
| HP@2004-01-02 | HP | 0.027% | 2.1% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.026% | 2.1% | 2502 |
| MUR@2004-01-02 | MUR | 0.026% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1931% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1666% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1588% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00093 | 170.8% | -0.1586% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1513% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1427% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1322% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00104 | 106.0% | -0.1107% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00072 | 146.0% | -0.1055% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 130.4% | -0.1010% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.26 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **63,751**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
