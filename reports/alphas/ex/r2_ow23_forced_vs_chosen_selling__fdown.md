# r2_ow23_forced_vs_chosen_selling__fdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); FS only where the stock's quarter sector-relative return < 0 (variant c).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.03 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.21 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -380% / 17% / -30% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.18 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.32 | -0.18 |
| residual Sharpe after momentum and reversal | -0.03 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.19 |
| rank IC x 100 | 0.06 | -0.11 |
| IC t-stat | 0.51 | -0.91 |
| P&L t-stat, gross, unsmoothed | -1.02 | -0.56 |
| Sharpe, gross, best-net half-life | -0.24 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.41 |
| best-net half-life | 20 | 10 |
| style R² | 0.54 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.23 | **-0.03** | -0.34 | 0.04 | 0.48 |
| unsmoothed (h0) | -0.32 | -0.15 | -0.32 | 0.03 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.16 | -0.12 | 0.06 | -0.05 | 0.20 | -0.67 | -0.06 | -0.20 | -0.17 | 0.21 | 0.29 | 0.20 | 0.28 | -0.16 | 0.54 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.32 | -1.67% | 0.72% | 5.7% |
| 2 | -0.70 | -0.34 | -1.55% | 0.56% | 4.4% |
| 5 | -0.63 | -0.29 | -1.39% | 0.50% | 4.0% |
| 10 | -0.55 | -0.23 | -1.22% | 0.46% | 3.7% |
| 20 | -0.54 | -0.24 | -1.22% | 0.42% | 3.3% |
| 40 | -0.61 | -0.34 | -1.43% | 0.37% | 3.0% |
| 60 | -0.67 | -0.42 | -1.58% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.07 | 0.07 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.07 | 0.09 | 0.09 | 0.11 | 0.10 | 0.12 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | -0.18 | -0.58 | 0.00 | -0.55 | -0.31 | -0.68 |
| 2013 | -0.21 | 0.22 | -0.19 | 0.32 | -0.26 | 0.44 | 0.05 |
| 2014 | 0.49 | 0.41 | -0.04 | -0.00 | -0.58 | 0.30 | -0.12 |
| 2015 | 0.01 | -1.77 | -2.07 | -1.71 | -2.12 | -1.75 | -2.02 |
| 2016 | 0.05 | 0.03 | -0.26 | 0.03 | -0.37 | 0.22 | -0.05 |
| 2017 | 0.03 | 0.24 | -0.13 | 0.32 | -0.20 | 0.02 | -0.33 |
| 2018 | -0.35 | -1.41 | -1.74 | -1.52 | -1.98 | -1.51 | -1.82 |
| 2019 | 0.10 | 0.77 | 0.48 | 1.00 | 0.60 | 0.65 | 0.39 |
| 2020 | -0.31 | 0.35 | 0.10 | 0.03 | -0.32 | 0.42 | 0.18 |
| 2021 | 0.09 | -0.91 | -1.21 | -1.44 | -1.85 | -0.98 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.23

- Top 1% of name-days: -380% of the gross P&L (17% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.46% against -0.51%).
- Against the market: long side -0.53% a year (Sharpe -0.26), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 104%. Raw: long 7.34%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | -0.45% | -0.30 | 0.35 |
| mid | -28% | 0.14% | 0.10 | 0.36 |
| high | 40% | -0.20% | -0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.058% | -11.5% | 1340 |
| ZONA@2004-01-02 | RPRX | -0.058% | 11.4% | 674 |
| WLL@2004-01-02 | WLL | -0.056% | 11.0% | 2077 |
| STMP@2004-01-02 |  | 0.054% | -10.5% | 2475 |
| LCC@2005-09-27 | AAL | 0.042% | -8.2% | 2516 |
| ARWR@2004-09-03 | ARWR | -0.041% | 8.1% | 1429 |
| LPSN@2004-01-02 | LPSN | 0.040% | -7.9% | 2517 |
| W@2014-10-02 | W | 0.038% | -7.4% | 1574 |
| ZYNE@2015-08-05 | ZYNE | 0.037% | -7.3% | 632 |
| FRAN@2011-07-22 | FRAN | 0.037% | -7.3% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00187 | 193.5% | 0.3616% | -7.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00382 | 85.8% | 0.3279% | -6.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00291 | 109.7% | 0.3192% | -6.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00347 | 83.0% | 0.2879% | -5.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00250 | 96.0% | 0.2396% | -4.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00287 | -75.5% | -0.2164% | 4.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00291 | -72.0% | -0.2098% | 4.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00197 | 106.0% | 0.2090% | -4.1% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00335 | 59.8% | 0.2005% | -3.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00215 | 92.5% | 0.1989% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: -255% of the gross P&L (18% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.65% against -0.70%).
- Against the market: long side -0.69% a year (Sharpe -0.33), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 98%. Raw: long 7.18%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.50% | -0.35 | 0.34 |
| mid | -19% | 0.14% | 0.11 | 0.36 |
| high | 48% | -0.33% | -0.30 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.059% | 8.4% | 2077 |
| STMP@2004-01-02 |  | 0.055% | -7.9% | 2475 |
| ZONA@2004-01-02 | RPRX | -0.054% | 7.8% | 674 |
| GME@2004-01-02 | GME | -0.051% | 7.3% | 2285 |
| CWEI@2004-01-02 |  | 0.050% | -7.2% | 1340 |
| BOLD@2016-07-20 |  | 0.045% | -6.5% | 484 |
| YELL@2004-01-02 | YRCW | 0.044% | -6.3% | 1386 |
| LPSN@2004-01-02 | LPSN | 0.044% | -6.3% | 2517 |
| W@2014-10-02 | W | 0.040% | -5.7% | 1574 |
| PVG@2012-01-12 | PVG | 0.038% | -5.4% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00339 | 106.0% | 0.3597% | -5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00170 | 193.5% | 0.3295% | -4.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00334 | 92.5% | 0.3091% | -4.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00335 | 85.8% | 0.2873% | -4.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00332 | 83.0% | 0.2754% | -3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00259 | 96.0% | 0.2490% | -3.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00330 | -75.5% | -0.2489% | 3.6% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00346 | 67.1% | 0.2323% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2280% | -3.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00277 | 71.6% | 0.1981% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.04 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **23,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
