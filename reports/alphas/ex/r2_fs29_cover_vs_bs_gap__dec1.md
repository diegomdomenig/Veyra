# r2_fs29_cover_vs_bs_gap__dec1

Decrease leg with threshold X < -1%.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.22 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.15 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 803% / 28% / 278% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -0.97% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.26 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.17 | 0.24 |
| residual Sharpe after momentum and reversal | 0.22 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.24 |
| rank IC x 100 | -0.34 | -0.24 |
| IC t-stat | -1.99 | -1.51 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.79 |
| Sharpe, gross, best-net half-life | 0.18 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.00 |
| best-net half-life | 40 | 40 |
| style R² | 0.19 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.18 | **0.22** | -0.17 | 0.07 | 0.09 |
| unsmoothed (h0) | 0.17 | 0.20 | -0.13 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.19 | 0.04 | -0.03 | 0.11 | -0.27 | -0.09 | -0.18 | 0.02 | 0.15 | 0.22 | 0.27 | 0.20 | -0.18 | 0.19 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.17 | -1.89% | 2.27% | 18.0% |
| 2 | -0.77 | -0.20 | -2.99% | 1.95% | 15.5% |
| 5 | -0.59 | -0.07 | -2.13% | 1.63% | 13.0% |
| 10 | -0.25 | 0.18 | -0.76% | 1.07% | 8.5% |
| 20 | -0.16 | 0.10 | -0.45% | 0.49% | 3.9% |
| 40 | -0.07 | 0.18 | -0.18% | 0.41% | 3.3% |
| 60 | -0.07 | 0.18 | -0.18% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.36 | -0.32 | -0.29 | -0.26 | -0.29 | -0.24 | -0.25 | -0.26 | -0.20 | -0.33 | -0.23 | -0.19 | -0.21 | -0.24 | -0.33 | -0.34 | -0.31 | -0.33 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 0.59 | 0.31 | 0.77 | 0.20 | 0.59 | 0.31 |
| 2013 | -0.45 | -0.17 | -0.54 | -0.49 | -1.33 | -0.17 | -0.54 |
| 2014 | -0.49 | 0.25 | -0.07 | -1.07 | -1.85 | 0.25 | -0.07 |
| 2015 | -0.09 | 0.01 | -0.25 | 0.92 | 0.20 | 0.01 | -0.25 |
| 2016 | -0.27 | 1.80 | 1.53 | 1.42 | 0.58 | 1.80 | 1.53 |
| 2017 | -0.58 | -0.30 | -0.57 | -0.35 | -1.13 | -0.30 | -0.57 |
| 2018 | -0.48 | -0.52 | -0.75 | -1.19 | -1.96 | -0.52 | -0.75 |
| 2019 | -0.19 | 0.58 | 0.33 | 0.61 | -0.17 | 0.58 | 0.33 |
| 2020 | 0.87 | -0.87 | -1.07 | -0.28 | -0.79 | -0.87 | -1.07 |
| 2021 | -1.24 | 1.07 | 0.85 | 1.30 | 0.65 | 1.07 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.18

- Top 1% of name-days: 803% of the gross P&L (28% of the absolute contributions); top 10 names: 278%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.37% against 0.48%).
- Against the market: long side 1.45% a year (Sharpe 0.46), short side -0.97% (Sharpe -0.59; positive = its names lagged the market); long share 303%. Raw: long 9.31%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.00 | 0.35 |
| mid | 71% | 0.34% | 0.18 | 0.33 |
| high | 30% | 0.14% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.308% | 64.7% | 2083 |
| TTWO@2004-01-02 | TTWO | 0.223% | 46.8% | 2322 |
| LOW@2004-01-02 | LOW | 0.175% | 36.8% | 2517 |
| PANL@2004-01-02 | OLED | 0.145% | 30.5% | 2096 |
| BKD@2005-11-22 | BKD | -0.136% | -28.5% | 2070 |
| LPX@2004-01-02 | LPX | 0.128% | 26.9% | 474 |
| TRWH@2019-03-29 | BALY | 0.126% | 26.4% | 442 |
| AGO@2004-04-23 | AGO | 0.118% | 24.8% | 2517 |
| MU@2004-01-02 | MU | 0.118% | 24.7% | 2517 |
| FARO@2004-01-02 | FARO | 0.117% | 24.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.01558 | 91.1% | 1.4195% | 29.9% |  |
| 2020-03-24 | BKD@2005-11-22 | BKD | 0.01543 | 41.0% | 0.6326% | 13.3% |  |
| 2021-01-27 | WRLD@2004-01-02 | WRLD | 0.01808 | 31.5% | 0.5693% | 12.0% |  |
| 2020-03-16 | BKD@2005-11-22 | BKD | 0.01568 | -36.0% | -0.5641% | -11.9% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | 0.01125 | 46.9% | 0.5272% | 11.1% |  |
| 2018-01-18 | ESIO@2004-01-02 | ESIO | 0.02602 | 19.5% | 0.5072% | 10.7% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00868 | 58.3% | 0.5056% | 10.6% |  |
| 2020-11-09 | ROLL@2005-08-10 | ROLL | 0.03525 | 14.3% | 0.5035% | 10.6% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | 0.01470 | 32.3% | 0.4743% | 10.0% |  |
| 2018-02-22 | BKD@2005-11-22 | BKD | 0.02419 | -19.3% | -0.4674% | -9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 789% of the gross P&L (36% of the absolute contributions); top 10 names: 291%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.77% against 0.62%).
- Against the market: long side 1.49% a year (Sharpe 0.36), short side -0.85% (Sharpe -0.33; positive = its names lagged the market); long share 233%. Raw: long 9.42%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | -0.94% | -0.37 | 0.33 |
| mid | 201% | 1.25% | 0.45 | 0.33 |
| high | 49% | 0.31% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.432% | 69.2% | 258 |
| DVA@2004-01-02 | DVA | 0.361% | 57.7% | 1685 |
| GME@2004-01-02 | GME | -0.351% | -56.2% | 1491 |
| LOW@2004-01-02 | LOW | 0.293% | 46.9% | 1622 |
| OVTI@2004-01-02 |  | 0.288% | 46.0% | 693 |
| MYGN@2004-01-02 | MYGN | 0.282% | 45.2% | 1627 |
| WRLD@2004-01-02 | WRLD | 0.277% | 44.3% | 1346 |
| TRGP@2010-12-07 | TRGP | 0.234% | 37.4% | 1592 |
| GES@2004-01-02 | GES | 0.228% | 36.5% | 1666 |
| IGT@2004-01-02 | IGT | -0.224% | -35.9% | 475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-24 | IGT@2004-01-02 | IGT | 0.13669 | -14.8% | -2.0213% | -32.4% |  |
| 2012-02-01 | OVTI@2004-01-02 | OVTI | 0.16119 | 10.2% | 1.6470% | 26.4% |  |
| 2020-08-03 | LAKE@2004-01-02 | LAKE | 0.16445 | 6.9% | 1.1399% | 18.3% |  |
| 2014-02-03 | VAR@2004-01-02 | VAR | 0.30090 | -3.8% | -1.1287% | -18.1% |  |
| 2012-10-26 | AGI@2004-01-02 | BYI | 0.19574 | 5.5% | 1.0734% | 17.2% |  |
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.04468 | -22.3% | -0.9952% | -16.0% |  |
| 2020-01-14 | GME@2004-01-02 | GME | 0.07375 | -13.3% | -0.9779% | -15.7% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.07726 | 12.4% | 0.9581% | 15.4% |  |
| 2021-10-11 | AZPN@2004-01-02 | AZPN | 0.07547 | 12.3% | 0.9304% | 14.9% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.06941 | 13.4% | 0.9280% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.41 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **11,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
