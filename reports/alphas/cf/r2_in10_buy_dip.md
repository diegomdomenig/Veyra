# r2_in10_buy_dip

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, linearly decayed over 20 sessions (catalogue).

Family IN, catalogue idea IN10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.68** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.82 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.74 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 27% / -156% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0166 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 1.96% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.19 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.35 | -0.30 |
| residual Sharpe after momentum and reversal | 0.82 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.21 |
| rank IC x 100 | 1.09 | -0.16 |
| IC t-stat | 1.16 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.55 |
| Sharpe, gross, best-net half-life | 0.68 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.04 |
| best-net half-life | 40 | 20 |
| style R² | 0.39 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.68 | **0.82** | -0.22 | 0.04 | 0.16 |
| unsmoothed (h0) | -0.35 | -0.34 | -0.07 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.09 | -0.30 | -0.08 | 0.01 | 0.10 | -0.37 | -0.09 | -0.20 | -0.04 | 0.22 | 0.35 | 0.18 | 0.35 | -0.16 | 0.39 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.35 | -1.77% | 0.88% | 7.0% |
| 2 | -0.92 | -0.57 | -2.22% | 0.75% | 6.0% |
| 5 | -0.99 | -0.67 | -2.57% | 0.72% | 5.7% |
| 10 | -0.42 | -0.12 | -1.25% | 0.75% | 6.0% |
| 20 | 0.33 | 0.60 | 1.12% | 0.66% | 5.2% |
| 40 | 0.45 | 0.68 | 1.33% | 0.44% | 3.5% |
| 60 | 0.44 | 0.67 | 1.27% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.47 | 0.64 | 0.43 | 0.38 | 0.76 | 0.56 | 0.24 | 0.53 | 0.97 | 1.38 | 1.56 | 1.56 | 1.58 | 1.03 | 1.17 | 0.89 | 0.89 | 0.76 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 2.24 | 0.80 | 0.59 | -0.82 | -1.25 | 0.80 | 0.59 |
| 2023 | -0.23 | 0.53 | 0.27 | 0.12 | -0.27 | 0.53 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.68

- Top 1% of name-days: 28% of the gross P&L (27% of the absolute contributions); top 10 names: -156%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.14% against 2.01%).
- Against the market: long side 0.07% a year (Sharpe 0.02), short side 1.96% (Sharpe 0.71; positive = its names lagged the market); long share 3%. Raw: long 0.96%, short 1.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.12% | 0.07 | 0.37 |
| mid | 24% | 0.48% | 0.30 | 0.34 |
| high | 71% | 1.42% | 0.72 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRHC@2016-09-29 | TRHC | -0.715% | -35.5% | 83 |
| HYFM@2020-12-10 | HYFM | -0.491% | -24.3% | 125 |
| TWLO@2016-06-23 | TWLO | -0.422% | -20.9% | 501 |
| EHTH@2006-10-13 | EHTH | -0.420% | -20.8% | 189 |
| MNDL@2013-06-12 | APPS | -0.370% | -18.4% | 461 |
| TALO@2018-05-10 | TALO | 0.335% | 16.6% | 501 |
| GAN@2020-05-05 | GAN | -0.276% | -13.7% | 63 |
| PYPL@2015-07-20 | PYPL | -0.273% | -13.5% | 501 |
| NVRO@2014-11-06 | NVRO | -0.253% | -12.5% | 501 |
| COMM@2013-10-25 | COMM | -0.251% | -12.5% | 353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00772 | 50.7% | 0.3911% | 9.8% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.00829 | -42.9% | -0.3557% | -8.9% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00809 | 37.5% | 0.3035% | 7.6% |  |
| 2022-01-24 | NVRO@2014-11-06 | NVRO | 0.01736 | -16.7% | -0.2904% | -7.2% |  |
| 2022-07-26 | COIN@2021-04-14 | COIN | 0.01281 | -21.1% | -0.2701% | -6.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00391 | 68.4% | 0.2674% | 6.7% |  |
| 2022-02-24 | TRHC@2016-09-29 | TRHC | 0.01138 | -23.1% | -0.2624% | -6.6% |  |
| 2022-03-02 | JWN@2004-01-02 | JWN | 0.00692 | 37.8% | 0.2617% | 6.5% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00458 | 56.0% | 0.2565% | 6.4% |  |
| 2022-08-03 | COIN@2021-04-14 | COIN | 0.01261 | 20.2% | 0.2547% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: -263% of the gross P&L (42% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.63% against -0.80%).
- Against the market: long side -0.52% a year (Sharpe -0.17), short side -0.28% (Sharpe -0.17; positive = its names lagged the market); long share 65%. Raw: long 3.32%, short -4.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -160% | 1.28% | 0.86 | 0.12 |
| mid | 90% | -0.73% | -0.60 | 0.11 |
| high | 169% | -1.36% | -0.83 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOE@2020-11-30 | SOFI | 0.650% | -81.0% | 162 |
| IHRT@2019-07-18 | IHRT | -0.385% | 47.9% | 100 |
| CVNA@2017-04-28 | CVNA | -0.384% | 47.8% | 167 |
| NSTG@2013-06-26 | NSTG | -0.316% | 39.4% | 134 |
| BLI@2004-01-02 | BIG | 0.292% | -36.3% | 142 |
| SCSS@2004-01-02 | SNBR | 0.275% | -34.2% | 167 |
| ZNTL@2020-04-03 | ZNTL | 0.254% | -31.6% | 167 |
| MARA@2014-07-28 | MARA | -0.240% | 29.9% | 167 |
| GCO@2004-01-02 | GCO | 0.237% | -29.5% | 167 |
| FARO@2004-01-02 | FARO | 0.230% | -28.6% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.01766 | -42.9% | -0.7582% | 47.5% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.01885 | 29.5% | 0.5561% | -34.8% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.01537 | 31.6% | 0.4861% | -30.4% |  |
| 2022-06-13 | MSTR@2004-01-02 | MSTR | 0.01561 | -25.2% | -0.3932% | 24.6% |  |
| 2023-12-13 | ZNTL@2020-04-03 | ZNTL | 0.02058 | 18.3% | 0.3773% | -23.6% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.01409 | 23.1% | 0.3256% | -20.4% |  |
| 2022-12-05 | LBIO@2015-02-26 | IOVA | 0.01776 | 17.4% | 0.3091% | -19.3% |  |
| 2023-12-13 | SCSS@2004-01-02 | SNBR | 0.01843 | 16.0% | 0.2948% | -18.5% |  |
| 2023-08-29 | GSHD@2018-04-27 | GSHD | 0.01779 | 15.2% | 0.2696% | -16.9% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | 0.01002 | 26.8% | 0.2684% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.64 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **3,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
