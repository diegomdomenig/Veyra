# r2_fc31_cfo_resid_10q__vs

The main sized by inverse volatility.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.28 / 1.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 21% / 1% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.36 |
| IC t-stat (Newey-West, 10 lags) | 6.26 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 4.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.30 | 1.02 |
| residual Sharpe after momentum and reversal | 1.28 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.03 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 6.26 | 6.17 |
| P&L t-stat, gross, unsmoothed | 4.01 | 3.09 |
| Sharpe, gross, best-net half-life | 0.65 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.30 | **1.28** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 1.30 | 1.28 | 0.04 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.00 | -0.02 | 0.00 | -0.13 | 0.31 | 0.00 | 0.05 | 0.07 | -0.06 | -0.10 | 0.01 | -0.06 | 0.17 | 0.14 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 1.30 | -0.90% | 3.43% | 27.2% |
| 2 | -0.83 | 0.59 | -1.36% | 2.07% | 16.4% |
| 5 | -0.77 | 0.50 | -0.96% | 1.34% | 10.6% |
| 10 | -0.44 | 0.67 | -0.44% | 0.87% | 6.9% |
| 20 | -0.29 | 0.59 | -0.29% | 0.61% | 4.9% |
| 40 | -0.08 | 0.66 | -0.08% | 0.51% | 4.0% |
| 60 | -0.03 | 0.65 | -0.03% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.20 | 0.19 | 0.18 | 0.18 | 0.16 | 0.15 | 0.14 | 0.14 | 0.15 | 0.12 | 0.10 | 0.11 | 0.13 | 0.10 | 0.14 | 0.13 | 0.12 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.01 | 0.29 | 2.01 | 0.29 | 1.75 | 1.14 |
| 2013 | 0.44 | 0.39 | -1.79 | 0.39 | -1.79 | 0.67 | -0.28 |
| 2014 | 0.34 | 0.73 | -1.30 | 0.73 | -1.30 | 1.02 | 0.18 |
| 2015 | 0.32 | 2.29 | -0.01 | 2.29 | -0.01 | 2.01 | 1.15 |
| 2016 | 0.43 | 2.12 | 0.35 | 2.12 | 0.35 | 0.72 | -0.15 |
| 2017 | 0.50 | 2.70 | 0.72 | 2.70 | 0.72 | 0.19 | -0.53 |
| 2018 | 0.22 | 1.22 | -0.63 | 1.22 | -0.63 | 2.78 | 2.05 |
| 2019 | 0.33 | 0.12 | -1.76 | 0.12 | -1.76 | -1.55 | -2.34 |
| 2020 | 0.03 | 1.27 | 0.17 | 1.27 | 0.17 | -2.16 | -2.62 |
| 2021 | 0.38 | 0.76 | -0.95 | 0.76 | -0.95 | 3.19 | 2.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.30

- Top 1% of name-days: 33% of the gross P&L (21% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.75% against 2.77%).
- Against the market: long side 0.59% a year (Sharpe 0.23), short side 2.14% (Sharpe 0.86; positive = its names lagged the market); long share 22%. Raw: long 7.68%, short -4.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.22% | 0.91 | 0.26 |
| mid | -2% | -0.05% | -0.04 | 0.29 |
| high | 58% | 1.59% | 1.12 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COST@2004-01-02 | COST | 0.109% | 3.9% | 572 |
| PDCO@2004-01-02 | PDCO | 0.105% | 3.8% | 730 |
| ACN@2004-01-02 | ACN | -0.102% | -3.7% | 769 |
| DRI@2004-01-02 | DRI | -0.095% | -3.4% | 673 |
| SFIX@2017-11-17 | SFIX | 0.088% | 3.2% | 171 |
| SPLK@2012-04-19 | SPLK | -0.088% | -3.2% | 619 |
| IHS@2005-11-11 | INFO | -0.087% | -3.1% | 308 |
| RAD@2004-01-02 | RAD | 0.087% | 3.1% | 376 |
| HRL@2004-01-02 | HRL | 0.083% | 3.0% | 752 |
| MU@2004-01-02 | MU | -0.082% | -2.9% | 740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04764 | 12.2% | 0.5832% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00349 | 151.2% | 0.5274% | 1.9% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01274 | 38.4% | 0.4891% | 1.8% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01725 | 27.1% | 0.4673% | 1.7% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.04647 | 8.9% | 0.4128% | 1.5% |  |
| 2017-09-29 | CMTL@2004-01-02 | CMTL | 0.02488 | 16.6% | 0.4126% | 1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00500 | 81.1% | -0.4058% | -1.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.01409 | 24.8% | 0.3497% | 1.3% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.02681 | -13.0% | -0.3474% | -1.3% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.01239 | 27.9% | 0.3456% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.23 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **73,495**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
