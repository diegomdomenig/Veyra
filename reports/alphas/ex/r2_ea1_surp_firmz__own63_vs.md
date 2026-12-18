# r2_ea1_surp_firmz__own63_vs

EA1 on releases with their own scale (at least 4 previous surprises), held 63 sessions, inverse-volatility sizing: the three levers that helped together.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 12% / -21% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 5.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.27 |
| residual Sharpe after momentum and reversal | 0.51 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.45 |
| rank IC x 100 | 0.36 | 0.49 |
| IC t-stat | 5.03 | 4.99 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.77 |
| Sharpe, gross, best-net half-life | 0.55 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.51** | 0.12 | -0.03 | 0.19 |
| unsmoothed (h0) | 0.36 | 0.31 | 0.07 | -0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.15 | 0.04 | -0.00 | -0.08 | 0.35 | 0.08 | 0.10 | 0.17 | -0.18 | -0.17 | 0.04 | -0.07 | 0.12 | 0.23 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.36 | -0.57% | 0.72% | 5.8% |
| 2 | -0.49 | 0.22 | -0.51% | 0.52% | 4.2% |
| 5 | -0.46 | 0.17 | -0.49% | 0.46% | 3.7% |
| 10 | -0.36 | 0.21 | -0.40% | 0.42% | 3.4% |
| 20 | -0.19 | 0.33 | -0.22% | 0.39% | 3.1% |
| 40 | 0.01 | 0.48 | 0.02% | 0.35% | 2.8% |
| 60 | 0.11 | 0.55 | 0.14% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.34 | 0.32 | 0.30 | 0.32 | 0.30 | 0.29 | 0.28 | 0.28 | 0.30 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.32 | 0.32 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.05 | -0.89 | -1.26 | 0.17 | -0.65 | -0.89 | -1.26 |
| 2014 | 0.22 | 1.07 | 0.41 | -0.41 | -1.70 | 1.07 | 0.41 |
| 2015 | 0.79 | 1.94 | 1.46 | 2.78 | 1.70 | 1.94 | 1.46 |
| 2016 | 0.26 | -0.87 | -1.36 | -0.73 | -1.87 | -0.87 | -1.36 |
| 2017 | 0.67 | 1.29 | 0.77 | 1.47 | 0.33 | 1.29 | 0.77 |
| 2018 | 0.29 | 1.06 | 0.51 | 0.13 | -0.96 | 1.06 | 0.51 |
| 2019 | -0.40 | -1.20 | -1.78 | -2.11 | -3.18 | -1.20 | -1.78 |
| 2020 | 0.18 | -0.05 | -0.47 | -0.96 | -1.74 | -0.05 | -0.47 |
| 2021 | 1.07 | 2.77 | 2.41 | 2.84 | 2.07 | 2.77 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -82% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.68% against 0.69%).
- Against the market: long side 0.84% a year (Sharpe 0.60), short side -0.16% (Sharpe -0.14; positive = its names lagged the market); long share 125%. Raw: long 7.12%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.38% | 0.56 | 0.26 |
| mid | 46% | 0.32% | 0.40 | 0.28 |
| high | -1% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.100% | -14.6% | 2159 |
| ESL@2004-01-02 |  | -0.058% | -8.4% | 1464 |
| SJM@2004-01-02 | SJM | 0.052% | 7.6% | 2159 |
| ATU@2004-01-02 | EPAC | -0.044% | -6.5% | 2150 |
| CMN@2004-01-02 |  | -0.043% | -6.3% | 2032 |
| THO@2004-01-02 | THO | 0.040% | 5.8% | 2156 |
| STMP@2004-01-02 |  | 0.038% | 5.5% | 2078 |
| MW@2004-01-02 | TLRD | 0.029% | 4.3% | 1585 |
| TSLA@2010-06-29 | TSLA | -0.029% | -4.3% | 2115 |
| PKE@2004-01-02 | PKE | -0.029% | -4.3% | 67 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.05761 | -8.6% | -0.4935% | -7.2% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.03589 | -11.2% | 0.4019% | 5.9% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.05317 | 5.7% | 0.3027% | 4.4% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09756 | 3.1% | 0.2985% | 4.4% |  |
| 2013-06-24 | VRNT@2004-01-02 | VRNT | -0.09273 | -3.2% | 0.2927% | 4.3% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.08125 | -3.5% | -0.2812% | -4.1% |  |
| 2013-06-21 | CMN@2004-01-02 | CMN | -0.06802 | 4.1% | -0.2756% | -4.0% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.04875 | 5.6% | 0.2729% | 4.0% |  |
| 2013-06-21 | VRNT@2004-01-02 | VRNT | -0.09793 | 2.7% | -0.2655% | -3.9% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.14673 | -1.8% | 0.2594% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -140% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.38% against 0.37%).
- Against the market: long side 0.69% a year (Sharpe 0.50), short side -0.33% (Sharpe -0.27; positive = its names lagged the market); long share 195%. Raw: long 6.98%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.06% | 0.10 | 0.26 |
| mid | 40% | 0.15% | 0.23 | 0.28 |
| high | 44% | 0.16% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.058% | -15.8% | 2125 |
| ESL@2004-01-02 |  | -0.048% | -13.1% | 1301 |
| SJM@2004-01-02 | SJM | 0.045% | 12.2% | 2068 |
| PKE@2004-01-02 | PKE | -0.043% | -11.7% | 64 |
| ATU@2004-01-02 | EPAC | -0.042% | -11.4% | 1773 |
| JOYG@2004-01-02 |  | -0.036% | -9.6% | 932 |
| THO@2004-01-02 | THO | 0.031% | 8.4% | 2011 |
| BOBE@2004-01-02 |  | 0.027% | 7.2% | 1085 |
| FNSR@2004-01-02 |  | 0.026% | 7.0% | 1536 |
| MLHR@2004-01-02 | MLKN | 0.025% | 6.6% | 2018 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.04038 | -11.2% | 0.4521% | 12.2% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.05030 | -8.6% | -0.4308% | -11.6% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06419 | 5.7% | 0.3654% | 9.9% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.09756 | 3.1% | 0.2985% | 8.0% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | 0.04875 | 5.6% | 0.2729% | 7.4% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.07372 | -3.5% | -0.2551% | -6.9% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.13553 | -1.8% | 0.2396% | 6.5% |  |
| 2013-06-20 | JOYG@2004-01-02 | JOY | 0.06298 | -3.5% | -0.2188% | -5.9% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.08193 | 2.6% | 0.2137% | 5.8% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.06517 | 3.2% | 0.2088% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.32 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **13,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
