# r2_in25_sell_abnormal_breadth__past_w21

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 21 from 21 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least 24); score -(NS - b) / sqrt(b + 1); W = 21 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.00 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.21 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 543% / 10% / -67% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.31 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | 0.14 |
| residual Sharpe after momentum and reversal | -0.00 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.59 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.40 | 0.82 |
| P&L t-stat, gross, unsmoothed | -0.39 | 0.21 |
| Sharpe, gross, best-net half-life | -0.10 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.08 | **-0.00** | -0.10 | 0.02 | 0.15 |
| unsmoothed (h0) | -0.28 | -0.23 | -0.09 | 0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.15 | -0.19 | -0.00 | -0.04 | 0.00 | -0.40 | -0.02 | 0.19 | -0.08 | -0.10 | -0.08 | 0.17 | -0.06 | -0.06 | 0.32 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.28 | -1.62% | 1.00% | 8.0% |
| 2 | -0.92 | -0.14 | -1.24% | 0.80% | 6.4% |
| 5 | -0.79 | -0.08 | -1.08% | 0.72% | 5.7% |
| 10 | -0.73 | -0.10 | -1.02% | 0.62% | 4.9% |
| 20 | -0.67 | -0.14 | -0.95% | 0.50% | 4.0% |
| 40 | -0.60 | -0.15 | -0.87% | 0.40% | 3.2% |
| 60 | -0.53 | -0.10 | -0.75% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.08 | 0.10 | 0.09 | 0.10 | 0.10 | 0.07 | 0.06 | 0.06 | 0.02 | 0.03 | 0.02 | 0.02 | 0.03 | 0.07 | 0.07 | -0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.02 | 0.34 | -0.32 | 0.02 | -0.87 | 0.07 | -0.37 |
| 2023 | 0.08 | -0.58 | -1.34 | -0.64 | -1.68 | -0.27 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.08

- Top 1% of name-days: 543% of the gross P&L (10% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.27% against -0.11%).
- Against the market: long side -0.36% a year (Sharpe -0.37), short side 0.23% (Sharpe 0.28; positive = its names lagged the market); long share 275%. Raw: long 0.56%, short -0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 255% | -0.28% | -0.34 | 0.33 |
| mid | 306% | -0.34% | -0.41 | 0.32 |
| high | -461% | 0.51% | 0.70 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.168% | 151.1% | 314 |
| QTRX@2017-12-07 | QTRX | 0.109% | -98.3% | 501 |
| EBS@2006-11-15 | EBS | -0.108% | 96.7% | 419 |
| RUN@2015-08-05 | RUN | 0.099% | -89.0% | 501 |
| FATE@2013-10-01 | FATE | -0.092% | 82.7% | 376 |
| IMGN@2004-01-02 | IMGN | -0.088% | 79.0% | 210 |
| RRC@2004-01-02 | RRC | 0.084% | -75.3% | 501 |
| LOVE@2018-06-27 | LOVE | 0.084% | -75.2% | 501 |
| PINS@2019-04-18 | PINS | 0.080% | -71.4% | 501 |
| AI@2020-12-09 | AI | 0.075% | -67.4% | 244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00055 | 259.7% | -0.1432% | 64.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00115 | 97.0% | -0.1120% | 50.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00080 | 135.8% | -0.1092% | 49.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00043 | 198.9% | -0.0855% | 38.6% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00122 | 68.5% | 0.0837% | -37.8% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00135 | -61.5% | -0.0832% | 37.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00081 | 93.9% | -0.0762% | 34.4% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00126 | -57.7% | -0.0729% | 32.9% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00108 | 65.6% | 0.0708% | -32.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00083 | -83.1% | 0.0690% | -31.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 156% of the gross P&L (10% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against -0.37%).
- Against the market: long side -0.61% a year (Sharpe -0.65), short side 0.21% (Sharpe 0.25; positive = its names lagged the market); long share 154%. Raw: long 0.32%, short -0.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 123% | -0.45% | -0.57 | 0.32 |
| mid | 85% | -0.31% | -0.38 | 0.32 |
| high | -108% | 0.40% | 0.54 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.135% | 36.9% | 314 |
| RUN@2015-08-05 | RUN | 0.115% | -31.4% | 501 |
| CDLX@2018-02-09 | CDLX | -0.110% | 30.2% | 293 |
| RRC@2004-01-02 | RRC | 0.105% | -28.8% | 501 |
| AMC@2013-12-18 | AMC | -0.097% | 26.4% | 417 |
| VNDA@2006-04-12 | VNDA | -0.090% | 24.7% | 439 |
| EBS@2006-11-15 | EBS | -0.089% | 24.4% | 419 |
| LOVE@2018-06-27 | LOVE | 0.084% | -23.1% | 501 |
| QURE@2014-02-05 | QURE | -0.084% | 22.9% | 501 |
| CRNCV@2019-09-16 | CRNC | -0.083% | 22.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00071 | 135.8% | -0.0970% | 13.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00098 | 97.0% | -0.0955% | 13.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00035 | 259.7% | -0.0920% | 12.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00104 | -83.1% | 0.0868% | -11.9% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00038 | 198.9% | -0.0757% | 10.4% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00121 | -61.5% | -0.0741% | 10.2% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00107 | 68.5% | 0.0732% | -10.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00073 | 93.9% | -0.0682% | 9.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00088 | -74.6% | -0.0655% | 9.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00110 | -57.7% | -0.0635% | 8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.19 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **4,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
