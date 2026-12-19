# r2_in35_no_sell_into_strength__vs_z1

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; doubt test: traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.30 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.15 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 765% / 28% / 332% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.03 | -0.22 |
| residual Sharpe after momentum and reversal | 0.30 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.12 |
| rank IC x 100 | -0.05 | -0.11 |
| IC t-stat | -1.01 | -2.02 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.73 |
| Sharpe, gross, best-net half-life | 0.18 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.18 | **0.30** | -0.14 | -0.01 | 0.07 |
| unsmoothed (h0) | -0.03 | -0.03 | -0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.07 | -0.11 | -0.02 | 0.02 | -0.01 | -0.27 | 0.00 | -0.20 | 0.04 | 0.14 | 0.12 | 0.11 | 0.13 | -0.14 | 0.12 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | -0.03 | -6.97% | 6.64% | 52.7% |
| 2 | -0.87 | -0.15 | -3.96% | 3.06% | 24.3% |
| 5 | -0.55 | -0.04 | -2.30% | 1.89% | 15.0% |
| 10 | -0.38 | 0.01 | -1.42% | 1.21% | 9.6% |
| 20 | -0.31 | 0.02 | -0.99% | 0.80% | 6.3% |
| 40 | -0.16 | 0.18 | -0.37% | 0.53% | 4.2% |
| 60 | -0.23 | 0.10 | -0.48% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | -0.07 | -0.03 | -0.07 | -0.11 | -0.09 | -0.07 | -0.10 | -0.13 | -0.04 | -0.05 | 0.01 | -0.01 | 0.00 | 0.00 | 0.05 | -0.01 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.24 | -0.59 | 0.64 | -0.70 | -0.24 | -0.59 |
| 2013 | -0.18 | 0.37 | 0.07 | -0.61 | -2.12 | 0.37 | 0.07 |
| 2014 | -0.01 | 0.95 | 0.51 | -0.45 | -2.23 | 0.95 | 0.51 |
| 2015 | -0.31 | 0.58 | 0.13 | 0.48 | -1.43 | 0.58 | 0.13 |
| 2016 | 0.05 | 0.79 | 0.40 | -1.12 | -2.82 | 0.79 | 0.40 |
| 2017 | -0.15 | 0.76 | 0.41 | -0.71 | -2.28 | 0.76 | 0.41 |
| 2018 | 0.11 | 0.93 | 0.58 | -0.33 | -1.86 | 0.93 | 0.58 |
| 2019 | -0.15 | -0.77 | -1.10 | -0.95 | -2.30 | -0.77 | -1.10 |
| 2020 | 0.12 | -0.44 | -0.70 | 0.34 | -0.63 | -0.44 | -0.70 |
| 2021 | 0.21 | -0.71 | -1.01 | 1.83 | 0.82 | -0.71 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.18

- Top 1% of name-days: 765% of the gross P&L (28% of the absolute contributions); top 10 names: 332%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.35% against 0.41%).
- Against the market: long side 0.84% a year (Sharpe 0.29), short side -0.40% (Sharpe -0.14; positive = its names lagged the market); long share 193%. Raw: long 8.67%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 224% | 0.91% | 0.68 | 0.23 |
| mid | -154% | -0.63% | -0.44 | 0.30 |
| high | 30% | 0.12% | 0.09 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HMSY@2004-01-02 |  | 0.214% | 52.7% | 2348 |
| EXTR@2004-01-02 | EXTR | 0.198% | 48.8% | 754 |
| ALGN@2004-01-02 | ALGN | 0.180% | 44.3% | 2517 |
| FRX@2004-01-02 |  | 0.164% | 40.4% | 264 |
| HOMB@2006-06-23 | HOMB | 0.164% | 40.3% | 2517 |
| CSGP@2004-01-02 | CSGP | 0.160% | 39.4% | 2277 |
| BIO@2004-01-02 | BIO | 0.154% | 37.9% | 2225 |
| SIVB@2004-01-02 | SIVB | -0.147% | -36.1% | 2517 |
| RNG@2013-09-27 | RNG | 0.140% | 34.4% | 1390 |
| JKHY@2004-01-02 | JKHY | 0.122% | 29.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.02987 | 27.5% | 0.8221% | 20.2% |  |
| 2018-08-03 | HMSY@2004-01-02 | HMSY | 0.04919 | 16.3% | 0.7995% | 19.7% |  |
| 2017-05-04 | EXTR@2004-01-02 | EXTR | 0.06278 | 11.5% | 0.7221% | 17.8% |  |
| 2013-11-05 | BOFI@2005-03-15 | BOFI | -0.05524 | 12.6% | -0.6951% | -17.1% |  |
| 2013-10-30 | BOFI@2005-03-15 | BOFI | -0.05783 | -11.4% | 0.6565% | 16.2% |  |
| 2017-10-27 | ALGN@2004-01-02 | ALGN | 0.04003 | 16.2% | 0.6501% | 16.0% |  |
| 2019-08-07 | CBM@2004-01-02 | CBM | 0.01228 | 47.1% | 0.5787% | 14.2% |  |
| 2015-08-04 | IPCM@2008-01-25 | IPCM | 0.01604 | 35.6% | 0.5705% | 14.0% |  |
| 2021-05-12 | GPRE@2006-03-15 | GPRE | -0.07226 | -7.9% | 0.5673% | 14.0% |  |
| 2018-05-04 | GB@2004-01-02 | ITGR | 0.03741 | 14.2% | 0.5325% | 13.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -318% of the gross P&L (17% of the absolute contributions); top 10 names: -205%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.11% against -0.13%).
- Against the market: long side 0.32% a year (Sharpe 0.07), short side -0.35% (Sharpe -0.08; positive = its names lagged the market); long share -1195%. Raw: long 6.40%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1082% | -1.43% | -0.47 | 0.18 |
| mid | 282% | -0.37% | -0.12 | 0.25 |
| high | -1263% | 1.67% | 0.54 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMI@2004-01-02 | BMI | 0.371% | -281.7% | 160 |
| SPWRA@2008-09-30 | SPWR | 0.369% | -280.3% | 4 |
| GKOS@2015-06-25 | GKOS | 0.289% | -219.5% | 58 |
| OVTI@2004-01-02 | OVTI | -0.279% | 211.8% | 28 |
| NANO@2004-01-02 | ONTO | -0.257% | 194.8% | 61 |
| MKTO@2013-05-17 | MKTO | -0.249% | 188.6% | 31 |
| CSGP@2004-01-02 | CSGP | 0.233% | -176.7% | 182 |
| PSMT@2004-01-02 | PSMT | 0.229% | -173.4% | 66 |
| IIVI@2004-01-02 | IIVI | -0.221% | 167.3% | 108 |
| CRZO@2004-01-02 | CRZO | -0.217% | 164.3% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-24 | IIVI@2004-01-02 | IIVI | -0.15433 | 14.8% | -2.2855% | 173.6% |  |
| 2013-10-31 | PSMT@2004-01-02 | PSMT | 0.15080 | 12.1% | 1.8210% | -138.3% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.06857 | 25.1% | 1.7241% | -131.0% |  |
| 2020-02-26 | FRPT@2014-11-07 | FRPT | 0.17875 | -9.3% | -1.6691% | 126.8% |  |
| 2014-05-13 | DXPE@2004-01-02 | DXPE | 0.04025 | -39.3% | -1.5813% | 120.1% |  |
| 2012-04-02 | HUN@2005-02-11 | HUN | 0.22264 | 7.0% | 1.5574% | -118.3% |  |
| 2021-01-06 | BMI@2004-01-02 | BMI | 0.27737 | 5.4% | 1.4946% | -113.5% |  |
| 2021-01-19 | SPWRA@2008-09-30 | SPWR | 0.09400 | 15.3% | 1.4382% | -109.2% |  |
| 2016-05-31 | MKTO@2013-05-17 | MKTO | -0.14525 | 9.4% | -1.3668% | 103.8% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.05301 | -25.7% | -1.3637% | 103.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.08 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **74,069**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
