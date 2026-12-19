# r2_in35_no_sell_into_strength__rel

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere; (iv) replaced by relative silence: NS <= 0.25 SEAS(NS), NS = distinct discretionary sellers (IN25's EV_SELL) known in the last 63 sessions, SEAS its mean over the windows a year, two and three years back (variant b).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.20 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 836% / 29% / 127% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0166 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.16 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.40 | -0.55 |
| residual Sharpe after momentum and reversal | 0.28 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | -0.12 |
| rank IC x 100 | 0.73 | -0.72 |
| IC t-stat | 0.99 | -1.25 |
| P&L t-stat, gross, unsmoothed | -1.08 | -1.70 |
| Sharpe, gross, best-net half-life | 0.16 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.25 |
| best-net half-life | 40 | 20 |
| style R² | 0.16 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **0.28** | 0.07 | -0.10 | 0.11 |
| unsmoothed (h0) | -0.40 | -0.10 | 0.01 | -0.13 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.23 | -0.07 | 0.07 | -0.03 | -0.20 | 0.20 | 0.25 | 0.01 | 0.12 | -0.05 | -0.13 | -0.10 | -0.07 | -0.02 | 0.16 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.40 | -0.94% | 0.47% | 3.8% |
| 2 | -0.63 | -0.37 | -0.75% | 0.28% | 2.2% |
| 5 | -0.58 | -0.35 | -0.70% | 0.24% | 1.9% |
| 10 | -0.25 | -0.04 | -0.33% | 0.22% | 1.8% |
| 20 | -0.14 | 0.06 | -0.20% | 0.23% | 1.8% |
| 40 | -0.06 | 0.16 | -0.10% | 0.25% | 2.0% |
| 60 | -0.22 | 0.02 | -0.36% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 1.46 | 1.01 | 0.91 | 0.61 | 0.35 | -0.09 | -0.53 | -0.20 | -0.00 | -0.02 | -0.35 | -0.40 | -0.50 | -0.39 | -0.24 | -0.12 | 0.02 | 0.23 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.80 | 0.88 | 0.54 | 0.01 | -0.51 | 0.88 | 0.54 |
| 2013 | 2.84 | -0.71 | -0.76 | -0.67 | -1.03 | -0.71 | -0.76 |
| 2014 | 3.57 | 0.44 | 0.14 | 1.17 | 0.55 | 0.44 | 0.14 |
| 2015 | -0.20 | 0.77 | 0.47 | 0.53 | -0.60 | 0.77 | 0.47 |
| 2016 | 0.38 | 1.15 | 0.77 | -1.53 | -2.61 | 1.15 | 0.77 |
| 2017 | nan | -0.57 | -0.73 | n/a | n/a | -0.57 | -0.73 |
| 2018 | -1.91 | -0.13 | -0.45 | 0.04 | -0.81 | -0.13 | -0.45 |
| 2019 | 13.41 | -1.07 | -1.33 | -1.83 | -1.95 | -1.07 | -1.33 |
| 2020 | 0.66 | 0.02 | -0.17 | -1.23 | -1.52 | 0.02 | -0.17 |
| 2021 | -3.22 | 0.10 | -0.03 | -0.36 | -0.70 | 0.10 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 836% of the gross P&L (29% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.31% against 0.25%).
- Against the market: long side 0.21% a year (Sharpe 0.10), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 79%. Raw: long 4.01%, short -3.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 0.32% | 0.42 | 0.09 |
| mid | -50% | -0.13% | -0.14 | 0.12 |
| high | 21% | 0.05% | 0.05 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRX@2004-01-02 |  | 0.115% | 46.2% | 243 |
| GDP@2004-01-02 | GDP | -0.108% | -43.4% | 321 |
| QDEL@2004-01-02 | QDEL | 0.107% | 42.7% | 998 |
| ABMD@2004-01-02 | ABMD | 0.085% | 34.0% | 973 |
| IRBT@2005-11-09 | IRBT | 0.079% | 31.4% | 998 |
| PZZA@2004-01-02 | PZZA | -0.078% | -31.1% | 998 |
| CGNX@2004-01-02 | CGNX | 0.061% | 24.3% | 998 |
| HPY@2005-08-11 |  | 0.059% | 23.6% | 580 |
| TYL@2004-01-02 | TYL | -0.057% | -23.0% | 998 |
| BIO@2004-01-02 | BIO | 0.055% | 21.8% | 998 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.02232 | -48.9% | -1.0906% | -43.7% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.02189 | 27.5% | 0.6026% | 24.1% |  |
| 2014-10-13 | GDP@2004-01-02 | GDP | 0.01463 | -29.4% | -0.4295% | -17.2% |  |
| 2017-02-09 | NSIT@2004-01-02 | NSIT | 0.02157 | 18.5% | 0.3986% | 16.0% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.02204 | 17.9% | 0.3953% | 15.8% |  |
| 2014-02-24 | TWP@2004-01-02 | TREX | 0.01834 | 20.7% | 0.3801% | 15.2% |  |
| 2017-04-26 | IRBT@2005-11-09 | IRBT | 0.02393 | 15.7% | 0.3766% | 15.1% |  |
| 2012-10-09 | EW@2004-01-02 | EW | 0.01678 | -21.2% | -0.3564% | -14.3% |  |
| 2020-07-10 | ALEX@2004-01-02 | MATX | 0.01025 | 33.4% | 0.3419% | 13.7% |  |
| 2020-03-17 | QDEL@2004-01-02 | QDEL | 0.01300 | 26.2% | 0.3405% | 13.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: -92% of the gross P&L (34% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.46% against -0.45%).
- Against the market: long side -0.66% a year (Sharpe -0.41), short side 0.23% (Sharpe 0.27; positive = its names lagged the market); long share 153%. Raw: long 1.08%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | 0.08% | 0.19 | 0.02 |
| mid | 52% | -0.23% | -0.40 | 0.03 |
| high | 67% | -0.30% | -0.41 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNW@2004-01-02 | PNW | -0.051% | 11.5% | 231 |
| SMG@2004-01-02 | SMG | -0.049% | 10.9% | 231 |
| QDEL@2004-01-02 | QDEL | 0.044% | -9.8% | 231 |
| CERN@2004-01-02 | CERN | 0.042% | -9.5% | 231 |
| CATY@2004-01-02 | CATY | 0.042% | -9.4% | 231 |
| IR@2004-01-02 | TT | -0.042% | 9.4% | 231 |
| H@2009-11-05 | H | -0.041% | 9.2% | 231 |
| HUM@2004-01-02 | HUM | -0.039% | 8.8% | 231 |
| PEGA@2004-01-02 | PEGA | -0.037% | 8.4% | 231 |
| TDG@2006-03-15 | TDG | -0.037% | 8.2% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | QDEL@2004-01-02 | QDEL | 0.01046 | 26.2% | 0.2740% | -6.1% |  |
| 2020-05-18 | CATY@2004-01-02 | CATY | 0.02024 | 11.5% | 0.2336% | -5.2% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00777 | -29.7% | -0.2308% | 5.2% |  |
| 2020-03-12 | AMD@2004-01-02 | AMD | 0.01560 | -14.6% | -0.2283% | 5.1% |  |
| 2020-03-13 | ALEX@2004-01-02 | MATX | 0.01125 | 19.3% | 0.2171% | -4.9% |  |
| 2020-03-12 | H@2009-11-05 | H | 0.01505 | -14.3% | -0.2158% | 4.8% |  |
| 2015-11-19 | ALOG@2004-01-02 | ALOG | 0.01766 | -11.7% | -0.2072% | 4.6% |  |
| 2021-12-17 | CERN@2004-01-02 | CERN | 0.01555 | 12.9% | 0.2010% | -4.5% |  |
| 2020-03-11 | QDEL@2004-01-02 | QDEL | 0.01846 | 10.8% | 0.1996% | -4.5% |  |
| 2020-03-12 | PEGA@2004-01-02 | PEGA | 0.01585 | -12.5% | -0.1982% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.45 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **73,509**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
