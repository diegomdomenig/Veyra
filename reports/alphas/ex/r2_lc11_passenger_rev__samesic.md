# r2_lc11_passenger_rev__samesic

[D], movers in the passenger's SIC2 only (contrast to xsic).

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 30% / 366% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0462 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / -0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.12 |
| residual Sharpe after momentum and reversal | -0.07 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.13 |
| rank IC x 100 | -0.10 | 0.05 |
| IC t-stat | -0.34 | 0.28 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.38 |
| Sharpe, gross, best-net half-life | -0.03 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.07** | -0.04 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.20 | -0.22 | -0.01 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | 0.01 | -0.06 | -0.02 | 0.09 | -0.08 | -0.06 | -0.05 | -0.02 | 0.03 | 0.05 | 0.13 | 0.10 | -0.09 | 0.06 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | -0.20 | -16.85% | 15.14% | 120.2% |
| 2 | -1.14 | -0.10 | -6.13% | 5.34% | 42.4% |
| 5 | -0.79 | -0.05 | -3.13% | 2.70% | 21.4% |
| 10 | -0.59 | -0.03 | -1.98% | 1.63% | 12.9% |
| 20 | -0.57 | -0.08 | -1.48% | 1.02% | 8.1% |
| 40 | -0.51 | -0.08 | -1.12% | 0.70% | 5.5% |
| 60 | -0.44 | -0.03 | -0.90% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.59 | -0.12 | 0.15 | -0.01 | -0.44 | 0.34 | -0.34 | 0.43 | -0.37 | -0.19 | -0.25 | -0.17 | -0.32 | -0.37 | 0.23 | -0.48 | -0.32 | 0.13 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.26 | 0.73 | 0.24 | 0.03 | -1.60 | 0.73 | 0.24 |
| 2013 | -1.18 | -1.16 | -1.65 | -2.25 | -4.46 | -1.16 | -1.65 |
| 2014 | 0.06 | 0.73 | 0.12 | -0.32 | -3.59 | 0.73 | 0.12 |
| 2015 | -0.41 | -1.08 | -1.56 | -0.09 | -2.71 | -1.08 | -1.56 |
| 2016 | 0.20 | -0.12 | -0.60 | 0.88 | -1.85 | -0.12 | -0.60 |
| 2017 | 0.73 | 1.15 | 0.60 | 1.90 | -0.92 | 1.15 | 0.60 |
| 2018 | -0.71 | 1.89 | 1.43 | 0.60 | -1.97 | 1.89 | 1.43 |
| 2019 | 1.15 | 0.41 | -0.00 | -2.52 | -4.60 | 0.41 | -0.00 |
| 2020 | 0.44 | -0.55 | -0.80 | -1.69 | -2.90 | -0.55 | -0.80 |
| 2021 | -0.00 | -1.18 | -1.54 | 1.03 | -0.13 | -1.18 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 45% of the gross P&L (30% of the absolute contributions); top 10 names: 366%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.12% against -0.06%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share -2%. Raw: long 7.86%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 387% | -0.21% | -0.23 | 0.17 |
| mid | 590% | -0.33% | -0.27 | 0.24 |
| high | -878% | 0.48% | 0.25 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | -0.157% | 283.9% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.157% | 283.9% | 521 |
| NVDA@2004-01-02 | NVDA | -0.156% | 282.7% | 2517 |
| VRX@2004-01-02 | BHC | -0.130% | 235.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.128% | 232.4% | 1532 |
| ENPH@2012-03-30 | ENPH | 0.108% | -196.3% | 988 |
| CGC@2018-05-24 | CGC | 0.107% | -193.9% | 652 |
| CLF@2004-01-02 | CLF | 0.105% | -190.9% | 2223 |
| SWKS@2004-01-02 | SWKS | 0.105% | -190.2% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.100% | -181.1% | 967 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.02314 | 39.4% | 0.9119% | -165.2% |  |
| 2020-09-09 | WORK@2019-06-20 | WORK | -0.05940 | -13.9% | 0.8266% | -149.8% |  |
| 2021-03-09 | APPY@2007-08-28 | RIOT | 0.01845 | 33.8% | 0.6238% | -113.0% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01642 | 35.8% | 0.5879% | -106.5% |  |
| 2020-06-04 | LCC@2005-09-27 | AAL | 0.01231 | 41.1% | 0.5058% | -91.7% |  |
| 2020-09-03 | WORK@2019-06-20 | WORK | -0.06078 | -7.9% | 0.4822% | -87.4% |  |
| 2021-03-01 | APPY@2007-08-28 | RIOT | 0.02122 | 22.5% | 0.4783% | -86.7% |  |
| 2014-10-08 | MACK@2012-03-29 | MACK | 0.05725 | 7.8% | 0.4456% | -80.7% |  |
| 2020-08-04 | APT@2004-01-02 | APT | 0.02278 | -19.3% | -0.4407% | 79.9% |  |
| 2020-12-04 | ACTY@2004-02-05 | PEIX | 0.04453 | 9.6% | 0.4276% | -77.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 66% of the gross P&L (54% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.40% against -1.54%).
- Against the market: long side -0.23% a year (Sharpe -0.04), short side -1.44% (Sharpe -0.22; positive = its names lagged the market); long share 14%. Raw: long 4.66%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.35% | 0.11 | 0.16 |
| mid | 91% | -1.40% | -0.24 | 0.17 |
| high | 32% | -0.49% | -0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -1.039% | 67.3% | 1675 |
| CRON@2018-02-27 | CRON | 0.856% | -55.4% | 387 |
| FCEL@2004-01-02 | FCEL | 0.561% | -36.3% | 163 |
| TFM@2010-11-05 |  | -0.537% | 34.8% | 774 |
| ESV@2004-01-02 |  | 0.532% | -34.5% | 1197 |
| WYNN@2004-01-02 | WYNN | -0.464% | 30.1% | 1675 |
| MGG@2004-01-02 | MGM | -0.441% | 28.6% | 1675 |
| NVAX@2004-01-02 | NVAX | -0.417% | 27.0% | 657 |
| KSU@2004-01-02 |  | 0.389% | -25.2% | 1675 |
| KBH@2004-01-02 | KBH | -0.377% | 24.4% | 1675 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | CRON@2018-02-27 | CRON | -0.38951 | -21.9% | 8.5166% | -55.2% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.18760 | -44.2% | -8.2933% | 53.8% |  |
| 2012-11-28 | TFM@2010-11-05 | TFM | 0.46357 | -12.4% | -5.7407% | 37.2% |  |
| 2021-10-18 | FCEL@2004-01-02 | FCEL | 0.23219 | 18.3% | 4.2417% | -27.5% |  |
| 2020-03-12 | KSU@2004-01-02 | KSU | -0.36003 | -11.4% | 4.0898% | -26.5% |  |
| 2020-03-09 | WYNN@2004-01-02 | WYNN | 0.27891 | -12.9% | -3.5891% | 23.3% |  |
| 2018-10-10 | ESV@2004-01-02 | ESV | -0.39940 | -8.4% | 3.3531% | -21.7% |  |
| 2013-06-06 | MKTG@2011-04-21 | MKTG | -0.25686 | 12.3% | -3.1684% | 20.5% |  |
| 2018-10-25 | KBH@2004-01-02 | KBH | -0.47028 | 6.6% | -3.1166% | 20.2% |  |
| 2012-06-11 | CNC@2004-01-02 | CNC | 0.13826 | -22.2% | -3.0756% | 19.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.10 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **14,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
