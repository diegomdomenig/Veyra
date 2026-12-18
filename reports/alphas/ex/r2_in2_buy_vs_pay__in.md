# r2_in2_buy_vs_pay__in

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 60 sessions, ranked among the names with a live purchase only (does r order buyers?).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 350% / 23% / 188% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.89 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.04 |
| residual Sharpe after momentum and reversal | 0.15 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.32 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -1.89 | -1.74 |
| P&L t-stat, gross, unsmoothed | -0.14 | -0.13 |
| Sharpe, gross, best-net half-life | 0.14 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **0.15** | -0.06 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.05 | -0.08 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.06 | -0.04 | 0.04 | 0.01 | -0.11 | -0.07 | -0.04 | 0.02 | 0.12 | 0.08 | 0.06 | 0.14 | -0.07 | 0.05 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.05 | -2.00% | 1.61% | 12.8% |
| 2 | -0.65 | -0.14 | -1.78% | 1.14% | 9.0% |
| 5 | -0.55 | -0.11 | -1.47% | 0.91% | 7.3% |
| 10 | -0.46 | -0.08 | -1.21% | 0.74% | 5.9% |
| 20 | -0.40 | -0.06 | -0.98% | 0.58% | 4.6% |
| 40 | -0.28 | 0.03 | -0.63% | 0.46% | 3.6% |
| 60 | -0.17 | 0.14 | -0.35% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.08 | -0.08 | -0.06 | -0.04 | -0.04 | -0.04 | -0.02 | 0.00 | -0.01 | -0.03 | -0.03 | -0.02 | -0.04 | -0.06 | -0.04 | -0.05 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 1.33 | 1.03 | -0.30 | -1.06 | 1.33 | 1.03 |
| 2013 | 0.14 | -1.44 | -1.74 | 0.07 | -0.66 | -1.44 | -1.74 |
| 2014 | -0.01 | -0.28 | -0.62 | -0.76 | -1.50 | -0.28 | -0.62 |
| 2015 | -0.35 | -1.51 | -1.84 | -3.01 | -3.75 | -1.51 | -1.84 |
| 2016 | -0.02 | 2.37 | 2.04 | 2.23 | 1.60 | 2.37 | 2.04 |
| 2017 | -0.11 | -1.76 | -2.07 | -0.52 | -1.21 | -1.76 | -2.07 |
| 2018 | -0.14 | -1.67 | -2.01 | -1.07 | -1.78 | -1.67 | -2.01 |
| 2019 | 0.22 | 2.71 | 2.41 | 1.04 | 0.38 | 2.71 | 2.41 |
| 2020 | -0.13 | 0.80 | 0.52 | 0.33 | -0.24 | 0.80 | 0.52 |
| 2021 | -0.13 | 0.41 | 0.13 | 0.52 | 0.00 | 0.41 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: 350% of the gross P&L (23% of the absolute contributions); top 10 names: 188%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.27% against 0.30%).
- Against the market: long side 0.38% a year (Sharpe 0.16), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 133%. Raw: long 8.26%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.05% | 0.03 | 0.35 |
| mid | 14% | 0.04% | 0.03 | 0.33 |
| high | 70% | 0.21% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.157% | 52.4% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.141% | 47.0% | 336 |
| ITCI@2014-01-31 | ITCI | 0.122% | 40.6% | 1471 |
| EXXI@2007-08-01 | EXXI | 0.117% | 38.9% | 733 |
| MDCO@2004-01-02 |  | 0.107% | 35.8% | 1948 |
| TDG@2006-03-15 | TDG | 0.100% | 33.4% | 2517 |
| TROX@2012-06-18 | TROX | -0.095% | -31.8% | 1266 |
| UPWK@2018-10-03 | UPWK | 0.091% | 30.2% | 460 |
| CCw@2015-06-19 | CC | -0.087% | -29.1% | 1385 |
| CVM@2004-01-02 | CVM | -0.087% | -29.0% | 549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00516 | 193.5% | 0.9988% | 33.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00422 | 199.7% | 0.8424% | 28.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00969 | 76.3% | -0.7400% | -24.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00625 | 72.5% | -0.4536% | -15.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00561 | 80.4% | -0.4509% | -15.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00481 | -81.2% | -0.3908% | -13.0% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00324 | 119.6% | -0.3878% | -12.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00578 | 66.2% | -0.3824% | -12.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00737 | -50.5% | -0.3723% | -12.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00625 | -59.5% | 0.3720% | 12.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -191% of the gross P&L (11% of the absolute contributions); top 10 names: -286%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against -0.14%).
- Against the market: long side 0.38% a year (Sharpe 0.13), short side -0.53% (Sharpe -0.18; positive = its names lagged the market); long share -255%. Raw: long 8.27%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -438% | 0.60% | 0.31 | 0.34 |
| mid | 87% | -0.12% | -0.06 | 0.32 |
| high | 451% | -0.62% | -0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.218% | -159.2% | 186 |
| ATNX@2017-06-14 | ATNX | 0.191% | -139.2% | 398 |
| CVM@2004-01-02 | CVM | -0.167% | 122.1% | 268 |
| GTHX@2017-05-17 | GTHX | 0.153% | -111.7% | 183 |
| SM@2004-01-02 | SM | -0.127% | 92.7% | 592 |
| RCII@2004-01-02 | RCII | 0.119% | -86.5% | 805 |
| KOD@2018-10-04 | KOD | 0.113% | -82.5% | 212 |
| CUTR@2004-03-31 | CUTR | 0.108% | -78.6% | 493 |
| ZONA@2004-01-02 | RPRX | -0.108% | 78.5% | 233 |
| REXX@2007-07-25 | REXX | -0.108% | 78.4% | 446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01357 | 72.5% | -0.9842% | 71.9% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.01591 | -54.9% | 0.8729% | -63.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00419 | 199.7% | 0.8374% | -61.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01190 | -59.5% | 0.7085% | -51.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00918 | 76.3% | -0.7011% | 51.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00926 | 70.5% | -0.6533% | 47.7% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | -0.01319 | 44.4% | -0.5853% | 42.7% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01216 | -46.5% | 0.5657% | -41.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00731 | -62.3% | -0.4555% | 33.3% |  |
| 2020-11-09 | RETA@2016-05-26 | RETA | -0.01369 | 32.4% | -0.4440% | 32.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.02 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **22,346**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
