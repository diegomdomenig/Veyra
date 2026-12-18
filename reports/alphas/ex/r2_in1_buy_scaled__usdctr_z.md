# r2_in1_buy_scaled__usdctr_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; control for the market-cap scale: signed size ln(value / $100,000), capped at ln 51, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 33% / 77% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.43 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.38 | 0.33 |
| residual Sharpe after momentum and reversal | 0.34 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.39 |
| rank IC x 100 | -0.18 | 0.04 |
| IC t-stat | -1.17 | 0.35 |
| P&L t-stat, gross, unsmoothed | 1.27 | 1.09 |
| Sharpe, gross, best-net half-life | 0.32 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.34** | -0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.34 | -0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.08 | -0.04 | -0.04 | -0.00 | 0.15 | -0.11 | -0.11 | -0.05 | -0.00 | 0.07 | 0.03 | 0.02 | 0.07 | -0.00 | 0.06 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.38 | -0.82% | 1.38% | 10.9% |
| 2 | -0.39 | 0.21 | -0.82% | 1.00% | 7.9% |
| 5 | -0.35 | 0.18 | -0.71% | 0.82% | 6.5% |
| 10 | -0.21 | 0.26 | -0.41% | 0.67% | 5.3% |
| 20 | -0.06 | 0.35 | -0.11% | 0.52% | 4.1% |
| 40 | -0.03 | 0.34 | -0.05% | 0.41% | 3.3% |
| 60 | -0.02 | 0.32 | -0.04% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.22 | -0.26 | -0.31 | -0.29 | -0.30 | -0.27 | -0.30 | -0.29 | -0.30 | -0.28 | -0.28 | -0.25 | -0.29 | -0.31 | -0.29 | -0.32 | -0.31 | -0.32 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.14 | -0.58 | 0.14 | -0.58 | 0.08 | -0.21 |
| 2013 | 0.36 | 0.76 | -0.14 | 0.76 | -0.14 | 1.29 | 0.87 |
| 2014 | -0.16 | 0.23 | -0.69 | 0.23 | -0.69 | 1.28 | 0.85 |
| 2015 | -0.38 | -1.64 | -2.56 | -1.64 | -2.56 | 0.21 | -0.20 |
| 2016 | 0.28 | 0.77 | 0.08 | 0.77 | 0.08 | 0.39 | 0.01 |
| 2017 | -0.81 | 1.06 | 0.27 | 1.06 | 0.27 | -0.03 | -0.42 |
| 2018 | -0.58 | 0.82 | -0.05 | 0.82 | -0.05 | -0.84 | -1.22 |
| 2019 | -0.26 | 1.84 | 1.05 | 1.84 | 1.05 | 1.92 | 1.60 |
| 2020 | -0.96 | -0.16 | -0.76 | -0.16 | -0.76 | -0.12 | -0.42 |
| 2021 | 0.74 | 0.07 | -0.67 | 0.07 | -0.67 | -0.37 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 83% of the gross P&L (33% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.69% against 0.81%).
- Against the market: long side 0.15% a year (Sharpe 0.06), short side 0.65% (Sharpe 0.31; positive = its names lagged the market); long share 19%. Raw: long 8.03%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.19% | 0.14 | 0.33 |
| mid | 73% | 0.59% | 0.39 | 0.30 |
| high | 4% | 0.03% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.136% | 16.9% | 1302 |
| OPK@2007-06-13 | OPK | 0.128% | 15.8% | 1321 |
| MTDR@2012-02-02 | MTDR | -0.111% | -13.8% | 1992 |
| MDCO@2004-01-02 |  | 0.102% | 12.6% | 2034 |
| KOD@2018-10-04 | KOD | 0.101% | 12.5% | 504 |
| VRX@2004-01-02 | BHC | 0.095% | 11.8% | 2517 |
| AVII@2004-01-02 | SRPT | 0.087% | 10.8% | 2328 |
| GTHX@2017-05-17 | GTHX | 0.087% | 10.7% | 861 |
| REXX@2007-07-25 | REXX | -0.086% | -10.7% | 839 |
| TROX@2012-06-18 | TROX | 0.082% | 10.2% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00671 | 199.7% | 1.3399% | 16.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00768 | -62.3% | -0.4785% | -5.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01073 | 35.4% | -0.3793% | -4.7% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | -0.01950 | -18.4% | 0.3587% | 4.4% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.01181 | -27.7% | 0.3274% | 4.1% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01802 | 18.1% | 0.3267% | 4.0% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00724 | -44.1% | -0.3192% | -4.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00334 | 95.1% | 0.3173% | 3.9% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00872 | -36.0% | -0.3140% | -3.9% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.00526 | -58.3% | 0.3064% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.06 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **14,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
