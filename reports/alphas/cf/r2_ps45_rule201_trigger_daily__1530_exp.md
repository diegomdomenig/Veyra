# r2_ps45_rule201_trigger_daily__1530_exp

After-expiry leg alone: -1 if day t-1 triggered (full session) and day t has not re-triggered by 15:30, so the position earns the first unrestricted day: catalogue variant.

Family PS, catalogue idea PS45; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.42 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.37 / 1.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 25% / 89% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0050 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.09 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 5.45% |
| daily turnover | 8.4% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.75% / 7.51% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 0.75 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 0.75 |
| residual Sharpe after momentum and reversal | 1.42 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.20 |
| rank IC x 100 | -0.39 | -0.26 |
| IC t-stat | -0.48 | -0.57 |
| P&L t-stat, gross, unsmoothed | 1.60 | 0.98 |
| Sharpe, gross, best-net half-life | 1.35 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.09 | 0.62 |
| best-net half-life | 40 | 40 |
| style R² | 0.53 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.35 | **1.42** | 0.34 | -0.21 | 0.16 |
| unsmoothed (h0) | 1.29 | 1.32 | 0.01 | -0.28 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.38 | -0.50 | -0.38 | -0.06 | 0.02 | -0.45 | 0.35 | 0.13 | -0.11 | 0.35 | 0.01 | 0.14 | 0.52 | 0.19 | -0.11 | 0.53 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 1.29 | -3.08% | 16.46% | 130.7% |
| 2 | 0.31 | 1.29 | 1.60% | 4.90% | 38.9% |
| 5 | 0.59 | 1.22 | 2.69% | 2.65% | 21.0% |
| 10 | 0.81 | 1.26 | 3.62% | 1.76% | 14.0% |
| 20 | 0.97 | 1.30 | 4.52% | 1.30% | 10.3% |
| 40 | 1.09 | 1.35 | 5.45% | 1.06% | 8.4% |
| 60 | 0.98 | 1.22 | 5.08% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.98 | -0.81 | -0.69 | -1.19 | -1.10 | -1.64 | -1.98 | -0.99 | -1.34 | -0.72 | -1.06 | -0.92 | -0.33 | -0.12 | -1.13 | -0.83 | -1.71 | -1.65 | -0.96 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.79 | 1.69 | 1.42 | 2.91 | 1.04 | 1.69 | 1.42 |
| 2023 | 0.01 | 1.00 | 0.74 | 0.05 | -1.34 | 1.00 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.35

- Top 1% of name-days: 29% of the gross P&L (25% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 6.70% against 6.76%).
- Against the market: long side -0.75% a year (Sharpe -0.28), short side 7.51% (Sharpe 1.19; positive = its names lagged the market); long share -11%. Raw: long 0.13%, short 6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 2.36% | 1.14 | 0.33 |
| mid | 51% | 3.44% | 1.63 | 0.35 |
| high | 14% | 0.97% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 1.868% | 27.6% | 20 |
| NAKD@2015-12-18 | CENN | 0.707% | 10.5% | 18 |
| SI@2019-11-07 | SI | 0.700% | 10.4% | 314 |
| VIH@2020-11-19 | BKKT | 0.542% | 8.0% | 64 |
| NVAX@2004-01-02 | NVAX | 0.484% | 7.2% | 501 |
| IPOB@2020-06-18 | OPEN | 0.417% | 6.2% | 147 |
| XPDI@2021-04-08 | CORZ | 0.382% | 5.7% | 21 |
| CUTR@2004-03-31 | CUTR | 0.310% | 4.6% | 461 |
| AAOI@2013-09-26 | AAOI | 0.300% | 4.4% | 82 |
| UPST@2020-12-16 | UPST | 0.300% | 4.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.01866 | -44.3% | 0.8269% | 6.2% |  |
| 2023-09-05 | PSAC@2020-09-02 | FFIE | -0.05964 | -13.8% | 0.8250% | 6.1% |  |
| 2023-08-04 | IPOB@2020-06-18 | OPEN | -0.03047 | -26.3% | 0.8021% | 6.0% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.02044 | 32.0% | -0.6533% | -4.9% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.03311 | -18.5% | 0.6135% | 4.6% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.01158 | 50.6% | -0.5862% | -4.4% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.02274 | -23.7% | 0.5394% | 4.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00920 | -57.7% | 0.5308% | 4.0% |  |
| 2023-09-25 | PSAC@2020-09-02 | FFIE | -0.02097 | -24.2% | 0.5083% | 3.8% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00901 | 56.0% | -0.5045% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.29

- Top 1% of name-days: 84% of the gross P&L (52% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 1.96 (return a year 16.43% against 13.61%).
- Against the market: long side 2.35% a year (Sharpe 0.48), short side 11.27% (Sharpe 0.92; positive = its names lagged the market); long share 17%. Raw: long 5.82%, short 7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 6.42% | 1.17 | 0.32 |
| mid | 20% | 2.79% | 0.35 | 0.31 |
| high | 32% | 4.41% | 0.78 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -5.296% | -38.9% | 394 |
| GME@2004-01-02 | GME | -2.939% | -21.6% | 447 |
| MSTR@2004-01-02 | MSTR | -1.499% | -11.0% | 449 |
| NVAX@2004-01-02 | NVAX | 1.360% | 10.0% | 446 |
| APLS@2017-11-09 | APLS | 1.205% | 8.9% | 449 |
| FRC@2010-12-09 |  | 1.115% | 8.2% | 293 |
| EVA@2015-04-29 | EVA | 1.052% | 7.7% | 340 |
| AMC@2013-12-18 | AMC | 1.040% | 7.6% | 379 |
| CABA@2019-10-25 | CABA | -0.919% | -6.8% | 30 |
| GH@2018-10-04 | GH | 0.834% | 6.1% | 449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.04460 | 198.9% | -8.8705% | -32.8% |  |
| 2022-03-22 | GME@2004-01-02 | GME | -0.10377 | 30.7% | -3.1879% | -11.8% |  |
| 2022-09-07 | RETA@2016-05-26 | RETA | -0.09719 | 21.1% | -2.0473% | -7.6% |  |
| 2023-11-30 | CABA@2019-10-25 | CABA | -0.11963 | 15.6% | -1.8703% | -6.9% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.03045 | 57.7% | -1.7557% | -6.5% |  |
| 2022-03-28 | GME@2004-01-02 | GME | -0.06716 | 24.8% | -1.6636% | -6.1% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | -0.03944 | -42.0% | 1.6548% | 6.1% |  |
| 2022-12-16 | GH@2018-10-04 | GH | -0.05486 | -27.1% | 1.4892% | 5.5% |  |
| 2023-07-20 | APLS@2017-11-09 | APLS | -0.09552 | -15.4% | 1.4745% | 5.4% |  |
| 2023-07-19 | FYBR@2021-05-04 | FYBR | -0.05377 | 26.3% | -1.4132% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.09 | -0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **3,634**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
