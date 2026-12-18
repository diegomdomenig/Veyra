# r2_pm6_id_mom_term__sign_xboth

Intraday up/down-day balance with total 12-1 T-stat and total-return balance regressed out.

Family PM, catalogue idea PM6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -755% / 11% / -161% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.19 | 0.11 |
| residual Sharpe after momentum and reversal | 0.10 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.66 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 0.76 | 0.52 |
| P&L t-stat, gross, unsmoothed | -0.28 | 0.15 |
| Sharpe, gross, best-net half-life | 0.09 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.10** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.19 | -0.19 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.07 | 0.11 | -0.04 | -0.10 | -0.06 | -0.01 | 0.07 | -0.03 | -0.23 | -0.15 | 0.05 | -0.06 | -0.02 | 0.11 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.19 | -1.60% | 1.07% | 8.5% |
| 2 | -0.75 | -0.20 | -1.11% | 0.57% | 4.5% |
| 5 | -0.74 | -0.27 | -1.09% | 0.44% | 3.5% |
| 10 | -0.76 | -0.33 | -1.11% | 0.38% | 3.0% |
| 20 | -0.69 | -0.28 | -0.99% | 0.34% | 2.7% |
| 40 | -0.48 | -0.07 | -0.67% | 0.32% | 2.6% |
| 60 | -0.32 | 0.09 | -0.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 | 0.07 | 0.06 | 0.04 | 0.04 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.05 | -0.38 | -0.79 | -0.37 | -1.24 | -0.38 | -0.79 |
| 2023 | 0.25 | 0.60 | 0.20 | 0.00 | -0.88 | 0.60 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -755% of the gross P&L (11% of the absolute contributions); top 10 names: -161%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.30% against 0.12%).
- Against the market: long side 0.20% a year (Sharpe 0.26), short side -0.09% (Sharpe -0.11; positive = its names lagged the market); long share 187%. Raw: long 1.12%, short -1.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1260% | -1.49% | -1.39 | 0.34 |
| mid | 710% | 0.84% | 0.93 | 0.33 |
| high | 649% | 0.77% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.153% | 129.5% | 333 |
| SNTA@2007-02-06 | MDGL | -0.147% | -123.9% | 501 |
| HYFM@2020-12-10 | HYFM | -0.131% | -110.8% | 125 |
| VACQ@2020-11-24 | RKLB | 0.124% | 105.0% | 209 |
| PSAC@2020-09-02 | FFIE | 0.117% | 99.1% | 20 |
| PBF@2012-12-13 | PBF | 0.113% | 95.7% | 501 |
| PTAC@2020-01-13 | PRCH | -0.112% | -94.9% | 83 |
| AVYA@2018-01-17 | AVYA | -0.107% | -90.7% | 104 |
| NVAX@2004-01-02 | NVAX | -0.101% | -85.5% | 501 |
| PRVB@2018-07-24 |  | -0.100% | -84.4% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00106 | 268.1% | -0.2855% | -121.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00086 | 259.7% | -0.2221% | -94.3% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00177 | 66.5% | 0.1175% | 49.9% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00181 | -54.8% | -0.0991% | -42.1% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00169 | 50.3% | 0.0852% | 36.2% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00133 | -61.8% | 0.0825% | 35.0% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00166 | 49.4% | -0.0819% | -34.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00105 | 71.8% | 0.0752% | 31.9% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00164 | -44.3% | 0.0726% | 30.8% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00126 | -56.9% | -0.0716% | -30.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 436% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.10% against -0.29%).
- Against the market: long side -0.15% a year (Sharpe -0.18), short side -0.17% (Sharpe -0.20; positive = its names lagged the market); long share 47%. Raw: long 0.78%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 445% | -1.27% | -1.24 | 0.34 |
| mid | -271% | 0.78% | 0.90 | 0.33 |
| high | -73% | 0.21% | 0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.114% | 39.9% | 481 |
| PRVB@2018-07-24 |  | -0.107% | 37.3% | 81 |
| APPY@2007-08-28 | RIOT | -0.105% | 36.7% | 421 |
| COIN@2021-04-14 | COIN | -0.101% | 35.1% | 438 |
| PSAC@2020-09-02 | FFIE | 0.098% | -34.3% | 20 |
| FRC@2010-12-09 |  | 0.096% | -33.5% | 333 |
| VACQ@2020-11-24 | RKLB | 0.090% | -31.4% | 209 |
| PBF@2012-12-13 | PBF | 0.086% | -30.1% | 501 |
| NAKD@2015-12-18 | CENN | 0.086% | -30.0% | 20 |
| VTYX@2021-10-21 | VTYX | -0.085% | 29.8% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00091 | 259.7% | -0.2366% | 41.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00062 | 268.1% | -0.1657% | 29.1% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00163 | 66.5% | 0.1083% | -19.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00120 | -83.1% | -0.0998% | 17.5% | yes |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00183 | 49.4% | -0.0904% | 15.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00100 | -80.6% | -0.0810% | 14.2% | yes |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00063 | 124.8% | -0.0787% | 13.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00058 | 135.8% | -0.0785% | 13.8% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00140 | -54.8% | -0.0768% | 13.5% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00136 | 52.6% | 0.0717% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.17 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
