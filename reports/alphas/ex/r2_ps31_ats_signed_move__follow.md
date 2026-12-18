# r2_ps31_ats_signed_move__follow

Large-trade side only: sum 2^-j z max(g, 0) (follow the large-trade moves).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.21 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.10 / -0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 621% / 15% / -204% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.54% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.67 | -0.52 |
| residual Sharpe after momentum and reversal | -0.21 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.15 |
| rank IC x 100 | -0.10 | -0.19 |
| IC t-stat | -1.11 | -1.59 |
| P&L t-stat, gross, unsmoothed | -1.91 | -1.70 |
| Sharpe, gross, best-net half-life | -0.07 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.07 | **-0.21** | 0.57 | -0.28 | 0.72 |
| unsmoothed (h0) | -0.67 | -0.12 | 0.03 | -0.45 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.27 | 0.14 | 0.07 | -0.07 | -0.10 | 0.72 | 0.27 | 0.29 | 0.31 | -0.33 | -0.37 | -0.30 | -0.29 | 0.22 | 0.72 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.13 | -0.67 | -10.91% | 9.23% | 73.3% |
| 2 | -3.21 | -0.71 | -7.84% | 5.85% | 46.5% |
| 5 | -2.40 | -0.67 | -6.09% | 4.13% | 32.8% |
| 10 | -1.88 | -0.62 | -4.94% | 3.05% | 24.2% |
| 20 | -1.34 | -0.45 | -3.75% | 2.23% | 17.7% |
| 40 | -0.83 | -0.21 | -2.57% | 1.66% | 13.2% |
| 60 | -0.57 | -0.07 | -1.89% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.08 | -0.01 | 0.08 | 0.03 | 0.00 | 0.03 | 0.06 | 0.08 | -0.03 | -0.12 | -0.06 | -0.02 | 0.04 | -0.03 | -0.02 | 0.03 | 0.04 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -2.13 | -2.78 | -3.40 | -11.76 | -2.13 | -2.78 |
| 2013 | -0.21 | 0.36 | -0.58 | -1.96 | -11.56 | 0.36 | -0.58 |
| 2014 | -0.02 | 0.27 | -0.51 | 0.45 | -6.83 | 0.27 | -0.51 |
| 2015 | -0.26 | 1.21 | 0.70 | -0.71 | -7.02 | 1.21 | 0.70 |
| 2016 | 0.24 | -0.84 | -1.55 | 0.43 | -5.86 | -0.84 | -1.55 |
| 2017 | 0.03 | 0.22 | -0.44 | 0.18 | -7.00 | 0.22 | -0.44 |
| 2018 | -0.13 | 1.27 | 0.67 | -0.98 | -7.56 | 1.27 | 0.67 |
| 2019 | 0.25 | -1.30 | -1.86 | 0.63 | -5.82 | -1.30 | -1.86 |
| 2020 | -0.47 | -0.29 | -0.55 | -1.85 | -3.87 | -0.29 | -0.55 |
| 2021 | 0.06 | 0.53 | 0.07 | 0.14 | -3.29 | 0.53 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.07

- Top 1% of name-days: 621% of the gross P&L (15% of the absolute contributions); top 10 names: -204%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.31% against -0.22%).
- Against the market: long side 0.32% a year (Sharpe 0.15), short side -0.54% (Sharpe -0.40; positive = its names lagged the market); long share -149%. Raw: long 8.18%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 150% | -0.33% | -0.30 | 0.34 |
| mid | -99% | 0.22% | 0.16 | 0.34 |
| high | 49% | -0.11% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.114% | 52.3% | 38 |
| GME@2004-01-02 | GME | 0.111% | -51.1% | 2283 |
| ICPT@2012-10-11 | ICPT | 0.105% | -48.2% | 2012 |
| IPOC@2020-06-12 | CLOV | 0.063% | -29.0% | 126 |
| TSLA@2010-06-29 | TSLA | 0.062% | -28.6% | 2517 |
| APPY@2007-08-28 | RIOT | 0.049% | -22.6% | 435 |
| SHOP@2015-05-21 | SHOP | 0.049% | -22.4% | 1405 |
| TNDM@2013-11-14 | TNDM | 0.041% | -18.7% | 901 |
| ESPR@2013-06-26 | ESPR | 0.039% | -17.9% | 1760 |
| MVIS@2004-01-02 | MVIS | 0.039% | -17.7% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00783 | 140.1% | -1.0969% | 50.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00297 | 281.1% | 0.8343% | -38.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00667 | 85.8% | 0.5725% | -26.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00284 | 134.8% | 0.3825% | -17.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00415 | 61.6% | 0.2558% | -11.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00268 | 92.7% | 0.2487% | -11.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00269 | 86.9% | -0.2335% | 10.7% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | -0.00764 | -30.0% | 0.2293% | -10.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00667 | 31.8% | 0.2124% | -9.8% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00652 | 32.4% | 0.2115% | -9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.67

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.77 (return a year -1.59% against -1.43%).
- Against the market: long side -1.19% a year (Sharpe -0.67), short side -0.24% (Sharpe -0.23; positive = its names lagged the market); long share 83%. Raw: long 6.70%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.49% | -0.53 | 0.34 |
| mid | 37% | -0.53% | -0.54 | 0.34 |
| high | 28% | -0.41% | -0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.055% | -3.8% | 2281 |
| ICPT@2012-10-11 | ICPT | 0.037% | -2.6% | 2011 |
| NKTR@2004-01-02 | NKTR | 0.032% | -2.2% | 2514 |
| BLUE@2013-06-19 | BLUE | 0.028% | -2.0% | 1866 |
| ESPR@2013-06-26 | ESPR | 0.028% | -1.9% | 1760 |
| BWS@2004-01-02 | CAL | -0.026% | 1.9% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.024% | 1.7% | 1593 |
| BLI@2004-01-02 | BIG | -0.023% | 1.6% | 2517 |
| SAH@2004-01-02 | SAH | -0.022% | 1.6% | 2517 |
| SIG@2004-11-16 | SIG | -0.022% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3158% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00100 | 281.1% | 0.2824% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2178% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1531% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00110 | 134.8% | 0.1479% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1352% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00077 | 172.2% | 0.1326% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00090 | 140.1% | -0.1254% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00101 | 112.4% | 0.1132% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00116 | 95.2% | 0.1108% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.17 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **27,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
