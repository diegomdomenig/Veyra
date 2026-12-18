# r2_ow80_activist_sub5__small_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; less liquid half, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.19 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.11 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -700% / 44% / -220% |
| rank IC (1 session ahead), mean | -0.0064 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0255 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.69% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.07 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.14 | -0.14 |
| residual Sharpe after momentum and reversal | -0.19 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.07 |
| rank IC x 100 | -0.64 | 0.22 |
| IC t-stat | -1.00 | 0.45 |
| P&L t-stat, gross, unsmoothed | -0.49 | -0.48 |
| Sharpe, gross, best-net half-life | -0.12 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.12 | **-0.19** | -0.07 | 0.15 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.13 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | -0.03 | -0.04 | 0.06 | -0.02 | -0.07 | -0.14 | -0.02 | 0.01 | 0.02 | 0.09 | 0.10 | 0.09 | -0.01 | 0.04 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.14 | -1.14% | 0.68% | 5.4% |
| 2 | -0.38 | -0.19 | -1.32% | 0.63% | 5.0% |
| 5 | -0.67 | -0.48 | -2.51% | 0.64% | 5.1% |
| 10 | -0.64 | -0.47 | -2.90% | 0.66% | 5.2% |
| 20 | -0.30 | -0.15 | -1.75% | 0.69% | 5.5% |
| 40 | -0.26 | -0.12 | -1.20% | 0.40% | 3.1% |
| 60 | -0.36 | -0.22 | -1.67% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.64 | -1.00 | -0.92 | -0.79 | -0.37 | -0.75 | -0.31 | -0.14 | -0.99 | -0.99 | -0.08 | -0.08 | 0.56 | 0.69 | 1.08 | 0.13 | 0.48 | -0.11 | 0.32 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.82 | -0.07 | -0.17 | -1.12 | -1.27 | -0.07 | -0.17 |
| 2013 | -0.74 | 1.14 | 1.00 | 0.30 | 0.12 | 1.14 | 1.00 |
| 2014 | -0.05 | -0.46 | -0.60 | -1.25 | -1.39 | -0.46 | -0.60 |
| 2015 | 3.07 | -0.98 | -1.10 | 2.13 | 1.64 | -0.98 | -1.10 |
| 2016 | -4.09 | 0.78 | 0.64 | 0.18 | -0.18 | 0.78 | 0.64 |
| 2017 | 0.05 | -0.26 | -0.49 | 1.34 | 0.73 | -0.26 | -0.49 |
| 2018 | -1.10 | -0.47 | -0.65 | 0.10 | -0.38 | -0.47 | -0.65 |
| 2019 | 2.00 | 0.26 | 0.09 | 1.04 | 0.74 | 0.26 | 0.09 |
| 2020 | -3.18 | -1.24 | -1.37 | -0.53 | -0.77 | -1.24 | -1.37 |
| 2021 | 0.51 | 0.58 | 0.39 | 1.00 | 0.67 | 0.58 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.12

- Top 1% of name-days: -700% of the gross P&L (44% of the absolute contributions); top 10 names: -220%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.50% against -0.56%).
- Against the market: long side -0.69% a year (Sharpe -0.15), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 122%. Raw: long 6.94%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.58% | -0.15 | 0.46 |
| mid | -81% | 0.45% | 0.16 | 0.36 |
| high | 76% | -0.42% | -0.38 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CKP@2004-01-02 |  | 0.712% | -128.2% | 1067 |
| FOE@2004-01-02 | FOE | 0.538% | -97.0% | 2223 |
| BLDR@2005-06-22 | BLDR | 0.451% | -81.3% | 1542 |
| GLUU@2007-03-22 |  | -0.444% | 79.9% | 760 |
| VVUS@2004-01-02 | VVUS | -0.423% | 76.1% | 585 |
| VG@2006-05-24 | VG | 0.342% | -61.7% | 1447 |
| CW@2004-01-02 | CW | 0.331% | -59.6% | 2474 |
| ACHC@2011-11-01 | ACHC | 0.300% | -54.1% | 2192 |
| RYAM@2014-06-30 | RYAM | -0.297% | 53.4% | 870 |
| PAH@2014-01-23 | ESI | -0.290% | 52.3% | 1732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.16892 | 21.5% | 3.6350% | -65.5% |  |
| 2015-08-05 | GLUU@2007-03-22 | GLUU | 0.12700 | -20.6% | -2.6207% | 47.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02435 | 92.8% | 2.2591% | -40.7% |  |
| 2014-02-25 | VVUS@2004-01-02 | VVUS | 0.14861 | -13.2% | -1.9595% | 35.3% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.04026 | -43.6% | -1.7561% | 31.7% |  |
| 2013-07-02 | FOE@2004-01-02 | FOE | 0.17071 | -10.3% | -1.7534% | 31.6% |  |
| 2013-06-13 | FOE@2004-01-02 | FOE | 0.15021 | 9.6% | 1.4416% | -26.0% |  |
| 2013-10-24 | FOE@2004-01-02 | FOE | 0.08636 | 16.5% | 1.4254% | -25.7% |  |
| 2012-08-02 | CKP@2004-01-02 | CKP | 0.17239 | -8.2% | -1.4189% | 25.6% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | 0.03219 | -44.0% | -1.4171% | 25.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -7% of the gross P&L (56% of the absolute contributions); top 10 names: 154%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.40% against -0.43%).
- Against the market: long side -0.68% a year (Sharpe -0.23), short side 0.25% (Sharpe 0.33; positive = its names lagged the market); long share 156%. Raw: long 0.33%, short -0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.31% | -0.15 | 0.04 |
| mid | 30% | -0.13% | -0.06 | 0.04 |
| high | -2% | 0.01% | 0.02 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRA@2004-01-02 | XPER | -0.465% | 107.4% | 254 |
| VVUS@2004-01-02 | VVUS | -0.428% | 98.9% | 63 |
| SVMK@2018-09-26 | MNTV | -0.332% | 76.7% | 63 |
| VG@2006-05-24 | VG | 0.266% | -61.4% | 158 |
| VSAT@2004-01-02 | VSAT | 0.190% | -44.0% | 254 |
| LXU@2004-01-02 | LXU | -0.158% | 36.5% | 155 |
| IM@2004-01-02 | IM | -0.136% | 31.5% | 117 |
| CW@2004-01-02 | CW | 0.135% | -31.3% | 254 |
| CCC@2004-01-02 | CCC | 0.130% | -30.1% | 150 |
| AMBC@2013-05-01 | AMBC | 0.129% | -29.8% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-21 | TSRA@2004-01-02 | TSRA | 0.30711 | -14.8% | -4.5544% | 105.4% |  |
| 2014-02-25 | VVUS@2004-01-02 | VVUS | 0.30667 | -13.2% | -4.0435% | 93.6% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.18746 | 18.0% | 3.3688% | -77.9% |  |
| 2013-02-22 | CCC@2004-01-02 | CCC | 0.22148 | 8.7% | 1.9236% | -44.5% |  |
| 2020-06-17 | HI@2008-04-01 | HI | 0.38919 | -4.6% | -1.7780% | 41.1% |  |
| 2020-05-18 | WIFI@2011-05-04 | WIFI | 0.29870 | 5.9% | 1.7767% | -41.1% |  |
| 2014-05-14 | LXU@2004-01-02 | LXU | 0.31814 | -4.6% | -1.4774% | 34.2% |  |
| 2020-02-24 | SVMK@2018-09-26 | SVMK | 0.30074 | -4.7% | -1.4190% | 32.8% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.05211 | 27.0% | 1.4069% | -32.6% |  |
| 2020-05-26 | VSAT@2004-01-02 | VSAT | 0.10092 | 13.2% | 1.3360% | -30.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.94 | -1.25 |

## Trials

Trials in this window, every evaluation counted: **72,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
