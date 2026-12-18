# r2_ea5_surp_rev_margin_split__msz_prev_h63vs

EA5 margin persistence in percent: the own-scaled margin surprise (msz) of the firm's previous release (at most 126 sessions earlier), placed at this release's known session, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 12% / 30% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.64 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.64 |
| residual Sharpe after momentum and reversal | 0.76 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.64 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 4.64 | 4.24 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.91 |
| Sharpe, gross, best-net half-life | 0.77 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.06 |
| best-net half-life | 60 | 40 |
| style R² | 0.24 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.76** | 0.11 | -0.03 | 0.25 |
| unsmoothed (h0) | 0.73 | 0.68 | 0.08 | -0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.04 | 0.03 | 0.02 | -0.03 | 0.43 | 0.07 | 0.22 | 0.10 | -0.28 | -0.23 | -0.15 | -0.18 | 0.15 | 0.24 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.73 | -0.25% | 0.69% | 5.5% |
| 2 | -0.12 | 0.67 | -0.11% | 0.50% | 4.0% |
| 5 | -0.06 | 0.64 | -0.06% | 0.44% | 3.5% |
| 10 | -0.00 | 0.65 | -0.00% | 0.40% | 3.2% |
| 20 | 0.10 | 0.70 | 0.09% | 0.36% | 2.9% |
| 40 | 0.21 | 0.76 | 0.20% | 0.33% | 2.6% |
| 60 | 0.24 | 0.77 | 0.24% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.24 | 0.21 | 0.22 | 0.23 | 0.24 | 0.23 | 0.23 | 0.22 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.18 | 0.99 | 0.65 | 1.62 | 1.06 | 0.99 | 0.65 |
| 2014 | 0.03 | -0.35 | -1.04 | -0.09 | -1.40 | -0.35 | -1.04 |
| 2015 | 0.19 | 1.31 | 0.73 | 0.73 | -0.48 | 1.31 | 0.73 |
| 2016 | 0.06 | -0.19 | -0.78 | -0.21 | -1.39 | -0.19 | -0.78 |
| 2017 | 0.43 | 1.88 | 1.19 | 1.57 | 0.07 | 1.88 | 1.19 |
| 2018 | 0.52 | 1.58 | 0.97 | 2.14 | 0.99 | 1.58 | 0.97 |
| 2019 | 0.18 | 0.22 | -0.35 | -0.57 | -1.76 | 0.22 | -0.35 |
| 2020 | 0.26 | 0.87 | 0.39 | 0.81 | -0.03 | 0.87 | 0.39 |
| 2021 | 0.32 | 1.05 | 0.51 | 0.93 | -0.18 | 1.05 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.72% against 0.76%).
- Against the market: long side 0.90% a year (Sharpe 0.48), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 118%. Raw: long 6.69%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.22% | 0.40 | 0.22 |
| mid | 45% | 0.34% | 0.52 | 0.27 |
| high | 26% | 0.19% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.110% | 14.5% | 1200 |
| FO@2004-01-02 |  | 0.048% | 6.3% | 171 |
| SJM@2004-01-02 | SJM | 0.038% | 4.9% | 2082 |
| CONN@2004-01-02 | CONN | 0.037% | 4.9% | 1639 |
| GIS@2004-01-02 | GIS | -0.034% | -4.5% | 2082 |
| TSS@2004-01-02 |  | -0.033% | -4.3% | 1494 |
| CRL@2004-01-02 | CRL | 0.031% | 4.1% | 2057 |
| STMP@2004-01-02 |  | 0.029% | 3.8% | 2018 |
| MPWR@2004-11-19 | MPWR | -0.029% | -3.8% | 1989 |
| NVDA@2004-01-02 | NVDA | 0.029% | 3.8% | 1985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-10 | SJM@2004-01-02 | SJM | 0.13385 | 2.0% | 0.2731% | 3.6% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.06754 | 3.5% | 0.2343% | 3.1% |  |
| 2013-10-10 | GIS@2004-01-02 | GIS | -0.13903 | 1.6% | -0.2245% | -3.0% |  |
| 2013-10-16 | GIS@2004-01-02 | GIS | -0.11402 | 1.8% | -0.2047% | -2.7% |  |
| 2013-10-15 | ESL@2004-01-02 | ESL | -0.06813 | -3.0% | 0.2032% | 2.7% |  |
| 2013-10-04 | VRNT@2004-01-02 | VRNT | -0.07695 | 2.4% | -0.1825% | -2.4% |  |
| 2013-09-27 | GIS@2004-01-02 | GIS | -0.19739 | -0.9% | 0.1790% | 2.4% |  |
| 2013-10-08 | VRNT@2004-01-02 | VRNT | -0.07281 | -2.4% | 0.1778% | 2.3% |  |
| 2013-10-08 | ADBE@2004-01-02 | ADBE | 0.07273 | -2.4% | -0.1775% | -2.3% |  |
| 2013-10-15 | VRNT@2004-01-02 | VRNT | -0.05831 | -3.0% | 0.1747% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.63% against 0.65%).
- Against the market: long side 0.67% a year (Sharpe 0.36), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 6.48%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.28% | 0.57 | 0.22 |
| mid | 39% | 0.25% | 0.37 | 0.26 |
| high | 17% | 0.11% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.089% | 13.7% | 1099 |
| CMTL@2004-01-02 | CMTL | 0.046% | 7.2% | 934 |
| FO@2004-01-02 |  | 0.033% | 5.1% | 152 |
| STZ@2004-01-02 | STZ | -0.030% | -4.7% | 1844 |
| CONN@2004-01-02 | CONN | 0.026% | 4.0% | 1110 |
| AVZ@2004-01-02 | IVZ | -0.025% | -3.8% | 1786 |
| PNR@2004-01-02 | PNR | 0.025% | 3.8% | 1940 |
| ESL@2004-01-02 |  | 0.024% | 3.7% | 1155 |
| VOYA@2013-05-02 | VOYA | 0.024% | 3.7% | 1525 |
| IDXX@2004-01-02 | IDXX | 0.023% | 3.6% | 2033 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-04 | STZ@2004-01-02 | STZ | -0.09008 | 3.0% | -0.2726% | -4.2% |  |
| 2013-10-10 | SJM@2004-01-02 | SJM | 0.10650 | 2.0% | 0.2173% | 3.4% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.06122 | 3.5% | 0.2123% | 3.3% |  |
| 2013-10-11 | STZ@2004-01-02 | STZ | -0.06245 | 3.3% | -0.2090% | -3.2% |  |
| 2013-10-08 | LULU@2007-07-30 | LULU | 0.06110 | -3.0% | -0.1804% | -2.8% |  |
| 2013-09-27 | ESL@2004-01-02 | ESL | -0.08515 | -2.0% | 0.1680% | 2.6% |  |
| 2013-10-08 | STZ@2004-01-02 | STZ | -0.07951 | -2.1% | 0.1652% | 2.6% |  |
| 2013-10-07 | GPN@2004-01-02 | GPN | -0.04466 | -3.7% | 0.1647% | 2.6% |  |
| 2013-09-27 | GIS@2004-01-02 | GIS | -0.17989 | -0.9% | 0.1631% | 2.5% |  |
| 2013-10-10 | STZ@2004-01-02 | STZ | -0.07385 | 2.2% | -0.1609% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **40,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
