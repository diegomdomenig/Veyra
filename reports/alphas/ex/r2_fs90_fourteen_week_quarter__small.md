# r2_fs90_fourteen_week_quarter__small

As the main score, events only in names with market cap below the universe median at t-1 (catalogue: stronger in the smaller half).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 62% / 40% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0067 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 4.35% |
| daily turnover | 10.8% |
| cost-model cost a year | 15.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.32% / 0.55% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.55 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.55 |
| residual Sharpe after momentum and reversal | 0.47 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.63 |
| rank IC x 100 | -0.41 | 0.31 |
| IC t-stat | -1.34 | 1.68 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.74 |
| Sharpe, gross, best-net half-life | 0.47 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.45 |
| best-net half-life | 2 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.47 | **0.47** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.42 | 0.03 | 0.18 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.00 | -0.03 | 0.00 | 0.04 | 0.01 | 0.02 | -0.01 | -0.01 | 0.02 | -0.03 | 0.02 | -0.02 | 0.00 | 0.01 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.47 | 4.04% | 1.66% | 13.1% |
| 2 | 0.35 | 0.47 | 4.35% | 1.36% | 10.8% |
| 5 | 0.34 | 0.46 | 3.78% | 1.17% | 9.3% |
| 10 | 0.14 | 0.26 | 1.29% | 0.94% | 7.5% |
| 20 | 0.08 | 0.20 | 0.57% | 0.66% | 5.3% |
| 40 | 0.02 | 0.14 | 0.10% | 0.54% | 4.3% |
| 60 | -0.39 | -0.25 | -1.89% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.33 | -0.42 | -0.65 | -0.42 | -0.66 | -0.80 | -0.81 | -0.79 | -0.74 | -0.52 | -0.67 | -0.63 | -0.38 | -0.32 | 0.02 | 0.01 | -0.08 | -0.07 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.45 | 0.56 | 0.38 | 1.16 | 0.96 | 0.56 | 0.38 |
| 2013 | -1.18 | 1.65 | 1.43 | 0.42 | 0.15 | 1.65 | 1.43 |
| 2014 | -1.13 | -0.75 | -0.82 | -0.58 | -0.66 | -0.75 | -0.82 |
| 2015 | 0.43 | 0.01 | -0.16 | 0.02 | -0.19 | 0.01 | -0.16 |
| 2016 | 0.65 | 0.36 | 0.24 | 0.42 | 0.28 | 0.36 | 0.24 |
| 2017 | -1.42 | -0.12 | -0.30 | -0.57 | -0.77 | -0.12 | -0.30 |
| 2018 | -0.12 | 0.15 | 0.05 | 0.64 | 0.50 | 0.15 | 0.05 |
| 2019 | -1.13 | 0.65 | 0.55 | 0.48 | 0.35 | 0.65 | 0.55 |
| 2020 | 3.24 | 2.11 | 2.05 | 2.24 | 2.17 | 2.11 | 2.05 |
| 2021 | -2.39 | 1.18 | 1.02 | 1.33 | 1.13 | 1.18 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.47

- Top 1% of name-days: 97% of the gross P&L (62% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 6.50% against 5.86%).
- Against the market: long side 5.32% a year (Sharpe 0.59), short side 0.55% (Sharpe 0.06; positive = its names lagged the market); long share 91%. Raw: long 9.55%, short -3.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 3.37% | 0.34 | 0.25 |
| mid | 34% | 1.98% | 0.25 | 0.20 |
| high | 9% | 0.51% | 0.20 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.890% | -32.3% | 499 |
| SONO@2018-08-02 | SONO | 1.236% | 21.1% | 284 |
| SKY@2004-01-02 | SKY | 1.120% | 19.1% | 392 |
| WGO@2004-01-02 | WGO | 1.083% | 18.5% | 1132 |
| DBRN@2004-01-02 | ASNA | -0.962% | -16.4% | 787 |
| SVU@2004-01-02 |  | -0.859% | -14.7% | 690 |
| EAT@2004-01-02 | EAT | 0.831% | 14.2% | 1458 |
| DENN@2005-05-10 | DENN | 0.653% | 11.1% | 978 |
| RECN@2004-01-02 | RGP | 0.568% | 9.7% | 1343 |
| SCS@2004-01-02 | SCS | 0.566% | 9.7% | 1458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37053 | 47.2% | -17.4940% | -29.9% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35083 | -29.9% | -10.4990% | -17.9% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33908 | 29.8% | 10.1189% | 17.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42277 | 18.9% | 7.9765% | 13.6% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26501 | 25.7% | 6.8082% | 11.6% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.30445 | 22.1% | -6.7398% | -11.5% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.29317 | -20.3% | 5.9429% | 10.2% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.37780 | 15.2% | 5.7254% | 9.8% |  |
| 2019-10-23 | WGO@2004-01-02 | WGO | 0.37484 | 15.2% | 5.7007% | 9.7% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30166 | -18.5% | -5.5663% | -9.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 103% of the gross P&L (63% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 6.51% against 5.82%).
- Against the market: long side 5.04% a year (Sharpe 0.55), short side 0.77% (Sharpe 0.08; positive = its names lagged the market); long share 87%. Raw: long 8.41%, short -2.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 2.04% | 0.20 | 0.21 |
| mid | 54% | 3.14% | 0.40 | 0.17 |
| high | 11% | 0.64% | 0.26 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.847% | -31.7% | 416 |
| SONO@2018-08-02 | SONO | 1.294% | 22.2% | 239 |
| WGO@2004-01-02 | WGO | 1.285% | 22.1% | 952 |
| SKY@2004-01-02 | SKY | 1.061% | 18.2% | 335 |
| DBRN@2004-01-02 | ASNA | -0.980% | -16.8% | 655 |
| PBY@2004-01-02 |  | 0.708% | 12.2% | 557 |
| SGH@2017-05-24 | SGH | 0.632% | 10.9% | 354 |
| EAT@2004-01-02 | EAT | 0.543% | 9.3% | 1228 |
| APOG@2004-01-02 | APOG | 0.530% | 9.1% | 1228 |
| SVU@2004-01-02 |  | -0.510% | -8.8% | 559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -30.6% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -18.1% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33915 | 29.8% | 10.1210% | 17.4% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.42959 | -23.2% | -9.9517% | -17.1% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -15.7% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 13.9% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.41352 | 19.5% | 8.0673% | 13.9% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 11.7% |  |
| 2020-03-16 | SCS@2004-01-02 | SCS | 0.39986 | -16.0% | -6.4159% | -11.0% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.25 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **61,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
