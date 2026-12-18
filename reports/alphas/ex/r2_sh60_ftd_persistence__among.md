# r2_sh60_ftd_persistence__among

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded among names with at least one date at fs >= 0.05% in the 42 only (gated): persistent against occasional failers.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 20% / -56% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 1.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.31 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.22 | 0.21 |
| residual Sharpe after momentum and reversal | 0.43 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.49 |
| rank IC x 100 | 0.27 | 0.39 |
| IC t-stat | 4.34 | 5.15 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.57 |
| Sharpe, gross, best-net half-life | 0.46 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.43** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.22 | 0.13 | 0.04 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.00 | -0.31 | 0.03 | 0.10 | -0.47 | 0.00 | -0.07 | 0.07 | 0.13 | -0.02 | 0.07 | 0.18 | 0.04 | -0.06 | 0.32 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.22 | -1.01% | 1.37% | 10.9% |
| 2 | -0.30 | 0.20 | -0.81% | 1.10% | 8.8% |
| 5 | -0.21 | 0.23 | -0.55% | 0.90% | 7.2% |
| 10 | -0.07 | 0.31 | -0.19% | 0.74% | 5.9% |
| 20 | 0.08 | 0.40 | 0.20% | 0.60% | 4.7% |
| 40 | 0.16 | 0.44 | 0.44% | 0.49% | 3.9% |
| 60 | 0.20 | 0.46 | 0.54% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.30 | 0.28 | 0.29 | 0.26 | 0.26 | 0.26 | 0.25 | 0.26 | 0.25 | 0.29 | 0.30 | 0.29 | 0.29 | 0.29 | 0.32 | 0.31 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.67 | 1.40 | 1.65 | 1.01 | 1.67 | 1.40 |
| 2013 | 0.25 | -0.31 | -0.62 | 1.02 | 0.34 | -0.31 | -0.62 |
| 2014 | 0.45 | 2.41 | 2.08 | 1.72 | 0.90 | 2.41 | 2.08 |
| 2015 | 0.55 | 1.61 | 1.27 | 2.12 | 1.40 | 1.61 | 1.27 |
| 2016 | 0.22 | 1.57 | 1.25 | 0.47 | -0.24 | 1.57 | 1.25 |
| 2017 | 0.15 | 0.10 | -0.20 | -0.96 | -1.65 | 0.10 | -0.20 |
| 2018 | 0.20 | -0.95 | -1.29 | -0.33 | -1.13 | -0.95 | -1.29 |
| 2019 | -0.05 | 0.02 | -0.29 | -0.09 | -0.74 | 0.02 | -0.29 |
| 2020 | -0.04 | -1.50 | -1.76 | -1.76 | -2.21 | -1.50 | -1.76 |
| 2021 | 0.69 | 0.84 | 0.69 | 0.09 | -0.33 | 0.84 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: -152% of the gross P&L (20% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.52% against 1.25%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side 1.16% (Sharpe 0.35; positive = its names lagged the market); long share 6%. Raw: long 7.94%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.52% | 0.81 | 0.31 |
| mid | 54% | 0.67% | 0.49 | 0.38 |
| high | -76% | -0.95% | -0.51 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.262% | -21.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.100% | -8.0% | 2328 |
| GME@2004-01-02 | GME | -0.097% | -7.8% | 2285 |
| X@2004-01-02 | X | -0.091% | -7.3% | 2517 |
| W@2014-10-02 | W | -0.089% | -7.1% | 1574 |
| INHX@2004-06-04 |  | 0.088% | 7.1% | 40 |
| ESPR@2013-06-26 | ESPR | 0.083% | 6.6% | 1762 |
| SPWRA@2008-09-30 | SPWR | -0.080% | -6.4% | 2325 |
| CPE@2004-01-02 | CPE | -0.078% | -6.3% | 1426 |
| STRP@2013-08-01 |  | -0.078% | -6.3% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00597 | 140.1% | 0.8362% | 6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00261 | 171.6% | -0.4479% | -3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00335 | 110.5% | -0.3701% | -3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00376 | 86.9% | -0.3270% | -2.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00437 | 72.5% | -0.3168% | -2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00149 | 199.7% | -0.2980% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00210 | 134.8% | -0.2826% | -2.3% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00473 | 56.7% | -0.2687% | -2.2% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.00538 | -48.6% | 0.2613% | 2.1% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00468 | 55.9% | -0.2612% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -224% of the gross P&L (11% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.96% against 0.60%).
- Against the market: long side -0.11% a year (Sharpe -0.04), short side 0.69% (Sharpe 0.21; positive = its names lagged the market); long share -20%. Raw: long 7.76%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 187% | 1.13% | 0.64 | 0.28 |
| mid | 62% | 0.38% | 0.25 | 0.39 |
| high | -149% | -0.90% | -0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.179% | -29.5% | 2277 |
| AVII@2004-01-02 | SRPT | -0.134% | -22.1% | 2074 |
| CWEI@2004-01-02 |  | -0.095% | -15.7% | 684 |
| WVE@2015-11-11 | WVE | -0.090% | -14.9% | 546 |
| SPWRA@2008-09-30 | SPWR | -0.088% | -14.6% | 2088 |
| ITCI@2014-01-31 | ITCI | -0.083% | -13.8% | 816 |
| W@2014-10-02 | W | -0.080% | -13.3% | 1348 |
| CPE@2004-01-02 | CPE | -0.076% | -12.6% | 1026 |
| GTT@2013-06-17 | GTT | 0.075% | 12.3% | 660 |
| CONN@2004-01-02 | CONN | 0.069% | 11.5% | 1672 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00422 | 193.5% | -0.8163% | -13.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00344 | 140.1% | 0.4822% | 8.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00481 | 97.6% | -0.4693% | -7.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00510 | 86.9% | 0.4432% | 7.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00432 | 95.9% | 0.4148% | 6.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00232 | 172.2% | -0.4002% | -6.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00155 | 199.7% | -0.3095% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00177 | 171.6% | -0.3038% | -5.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00377 | 72.5% | -0.2735% | -4.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00218 | 124.5% | 0.2712% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.23 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **71,829**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
