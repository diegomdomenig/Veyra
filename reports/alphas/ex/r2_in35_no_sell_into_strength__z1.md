# r2_in35_no_sell_into_strength__z1

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere (variant a: strength 1).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.33 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.10 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1451% / 27% / 369% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0159 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 1.4% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.21 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.25 | -0.41 |
| residual Sharpe after momentum and reversal | 0.33 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.19 |
| rank IC x 100 | 0.88 | 0.12 |
| IC t-stat | 1.31 | 0.26 |
| P&L t-stat, gross, unsmoothed | -0.70 | -1.35 |
| Sharpe, gross, best-net half-life | 0.08 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.27 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.09 | **0.33** | 0.04 | -0.13 | 0.14 |
| unsmoothed (h0) | -0.25 | 0.06 | 0.00 | -0.12 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.30 | -0.06 | 0.12 | -0.07 | -0.25 | 0.08 | 0.38 | 0.01 | 0.09 | -0.03 | -0.14 | -0.13 | -0.13 | -0.05 | 0.27 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.25 | -0.78% | 0.47% | 3.7% |
| 2 | -0.35 | -0.10 | -0.41% | 0.26% | 2.1% |
| 5 | -0.27 | -0.05 | -0.32% | 0.22% | 1.8% |
| 10 | -0.11 | 0.07 | -0.14% | 0.20% | 1.5% |
| 20 | -0.10 | 0.08 | -0.13% | 0.18% | 1.4% |
| 40 | -0.12 | 0.09 | -0.16% | 0.20% | 1.6% |
| 60 | -0.14 | 0.08 | -0.20% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.98 | 1.12 | 1.24 | 0.94 | 0.82 | 0.38 | 0.57 | 0.63 | 0.49 | 0.48 | -0.00 | 0.19 | -0.46 | -0.70 | -0.12 | -0.01 | 0.01 | -0.63 | -0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.53 | -0.55 | -0.91 | -0.63 | -1.15 | -0.45 | -0.71 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 2.50 | 0.96 | 0.73 | 0.60 | -0.05 | 0.92 | 0.70 |
| 2015 | -0.44 | 0.15 | -0.20 | 0.59 | -0.54 | 0.06 | -0.31 |
| 2016 | 2.16 | 0.47 | 0.15 | -1.21 | -2.04 | 0.37 | 0.11 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -1.13 | -0.09 | -0.46 | 0.75 | -0.04 | 0.01 | -0.37 |
| 2019 | 12.66 | -1.58 | -1.91 | -1.41 | -1.58 | -1.42 | -1.65 |
| 2020 | 1.02 | 0.12 | -0.05 | -1.05 | -1.36 | -0.01 | -0.16 |
| 2021 | -2.59 | 0.76 | 0.63 | 0.59 | 0.15 | 0.76 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.09

- Top 1% of name-days: 1451% of the gross P&L (27% of the absolute contributions); top 10 names: 369%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.13% against 0.12%).
- Against the market: long side -0.27% a year (Sharpe -0.16), short side 0.43% (Sharpe 0.39; positive = its names lagged the market); long share -165%. Raw: long 4.12%, short -4.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 268% | 0.31% | 0.47 | 0.08 |
| mid | -223% | -0.26% | -0.37 | 0.09 |
| high | 55% | 0.06% | 0.08 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDOT@2010-07-22 | GDOT | 0.112% | 95.7% | 788 |
| ALEX@2004-01-02 | MATX | 0.083% | 71.1% | 788 |
| ACTG@2004-01-02 | ACTG | -0.066% | -56.3% | 381 |
| HPY@2005-08-11 |  | 0.062% | 52.5% | 463 |
| PXD@2004-01-02 | PXD | 0.061% | 52.4% | 788 |
| IEX@2004-01-02 | IEX | 0.061% | 52.0% | 788 |
| VICR@2004-01-02 | VICR | 0.060% | 51.5% | 268 |
| GLW@2004-01-02 | GLW | 0.056% | 47.6% | 788 |
| FLWS@2004-01-02 | FLWS | 0.052% | 44.5% | 152 |
| STRA@2004-01-02 | STRA | -0.049% | -41.6% | 788 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.02051 | 32.8% | 0.6730% | 57.5% |  |
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01169 | 33.4% | 0.3901% | 33.3% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01913 | 19.3% | 0.3690% | 31.5% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.02123 | 16.5% | 0.3499% | 29.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00268 | 124.5% | -0.3333% | -28.5% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01025 | -29.7% | -0.3047% | -26.0% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.01766 | -17.1% | -0.3024% | -25.8% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01649 | -17.2% | -0.2838% | -24.2% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01722 | -16.4% | -0.2825% | -24.1% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.01779 | -15.5% | -0.2758% | -23.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -343% of the gross P&L (36% of the absolute contributions); top 10 names: -86%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.27% against -0.28%).
- Against the market: long side -0.52% a year (Sharpe -0.36), short side 0.26% (Sharpe 0.31; positive = its names lagged the market); long share 201%. Raw: long 1.87%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | -0.03% | -0.05 | 0.03 |
| mid | 51% | -0.14% | -0.24 | 0.03 |
| high | 39% | -0.11% | -0.15 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDOT@2010-07-22 | GDOT | 0.086% | -30.7% | 244 |
| EGN@2004-01-02 |  | -0.065% | 23.1% | 166 |
| OSK@2004-01-02 | OSK | 0.062% | -22.1% | 244 |
| ALEX@2004-01-02 | MATX | 0.058% | -20.8% | 244 |
| COLM@2004-01-02 | COLM | 0.054% | -19.0% | 244 |
| HTWR@2009-02-25 | HTWR | -0.053% | 19.0% | 153 |
| CATY@2004-01-02 | CATY | 0.052% | -18.5% | 244 |
| UMBF@2004-01-02 | UMBF | 0.050% | -17.8% | 244 |
| CD@2004-01-02 | CAR | -0.049% | 17.3% | 244 |
| STRA@2004-01-02 | STRA | 0.047% | -16.8% | 244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.02051 | 32.8% | 0.6730% | -24.0% |  |
| 2015-09-02 | HTWR@2009-02-25 | HTWR | 0.02181 | -20.8% | -0.4530% | 16.1% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01913 | 19.3% | 0.3690% | -13.1% |  |
| 2020-03-13 | PXD@2004-01-02 | PXD | 0.02123 | 16.5% | 0.3499% | -12.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00256 | 124.5% | -0.3190% | 11.4% |  |
| 2020-03-16 | ALGT@2006-12-08 | ALGT | 0.01324 | -22.3% | -0.2956% | 10.5% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00965 | -29.7% | -0.2869% | 10.2% |  |
| 2020-03-17 | SCL@2004-01-02 | SCL | 0.01298 | 20.5% | 0.2666% | -9.5% |  |
| 2020-03-18 | PETD@2004-01-02 | PDCE | 0.01032 | -25.1% | -0.2592% | 9.2% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.01513 | -17.1% | -0.2592% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 1.11 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **73,383**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
