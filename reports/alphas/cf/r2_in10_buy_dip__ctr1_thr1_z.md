# r2_in10_buy_dip__ctr1_thr1_z

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 20 sessions, z-scored.

Family IN, catalogue idea IN10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.48** |
| Sharpe, gross, unsmoothed | -0.93 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.45 / -0.90 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.48 / -0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 28% / 143% |
| rank IC (1 session ahead), mean | 0.0105 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0121 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.11% / -0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.48 | -0.62 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.93 | -0.92 |
| residual Sharpe after momentum and reversal | -0.45 | -0.70 |
| Sharpe, gross, returns clipped at ±30% | -0.48 | -0.65 |
| rank IC x 100 | 1.05 | -0.15 |
| IC t-stat | 1.74 | -0.32 |
| P&L t-stat, gross, unsmoothed | -1.51 | -1.49 |
| Sharpe, gross, best-net half-life | -0.48 | -0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.48 | **-0.45** | -0.09 | 0.03 | 0.04 |
| unsmoothed (h0) | -0.93 | -0.90 | -0.06 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | 0.09 | 0.05 | 0.09 | 0.20 | -0.20 | -0.05 | -0.04 | -0.20 | -0.10 | -0.12 | -0.32 | -0.07 | 0.08 | 0.18 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | -0.93 | -4.87% | 1.92% | 15.2% |
| 2 | -2.02 | -1.50 | -6.40% | 1.48% | 11.7% |
| 5 | -2.07 | -1.62 | -6.66% | 1.21% | 9.6% |
| 10 | -1.06 | -0.73 | -3.90% | 0.95% | 7.5% |
| 20 | -0.94 | -0.67 | -2.91% | 0.59% | 4.7% |
| 40 | -0.84 | -0.57 | -2.29% | 0.48% | 3.8% |
| 60 | -0.75 | -0.48 | -1.92% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.05 | 0.97 | 1.18 | 0.81 | 0.80 | 0.89 | 1.32 | 1.07 | 1.17 | 0.92 | 0.97 | 0.81 | 0.77 | 1.01 | 1.02 | 0.80 | 0.90 | 1.09 | 0.74 | 1.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.05 | -1.08 | -1.34 | -1.55 | -2.24 | -1.08 | -1.34 |
| 2023 | 1.06 | 0.23 | -0.05 | -0.27 | -0.96 | 0.23 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.48

- Top 1% of name-days: 75% of the gross P&L (28% of the absolute contributions); top 10 names: 143%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -1.18% against -1.23%).
- Against the market: long side -1.11% a year (Sharpe -0.35), short side -0.11% (Sharpe -0.05; positive = its names lagged the market); long share 91%. Raw: long -0.21%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | -2.10% | -0.96 | 0.34 |
| mid | 59% | -0.72% | -0.44 | 0.30 |
| high | -130% | 1.59% | 0.98 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGFY@2021-02-11 |  | -0.615% | 50.0% | 224 |
| AAOI@2013-09-26 | AAOI | 0.528% | -43.0% | 82 |
| EHTH@2006-10-13 | EHTH | -0.478% | 38.9% | 189 |
| HYFM@2020-12-10 | HYFM | -0.450% | 36.6% | 125 |
| RTP@2020-11-09 | JOBY | -0.367% | 29.8% | 296 |
| TRHC@2016-09-29 | TRHC | -0.355% | 28.8% | 83 |
| DISH@2004-01-02 | DISH | -0.271% | 22.1% | 461 |
| CUTR@2004-03-31 | CUTR | -0.248% | 20.2% | 461 |
| ESTE@2011-01-26 |  | 0.246% | -20.1% | 352 |
| CTL@2004-01-02 | LUMN | 0.246% | -20.0% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00888 | 50.7% | 0.4499% | -18.4% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.01035 | -42.9% | -0.4442% | 18.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00411 | 93.9% | 0.3857% | -15.8% |  |
| 2022-05-13 | SGFY@2021-02-11 | SGFY | -0.02418 | 14.6% | -0.3527% | 14.4% |  |
| 2023-10-09 | AAOI@2013-09-26 | AAOI | 0.02023 | -16.5% | -0.3332% | 13.6% |  |
| 2022-11-10 | PETQ@2017-07-21 | PETQ | 0.00885 | 36.4% | 0.3219% | -13.2% |  |
| 2022-08-03 | IPOE@2020-11-30 | SOFI | -0.01102 | 28.4% | -0.3129% | 12.8% |  |
| 2022-08-05 | CVNA@2017-04-28 | CVNA | 0.00762 | 40.1% | 0.3052% | -12.5% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.01032 | 29.5% | 0.3045% | -12.5% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00616 | 49.2% | -0.3033% | 12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.93

- Top 1% of name-days: 170% of the gross P&L (50% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe -0.81 (return a year -2.39% against -2.79%).
- Against the market: long side -3.03% a year (Sharpe -0.88), short side 0.23% (Sharpe 0.09; positive = its names lagged the market); long share 108%. Raw: long -3.21%, short 0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -2.50% | -0.97 | 0.23 |
| mid | 46% | -1.29% | -0.58 | 0.18 |
| high | -35% | 0.99% | 0.50 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | -0.742% | 26.5% | 16 |
| CUTR@2004-03-31 | CUTR | -0.643% | 23.0% | 289 |
| TPIC@2016-07-22 | TPIC | -0.629% | 22.5% | 286 |
| TSE@2014-06-12 | TSE | -0.595% | 21.3% | 320 |
| DISH@2004-01-02 | DISH | -0.453% | 16.2% | 289 |
| IHRT@2019-07-18 | IHRT | -0.449% | 16.1% | 196 |
| LBIO@2015-02-26 | IOVA | -0.444% | 15.9% | 299 |
| ELAN@2018-09-20 | ELAN | 0.409% | -14.6% | 320 |
| BLI@2004-01-02 | BIG | 0.400% | -14.3% | 289 |
| CYH@2004-01-02 | CYH | -0.396% | 14.2% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.01117 | -80.4% | -0.8986% | 16.2% | yes |
| 2023-09-12 | VSPR@2020-11-24 | SKIN | 0.02870 | 23.6% | 0.6768% | -12.2% |  |
| 2023-10-04 | TSE@2014-06-12 | TSE | 0.03228 | -20.6% | -0.6650% | 12.0% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01986 | 31.6% | 0.6280% | -11.3% |  |
| 2022-06-28 | CVNA@2017-04-28 | CVNA | 0.03384 | -18.5% | -0.6246% | 11.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.01145 | -42.9% | -0.4915% | 8.8% |  |
| 2022-05-12 | CVNA@2017-04-28 | CVNA | 0.01925 | 24.7% | 0.4748% | -8.5% |  |
| 2023-10-04 | AAOI@2013-09-26 | AAOI | 0.03216 | -13.7% | -0.4394% | 7.9% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.01892 | 23.1% | 0.4372% | -7.9% |  |
| 2022-12-30 | GRPN@2011-11-04 | GRPN | 0.03134 | 13.3% | 0.4182% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.66 | 1.18 |

## Trials

Trials in this window, every evaluation counted: **3,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
