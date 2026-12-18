# r2_sh60_ftd_persistence__bp20

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; threshold c = 0.2% of shares (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -273% / 20% / -57% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -2.49 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0140 / -4.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.05 |
| residual Sharpe after momentum and reversal | 0.40 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.36 |
| rank IC x 100 | -0.47 | -0.05 |
| IC t-stat | -2.49 | -0.44 |
| P&L t-stat, gross, unsmoothed | 0.29 | 0.14 |
| Sharpe, gross, best-net half-life | 0.41 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.40** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.00 | 0.03 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.38 | 0.02 | 0.14 | -0.58 | -0.04 | -0.07 | 0.07 | 0.15 | -0.01 | 0.10 | 0.24 | 0.09 | -0.09 | 0.48 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.11 | -0.77% | 0.80% | 6.4% |
| 2 | -0.19 | 0.15 | -0.51% | 0.66% | 5.3% |
| 5 | -0.09 | 0.21 | -0.26% | 0.59% | 4.7% |
| 10 | 0.00 | 0.28 | 0.01% | 0.53% | 4.2% |
| 20 | 0.10 | 0.36 | 0.29% | 0.47% | 3.7% |
| 40 | 0.17 | 0.40 | 0.49% | 0.42% | 3.4% |
| 60 | 0.19 | 0.41 | 0.54% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.46 | -0.48 | -0.47 | -0.45 | -0.45 | -0.44 | -0.43 | -0.42 | -0.40 | -0.42 | -0.42 | -0.42 | -0.43 | -0.43 | -0.43 | -0.45 | -0.47 | -0.44 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | 0.97 | 0.72 | 1.26 | 0.83 | 0.97 | 0.72 |
| 2013 | -0.70 | 0.31 | 0.03 | 0.59 | 0.10 | 0.31 | 0.03 |
| 2014 | -0.67 | 2.76 | 2.48 | 1.89 | 1.40 | 2.76 | 2.48 |
| 2015 | -0.97 | 1.51 | 1.23 | 1.36 | 0.89 | 1.51 | 1.23 |
| 2016 | 0.11 | 1.75 | 1.49 | 0.29 | -0.14 | 1.75 | 1.49 |
| 2017 | -0.39 | 0.31 | 0.05 | 0.24 | -0.19 | 0.31 | 0.05 |
| 2018 | -0.06 | 0.46 | 0.15 | 1.16 | 0.63 | 0.46 | 0.15 |
| 2019 | -0.31 | -0.05 | -0.32 | 0.08 | -0.38 | -0.05 | -0.32 |
| 2020 | -0.15 | -2.50 | -2.71 | -2.95 | -3.29 | -2.50 | -2.71 |
| 2021 | -0.91 | 0.62 | 0.49 | -0.25 | -0.49 | 0.62 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -273% of the gross P&L (20% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.53% against 1.20%).
- Against the market: long side 0.49% a year (Sharpe 0.26), short side 0.69% (Sharpe 0.20; positive = its names lagged the market); long share 41%. Raw: long 8.35%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 214% | 2.56% | 0.98 | 0.36 |
| mid | -27% | -0.32% | -0.19 | 0.36 |
| high | -87% | -1.05% | -0.59 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.102% | -8.5% | 2285 |
| AVII@2004-01-02 | SRPT | -0.101% | -8.4% | 2328 |
| W@2014-10-02 | W | -0.087% | -7.3% | 1574 |
| TSLA@2010-06-29 | TSLA | -0.085% | -7.1% | 2517 |
| KBH@2004-01-02 | KBH | -0.081% | -6.8% | 2517 |
| STRP@2013-08-01 |  | -0.080% | -6.7% | 565 |
| NVAX@2004-01-02 | NVAX | -0.079% | -6.6% | 985 |
| IPOA@2017-09-29 | SPCE | -0.068% | -5.7% | 545 |
| CVM@2004-01-02 | CVM | -0.067% | -5.6% | 588 |
| GPRO@2014-06-26 | GPRO | 0.066% | 5.5% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00292 | 199.7% | -0.5831% | -4.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00485 | 110.5% | -0.5355% | -4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00256 | 171.6% | -0.4400% | -3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00301 | 140.1% | -0.4223% | -3.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00128 | 281.1% | 0.3589% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00351 | 86.9% | -0.3045% | -2.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00272 | 108.0% | -0.2936% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00213 | 134.8% | -0.2874% | -2.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00291 | 95.9% | -0.2792% | -2.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00313 | 85.8% | -0.2682% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -1497% of the gross P&L (21% of the absolute contributions); top 10 names: -242%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.46% against 0.29%).
- Against the market: long side 0.08% a year (Sharpe 0.04), short side 0.18% (Sharpe 0.05; positive = its names lagged the market); long share 30%. Raw: long 7.94%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 679% | 1.95% | 0.78 | 0.33 |
| mid | -167% | -0.48% | -0.28 | 0.37 |
| high | -412% | -1.19% | -0.66 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.140% | -48.7% | 2328 |
| STRP@2013-08-01 |  | -0.091% | -31.5% | 565 |
| W@2014-10-02 | W | -0.088% | -30.7% | 1574 |
| GPRO@2014-06-26 | GPRO | 0.087% | 30.2% | 1244 |
| CWEI@2004-01-02 |  | -0.084% | -29.1% | 1340 |
| GME@2004-01-02 | GME | -0.081% | -28.1% | 2252 |
| TSLA@2010-06-29 | TSLA | -0.078% | -26.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.076% | -26.3% | 985 |
| IPOA@2017-09-29 | SPCE | -0.075% | -26.1% | 545 |
| NTLA@2016-05-06 | NTLA | -0.071% | -24.6% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00243 | 199.7% | -0.4851% | -16.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00266 | 171.6% | -0.4559% | -15.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00293 | 151.2% | -0.4433% | -15.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00386 | 99.8% | -0.3852% | -13.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00347 | 110.5% | -0.3830% | -13.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00121 | 295.4% | 0.3569% | 12.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00249 | 140.1% | -0.3487% | -12.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00265 | 108.3% | -0.2871% | -10.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00288 | 97.6% | -0.2810% | -9.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00284 | 95.1% | -0.2698% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.30 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **71,045**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
