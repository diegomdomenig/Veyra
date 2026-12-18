# r2_in25_sell_abnormal_breadth__ctrl_dxsil

IN25 control: the old dx_insider_silence (routine sellers of a calendar month in each of the 3 previous years who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due), summed over the last 60 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.72 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.71 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 247% / 22% / 36% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -1.02 |
| IC t-stat (Newey-West, 10 lags) | -3.52 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0049 / -2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.54 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.40 |
| residual Sharpe after momentum and reversal | 0.72 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.57 |
| rank IC x 100 | -0.54 | -0.24 |
| IC t-stat | -3.52 | -1.75 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.32 |
| Sharpe, gross, best-net half-life | 0.70 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.22 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.70 | **0.72** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.55 | 0.53 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | -0.03 | 0.05 | 0.03 | 0.03 | -0.06 | 0.04 | 0.18 | -0.04 | -0.22 | -0.17 | -0.10 | -0.17 | 0.13 | 0.14 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.55 | -0.06% | 0.69% | 5.5% |
| 2 | 0.18 | 0.66 | 0.29% | 0.52% | 4.1% |
| 5 | 0.27 | 0.70 | 0.42% | 0.43% | 3.4% |
| 10 | 0.26 | 0.67 | 0.40% | 0.39% | 3.1% |
| 20 | 0.18 | 0.57 | 0.27% | 0.34% | 2.7% |
| 40 | 0.08 | 0.45 | 0.11% | 0.30% | 2.4% |
| 60 | 0.05 | 0.42 | 0.07% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.56 | -0.56 | -0.57 | -0.56 | -0.57 | -0.56 | -0.53 | -0.51 | -0.52 | -0.52 | -0.51 | -0.51 | -0.50 | -0.47 | -0.48 | -0.50 | -0.50 | -0.49 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.18 | 0.77 | 0.84 | 0.25 | 1.18 | 0.77 |
| 2013 | -0.34 | 0.34 | -0.12 | 0.43 | -0.18 | 0.34 | -0.12 |
| 2014 | -0.56 | 1.75 | 1.25 | 1.68 | 0.99 | 1.75 | 1.25 |
| 2015 | -0.59 | 3.30 | 2.81 | 3.16 | 2.48 | 3.30 | 2.81 |
| 2016 | 0.01 | -0.75 | -1.23 | -0.73 | -1.37 | -0.75 | -1.23 |
| 2017 | -0.85 | -0.11 | -0.64 | -0.55 | -1.25 | -0.11 | -0.64 |
| 2018 | -1.06 | 2.05 | 1.60 | 1.71 | 1.10 | 2.05 | 1.60 |
| 2019 | -0.90 | -0.01 | -0.44 | -0.19 | -0.73 | -0.01 | -0.44 |
| 2020 | -1.02 | 0.42 | 0.07 | 0.35 | -0.12 | 0.42 | 0.07 |
| 2021 | -0.12 | -0.61 | -1.00 | -0.73 | -1.22 | -0.61 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.70

- Top 1% of name-days: 247% of the gross P&L (22% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.08% against 1.10%).
- Against the market: long side 1.45% a year (Sharpe 0.72), short side -0.33% (Sharpe -0.25; positive = its names lagged the market); long share 130%. Raw: long 9.31%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.27% | -0.28 | 0.25 |
| mid | 53% | 0.58% | 0.64 | 0.31 |
| high | 72% | 0.79% | 0.76 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.102% | -9.2% | 2517 |
| CRM@2004-06-23 | CRM | 0.085% | 7.7% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.081% | 7.3% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.075% | 6.8% | 2517 |
| SPR@2006-11-21 | SPR | 0.070% | 6.4% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.064% | 5.8% | 2517 |
| NRG@2004-03-25 | NRG | -0.061% | -5.5% | 2517 |
| KLAC@2004-01-02 | KLAC | 0.061% | 5.5% | 2517 |
| COI@2004-01-02 | CCOI | 0.060% | 5.4% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.060% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00379 | 130.4% | 0.4947% | 4.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00452 | 83.9% | 0.3793% | 3.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00441 | 84.4% | 0.3716% | 3.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00392 | 92.5% | -0.3622% | -3.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00597 | 43.1% | -0.2573% | -2.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00549 | 46.3% | 0.2544% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00252 | 92.8% | 0.2333% | 2.1% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00440 | 50.6% | -0.2224% | -2.0% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | 0.00409 | -52.3% | -0.2140% | -1.9% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00488 | 43.1% | 0.2104% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 287% of the gross P&L (23% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.90% against 0.88%).
- Against the market: long side 1.25% a year (Sharpe 0.60), short side -0.37% (Sharpe -0.27; positive = its names lagged the market); long share 141%. Raw: long 9.13%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.41% | -0.42 | 0.25 |
| mid | 54% | 0.47% | 0.51 | 0.31 |
| high | 93% | 0.82% | 0.77 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.103% | -11.7% | 2517 |
| CRM@2004-06-23 | CRM | 0.080% | 9.1% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.079% | 9.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.079% | 8.9% | 2517 |
| SPR@2006-11-21 | SPR | 0.076% | 8.6% | 2517 |
| COI@2004-01-02 | CCOI | 0.066% | 7.5% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.065% | 7.3% | 2517 |
| JBLU@2004-01-02 | JBLU | 0.061% | 6.9% | 2434 |
| NRG@2004-03-25 | NRG | -0.060% | -6.8% | 2517 |
| BMRN@2004-01-02 | BMRN | 0.059% | 6.7% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00565 | 92.5% | -0.5226% | -5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00375 | 130.4% | 0.4891% | 5.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00426 | 84.4% | 0.3595% | 4.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00789 | 43.1% | -0.3399% | -3.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00383 | 83.9% | 0.3209% | 3.7% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00431 | 57.8% | 0.2493% | 2.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00530 | 46.3% | 0.2454% | 2.8% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | 0.00416 | 58.6% | 0.2439% | 2.8% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | 0.00454 | -52.3% | -0.2371% | -2.7% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.00752 | 31.2% | 0.2342% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.52 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **53,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
