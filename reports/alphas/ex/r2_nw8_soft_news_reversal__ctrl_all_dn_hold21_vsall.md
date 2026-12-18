# r2_nw8_soft_news_reversal__ctrl_all_dn_hold21_vsall

Control for __dn_hold21_vsall: every drop z[k] <= -1, news or not, held 21, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.32 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.52 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 15% / 30% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.41 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.21 | 0.12 |
| residual Sharpe after momentum and reversal | 0.32 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.45 |
| rank IC x 100 | -0.03 | 0.07 |
| IC t-stat | -0.52 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.40 |
| Sharpe, gross, best-net half-life | 0.35 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.32** | -0.09 | 0.16 | 0.18 |
| unsmoothed (h0) | 0.21 | -0.15 | -0.03 | 0.23 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.25 | -0.11 | -0.02 | 0.04 | 0.01 | -0.42 | -0.17 | -0.05 | -0.11 | 0.20 | 0.27 | 0.22 | 0.20 | -0.07 | 0.31 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.80 | 0.21 | -3.17% | 3.29% | 26.1% |
| 2 | -0.94 | 0.43 | -1.62% | 2.12% | 16.8% |
| 5 | -0.62 | 0.48 | -1.04% | 1.60% | 12.7% |
| 10 | -0.43 | 0.43 | -0.74% | 1.24% | 9.8% |
| 20 | -0.31 | 0.35 | -0.55% | 0.95% | 7.5% |
| 40 | -0.31 | 0.20 | -0.60% | 0.74% | 5.9% |
| 60 | -0.36 | 0.08 | -0.74% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | 0.01 | 0.00 | -0.02 | -0.03 | -0.03 | 0.04 | 0.05 | 0.03 | 0.03 | -0.03 | -0.08 | -0.06 | -0.06 | -0.05 | -0.03 | -0.03 | -0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.43 | -1.03 | 0.45 | -2.53 | 0.54 | -0.21 |
| 2013 | -0.20 | -0.87 | -2.43 | -2.03 | -4.97 | -0.66 | -1.55 |
| 2014 | -0.46 | -1.09 | -2.27 | -1.88 | -4.15 | -0.76 | -1.43 |
| 2015 | -0.13 | -0.66 | -1.87 | -0.11 | -2.36 | -1.05 | -1.72 |
| 2016 | 0.15 | 2.58 | 1.32 | 1.75 | -0.78 | 2.42 | 1.65 |
| 2017 | -0.13 | -0.99 | -2.35 | -0.84 | -3.50 | -0.70 | -1.52 |
| 2018 | -0.06 | 0.00 | -1.42 | 1.02 | -1.81 | -0.28 | -1.09 |
| 2019 | 0.31 | 0.95 | -0.22 | 0.82 | -1.65 | 1.20 | 0.45 |
| 2020 | -0.09 | 1.06 | 0.43 | 0.27 | -0.78 | 1.02 | 0.58 |
| 2021 | 0.19 | 2.22 | 1.17 | 2.19 | 0.17 | 1.06 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: 69% of the gross P&L (15% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.84% against 0.81%).
- Against the market: long side 0.36% a year (Sharpe 0.36), short side 0.43% (Sharpe 0.40; positive = its names lagged the market); long share 46%. Raw: long 8.22%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.44% | 0.51 | 0.33 |
| mid | 29% | 0.23% | 0.23 | 0.34 |
| high | 17% | 0.13% | 0.16 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.050% | 6.2% | 357 |
| MAXR@2017-10-10 | MAXR | 0.044% | 5.5% | 756 |
| ICPT@2012-10-11 | ICPT | 0.043% | 5.3% | 2014 |
| IMMU@2004-01-02 |  | 0.042% | 5.2% | 926 |
| ISIS@2004-01-02 | IONS | -0.038% | -4.7% | 2517 |
| APA@2004-01-02 | APA | 0.034% | 4.2% | 2496 |
| ELF@2016-09-22 | ELF | 0.034% | 4.2% | 1070 |
| ESPR@2013-06-26 | ESPR | 0.033% | 4.0% | 1762 |
| AMC@2013-12-18 | AMC | -0.031% | -3.8% | 1491 |
| GCO@2004-01-02 | GCO | 0.031% | 3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00191 | 193.5% | 0.3699% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00100 | 281.1% | 0.2802% | 3.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00223 | 88.3% | 0.1974% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00098 | 199.7% | -0.1948% | -2.4% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00327 | 56.9% | 0.1863% | 2.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00175 | -91.8% | -0.1608% | -2.0% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1586% | -2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00123 | 121.7% | 0.1502% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1432% | 1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00128 | 110.5% | 0.1413% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 184% of the gross P&L (15% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.35% against 0.37%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.43% (Sharpe 0.49; positive = its names lagged the market); long share -20%. Raw: long 7.79%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.22% | 0.25 | 0.33 |
| mid | 90% | 0.34% | 0.33 | 0.34 |
| high | -49% | -0.18% | -0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | 0.046% | 12.3% | 756 |
| ARCT@2017-11-16 | ARCT | 0.045% | 12.1% | 357 |
| WVE@2015-11-11 | WVE | -0.043% | -11.6% | 632 |
| IMMU@2004-01-02 |  | 0.043% | 11.4% | 926 |
| GME@2004-01-02 | GME | -0.042% | -11.1% | 2285 |
| FARO@2004-01-02 | FARO | 0.037% | 9.9% | 2517 |
| MNTA@2004-06-22 |  | 0.034% | 9.1% | 2224 |
| CRUS@2004-01-02 | CRUS | 0.034% | 9.0% | 2517 |
| CSIQ@2006-11-09 | CSIQ | 0.032% | 8.6% | 2142 |
| SFIX@2017-11-17 | SFIX | 0.032% | 8.6% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00251 | 121.7% | 0.3051% | 8.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00236 | 99.8% | 0.2355% | 6.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00231 | 96.0% | 0.2220% | 6.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00246 | -87.3% | -0.2147% | -5.8% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1972% | 5.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00245 | 69.2% | 0.1697% | 4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1582% | -4.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00249 | -60.9% | -0.1513% | -4.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00242 | -61.9% | -0.1497% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00074 | 199.7% | -0.1481% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **65,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
