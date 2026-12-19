# r2_an35_pt_breadth__ctrl_mom

Control: the stock's own 42-session log return through t-1 on the main's names (is breadth price momentum?).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 20% / 37% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 0.43% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.33 |
| residual Sharpe after momentum and reversal | 0.32 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.24 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 0.80 | 0.79 |
| P&L t-stat, gross, unsmoothed | -1.44 | -1.08 |
| Sharpe, gross, best-net half-life | 0.39 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.32** | 1.04 | -0.15 | 0.80 |
| unsmoothed (h0) | -0.51 | -0.34 | 0.51 | -0.77 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.23 | 0.11 | 0.07 | -0.06 | -0.07 | 0.83 | 0.09 | 0.27 | 0.32 | -0.31 | -0.34 | -0.27 | -0.25 | 0.21 | 0.81 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.51 | -5.60% | 2.77% | 22.0% |
| 2 | -0.72 | -0.38 | -3.45% | 1.38% | 10.9% |
| 5 | -0.49 | -0.22 | -2.28% | 1.00% | 7.9% |
| 10 | -0.26 | -0.04 | -1.24% | 0.79% | 6.3% |
| 20 | -0.04 | 0.15 | -0.18% | 0.64% | 5.1% |
| 40 | 0.16 | 0.31 | 0.81% | 0.53% | 4.2% |
| 60 | 0.25 | 0.39 | 1.33% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.13 | 0.13 | 0.16 | 0.17 | 0.21 | 0.20 | 0.23 | 0.21 | 0.23 | 0.26 | 0.26 | 0.29 | 0.28 | 0.29 | 0.34 | 0.35 | 0.38 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.07 | -0.23 | -1.29 | -2.17 | -0.07 | -0.23 |
| 2013 | 0.25 | 1.15 | 0.96 | 0.54 | -0.49 | 1.15 | 0.96 |
| 2014 | 0.10 | 0.29 | 0.10 | 0.98 | 0.26 | 0.29 | 0.10 |
| 2015 | 0.70 | 1.05 | 0.91 | 0.74 | 0.11 | 1.05 | 0.91 |
| 2016 | -0.43 | -1.26 | -1.44 | -1.26 | -2.03 | -1.26 | -1.44 |
| 2017 | 0.06 | 0.88 | 0.71 | -0.36 | -1.24 | 0.88 | 0.71 |
| 2018 | 0.35 | 1.53 | 1.36 | -0.33 | -1.23 | 1.53 | 1.36 |
| 2019 | -0.08 | -0.50 | -0.65 | -0.29 | -1.09 | -0.50 | -0.65 |
| 2020 | 0.07 | 0.27 | 0.19 | -1.54 | -1.85 | 0.27 | 0.19 |
| 2021 | 0.17 | 0.96 | 0.82 | -0.96 | -1.53 | 0.96 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -68% of the gross P&L (20% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.82% against 2.08%).
- Against the market: long side 1.71% a year (Sharpe 0.48), short side 0.43% (Sharpe 0.14; positive = its names lagged the market); long share 80%. Raw: long 9.52%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.15% | -0.09 | 0.26 |
| mid | 63% | 1.30% | 0.55 | 0.36 |
| high | 45% | 0.93% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.171% | 8.2% | 2285 |
| INHX@2004-06-04 |  | 0.111% | 5.3% | 40 |
| TNDM@2013-11-14 | TNDM | 0.103% | 4.9% | 903 |
| SPWRA@2008-09-30 | SPWR | 0.100% | 4.8% | 2331 |
| PBYI@2012-10-19 | PBYI | -0.095% | -4.6% | 1951 |
| NVAX@2004-01-02 | NVAX | 0.088% | 4.3% | 985 |
| AVII@2004-01-02 | SRPT | 0.088% | 4.3% | 2328 |
| TSLA@2010-06-29 | TSLA | 0.072% | 3.5% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.071% | 3.4% | 1762 |
| ENPH@2012-03-30 | ENPH | 0.069% | 3.3% | 935 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00608 | 199.7% | 1.2143% | 5.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00756 | 140.1% | 1.0588% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00184 | 295.4% | -0.5429% | -2.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01081 | 47.2% | 0.5096% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00320 | 134.8% | 0.4309% | 2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00527 | -81.2% | -0.4280% | -2.1% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00552 | 76.3% | -0.4214% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00393 | 95.2% | 0.3739% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00266 | 130.0% | -0.3461% | -1.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00407 | 78.6% | -0.3203% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 122% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -2.64% against -2.57%).
- Against the market: long side -1.04% a year (Sharpe -0.37), short side -1.52% (Sharpe -0.42; positive = its names lagged the market); long share 41%. Raw: long 6.82%, short -9.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.78% | -0.52 | 0.23 |
| mid | 37% | -0.94% | -0.44 | 0.36 |
| high | 33% | -0.85% | -0.32 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.099% | -3.8% | 1978 |
| PBYI@2012-10-19 | PBYI | -0.080% | 3.1% | 1120 |
| SOLR@2008-07-24 |  | 0.078% | -3.0% | 442 |
| WFR@2004-01-02 | SUNE | 0.073% | -2.8% | 498 |
| WLL@2004-01-02 | WLL | 0.070% | -2.7% | 1992 |
| TGI@2004-01-02 | TGI | -0.069% | 2.7% | 1714 |
| MGNX@2013-10-10 | MGNX | -0.068% | 2.7% | 997 |
| NLNK@2011-11-11 | NLNK | -0.063% | 2.4% | 429 |
| AERI@2013-10-25 | AERI | -0.059% | 2.3% | 1053 |
| INHX@2004-06-04 |  | 0.058% | -2.3% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00290 | 199.7% | 0.5793% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00194 | 295.4% | -0.5738% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00397 | 140.1% | 0.5562% | -2.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00431 | 119.6% | -0.5150% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00380 | 130.4% | -0.4963% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00234 | 171.6% | -0.4011% | 1.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00538 | 70.0% | 0.3771% | -1.5% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00603 | -60.6% | 0.3652% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00354 | 95.2% | 0.3369% | -1.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00442 | 74.6% | -0.3295% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.14 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **92,675**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
