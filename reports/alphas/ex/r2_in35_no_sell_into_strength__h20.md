# r2_in35_no_sell_into_strength__h20

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; event form: +1 from the first session all hold for H sessions, ending at the first sale known after it; 0 elsewhere; H = 20 (variant d).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.37 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1670% / 30% / 228% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0187 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 1.3% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 0.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.23 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.11 | -0.34 |
| residual Sharpe after momentum and reversal | 0.37 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.20 |
| rank IC x 100 | 0.76 | 0.32 |
| IC t-stat | 1.31 | 0.83 |
| P&L t-stat, gross, unsmoothed | -0.35 | -1.24 |
| Sharpe, gross, best-net half-life | 0.08 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.08 | **0.37** | 0.01 | -0.12 | 0.13 |
| unsmoothed (h0) | -0.11 | 0.21 | -0.00 | -0.13 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.26 | -0.07 | 0.12 | -0.08 | -0.22 | 0.04 | 0.39 | -0.02 | 0.07 | -0.02 | -0.13 | -0.10 | -0.10 | -0.04 | 0.24 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.11 | -0.50% | 0.34% | 2.7% |
| 2 | -0.35 | -0.13 | -0.42% | 0.23% | 1.8% |
| 5 | -0.37 | -0.18 | -0.46% | 0.20% | 1.6% |
| 10 | -0.26 | -0.09 | -0.32% | 0.17% | 1.3% |
| 20 | -0.10 | 0.08 | -0.12% | 0.17% | 1.3% |
| 40 | -0.22 | -0.02 | -0.31% | 0.19% | 1.5% |
| 60 | -0.20 | 0.02 | -0.29% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.37 | 0.64 | 0.82 | 0.83 | 0.62 | 0.60 | 0.51 | 0.17 | 0.22 | -0.16 | -0.27 | 0.19 | 0.18 | 0.22 | 0.40 | 0.00 | -0.14 | -0.35 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | -0.04 | -0.33 | 0.19 | -0.32 | -0.04 | -0.33 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 3.04 | -0.01 | -0.25 | 0.01 | -0.34 | -0.01 | -0.25 |
| 2015 | -0.27 | 1.04 | 0.70 | 0.79 | -0.10 | 1.04 | 0.70 |
| 2016 | 1.64 | 0.63 | 0.34 | -0.79 | -1.63 | 0.63 | 0.34 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.43 | -0.32 | -0.54 | 0.65 | 0.25 | -0.32 | -0.54 |
| 2019 | 3.06 | -1.82 | -2.03 | -1.86 | -2.03 | -1.82 | -2.03 |
| 2020 | 1.50 | 0.05 | -0.11 | -0.43 | -0.66 | 0.05 | -0.11 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.08

- Top 1% of name-days: 1670% of the gross P&L (30% of the absolute contributions); top 10 names: 228%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.13% against 0.10%).
- Against the market: long side -0.39% a year (Sharpe -0.25), short side 0.52% (Sharpe 0.52; positive = its names lagged the market); long share -308%. Raw: long 3.05%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 191% | 0.19% | 0.28 | 0.06 |
| mid | -224% | -0.22% | -0.32 | 0.06 |
| high | 133% | 0.13% | 0.17 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWX@2004-01-02 | TWX | 0.078% | 79.3% | 376 |
| STRA@2004-01-02 | STRA | -0.069% | -70.2% | 568 |
| LL@2007-11-09 | LL | 0.069% | 69.3% | 468 |
| RI@2004-01-02 | RT | -0.061% | -61.6% | 366 |
| VICR@2004-01-02 | VICR | 0.058% | 58.2% | 192 |
| CACC@2004-01-02 | CACC | 0.056% | 56.8% | 502 |
| HOMB@2006-06-23 | HOMB | 0.054% | 54.2% | 568 |
| ACTG@2004-01-02 | ACTG | -0.051% | -51.2% | 284 |
| HPY@2005-08-11 |  | 0.047% | 47.4% | 366 |
| AOS@2004-01-02 | AOS | 0.046% | 46.4% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01542 | -29.7% | -0.4582% | -46.4% |  |
| 2012-07-25 | LL@2007-11-09 | LL | 0.01439 | 26.8% | 0.3857% | 39.0% |  |
| 2014-07-16 | TWX@2004-01-02 | TWX | 0.02113 | 17.1% | 0.3606% | 36.5% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02030 | -17.1% | -0.3477% | -35.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00277 | 124.5% | -0.3447% | -34.9% |  |
| 2014-12-17 | RI@2004-01-02 | RT | 0.02019 | -16.4% | -0.3308% | -33.5% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01908 | -17.2% | -0.3283% | -33.2% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01994 | -16.4% | -0.3270% | -33.1% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.02053 | -15.5% | -0.3183% | -32.2% |  |
| 2015-03-27 | ROLL@2005-08-10 | ROLL | 0.01390 | 21.2% | 0.2941% | 29.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -547% of the gross P&L (36% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.12% against -0.14%).
- Against the market: long side -0.74% a year (Sharpe -0.49), short side 0.60% (Sharpe 0.69; positive = its names lagged the market); long share 517%. Raw: long 1.41%, short -1.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.02% | -0.03 | 0.03 |
| mid | 82% | -0.11% | -0.16 | 0.03 |
| high | 5% | -0.01% | -0.01 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.063% | -46.6% | 209 |
| CACC@2004-01-02 | CACC | 0.053% | -39.3% | 244 |
| DK@2006-05-04 | DK | -0.045% | 33.1% | 269 |
| FITB@2004-01-02 | FITB | -0.044% | 32.7% | 269 |
| FANG@2012-10-12 | FANG | -0.044% | 32.5% | 244 |
| AOS@2004-01-02 | AOS | 0.041% | -30.3% | 269 |
| VICR@2004-01-02 | VICR | 0.038% | -27.8% | 112 |
| SKX@2004-01-02 | SKX | -0.037% | 26.9% | 269 |
| CD@2004-01-02 | CAR | -0.037% | 26.9% | 269 |
| GGG@2004-01-02 | GGG | 0.036% | -26.3% | 269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-25 | LL@2007-11-09 | LL | 0.01881 | 26.8% | 0.5040% | -37.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00297 | 124.5% | -0.3698% | 27.2% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01235 | -29.7% | -0.3670% | 27.0% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02030 | -17.1% | -0.3477% | 25.6% |  |
| 2020-03-18 | ALGT@2006-12-08 | ALGT | 0.01207 | -28.3% | -0.3418% | 25.2% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01908 | -17.2% | -0.3283% | 24.2% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01994 | -16.4% | -0.3270% | 24.1% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.02053 | -15.5% | -0.3183% | 23.4% |  |
| 2020-06-11 | KRA@2009-12-17 | KRA | 0.01953 | -14.9% | -0.2906% | 21.4% |  |
| 2020-03-16 | HUM@2004-01-02 | HUM | 0.02043 | -13.9% | -0.2844% | 20.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 1.04 | 1.09 |

## Trials

Trials in this window, every evaluation counted: **73,789**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
