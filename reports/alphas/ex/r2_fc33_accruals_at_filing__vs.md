# r2_fc33_accruals_at_filing__vs

The main sized by inverse volatility.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 21% / -6% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 1.00 |
| residual Sharpe after momentum and reversal | 1.06 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.99 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 4.13 | 4.41 |
| P&L t-stat, gross, unsmoothed | 3.54 | 3.32 |
| Sharpe, gross, best-net half-life | 0.78 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.06** | -0.04 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.06 | 1.06 | -0.04 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | -0.11 | -0.02 | 0.02 | -0.09 | -0.18 | -0.01 | -0.22 | -0.03 | 0.15 | 0.12 | 0.09 | 0.10 | -0.17 | 0.10 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 1.06 | -1.40% | 3.56% | 28.2% |
| 2 | -0.64 | 0.68 | -1.13% | 2.08% | 16.5% |
| 5 | -0.51 | 0.64 | -0.70% | 1.32% | 10.5% |
| 10 | -0.27 | 0.78 | -0.28% | 0.86% | 6.8% |
| 20 | -0.07 | 0.78 | -0.07% | 0.62% | 4.9% |
| 40 | 0.08 | 0.79 | 0.09% | 0.52% | 4.1% |
| 60 | 0.13 | 0.78 | 0.15% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.11 | 0.10 | 0.09 | 0.11 | 0.12 | 0.10 | 0.12 | 0.15 | 0.11 | 0.10 | 0.10 | 0.10 | 0.07 | 0.09 | 0.09 | 0.08 | 0.09 | 0.12 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 2.06 | -0.02 | 2.06 | -0.02 | 0.91 | 0.33 |
| 2013 | 0.15 | 1.22 | -0.64 | 1.22 | -0.64 | 0.75 | -0.18 |
| 2014 | 0.24 | 0.43 | -1.75 | 0.43 | -1.75 | 0.92 | 0.04 |
| 2015 | 0.06 | 0.31 | -1.54 | 0.31 | -1.54 | 0.48 | -0.29 |
| 2016 | 0.42 | 1.27 | -0.36 | 1.27 | -0.36 | 2.48 | 1.76 |
| 2017 | 0.27 | 1.36 | -0.50 | 1.36 | -0.50 | 0.82 | 0.08 |
| 2018 | 0.15 | 1.59 | -0.25 | 1.59 | -0.25 | 2.86 | 2.17 |
| 2019 | 0.23 | 1.44 | -0.52 | 1.44 | -0.52 | 1.61 | 0.86 |
| 2020 | 0.01 | 0.29 | -0.96 | 0.29 | -0.96 | -2.20 | -2.62 |
| 2021 | 0.21 | 1.33 | -0.01 | 1.33 | -0.01 | 2.02 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 31% of the gross P&L (21% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.33% against 2.40%).
- Against the market: long side 0.47% a year (Sharpe 0.19), short side 1.91% (Sharpe 0.75; positive = its names lagged the market); long share 20%. Raw: long 7.45%, short -5.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.14% | 0.80 | 0.27 |
| mid | 7% | 0.18% | 0.12 | 0.29 |
| high | 45% | 1.09% | 0.73 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PAY@2005-04-29 | PAY | 0.157% | 6.5% | 440 |
| GCO@2004-01-02 | GCO | -0.130% | -5.4% | 714 |
| ZUMZ@2005-05-06 | ZUMZ | -0.092% | -3.8% | 656 |
| VRA@2010-10-21 | VRA | -0.088% | -3.7% | 493 |
| PDCO@2004-01-02 | PDCO | 0.083% | 3.4% | 715 |
| SFIX@2017-11-17 | SFIX | 0.082% | 3.4% | 171 |
| ACN@2004-01-02 | ACN | -0.081% | -3.4% | 766 |
| SPLK@2012-04-19 | SPLK | -0.080% | -3.4% | 619 |
| CPB@2004-01-02 | CPB | 0.080% | 3.3% | 761 |
| SCHN@2004-01-02 | SCHN | -0.079% | -3.3% | 694 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.03047 | -26.4% | 0.8035% | 3.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02776 | 27.8% | -0.7713% | -3.2% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.03223 | -22.4% | 0.7219% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00386 | 151.2% | 0.5835% | 2.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.02587 | 20.1% | -0.5186% | -2.2% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01699 | 28.6% | -0.4861% | -2.0% |  |
| 2016-01-25 | MON@2004-01-02 | MON | 0.08685 | -5.0% | -0.4301% | -1.8% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.03452 | 12.1% | -0.4185% | -1.7% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.04176 | 8.9% | 0.3710% | 1.5% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.01925 | -19.2% | 0.3706% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.08 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **80,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
