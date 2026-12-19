# r2_sh79_flow_in_constrained_names__in_cilo_xflow_w21

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_21(a) inside the bottom third of CI without its flow component (gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.86 |
| residual Sharpe after momentum and reversal | 1.00 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.89 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.82 | 1.64 |
| P&L t-stat, gross, unsmoothed | 3.72 | 2.70 |
| Sharpe, gross, best-net half-life | 0.92 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.00** | 0.02 | 0.05 | 0.04 |
| unsmoothed (h0) | 1.15 | 1.00 | 0.02 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.07 | -0.04 | 0.03 | -0.01 | -0.03 | -0.18 | -0.05 | 0.11 | -0.00 | 0.03 | 0.07 | 0.02 | -0.03 | 0.07 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 1.15 | -1.06% | 2.16% | 17.1% |
| 2 | -0.34 | 1.05 | -0.40% | 1.37% | 10.8% |
| 5 | -0.19 | 0.98 | -0.22% | 1.11% | 8.8% |
| 10 | 0.00 | 1.02 | 0.00% | 0.93% | 7.4% |
| 20 | 0.15 | 1.04 | 0.17% | 0.77% | 6.1% |
| 40 | 0.20 | 0.97 | 0.23% | 0.63% | 5.0% |
| 60 | 0.20 | 0.92 | 0.23% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.10 | 0.06 | 0.05 | 0.06 | 0.06 | 0.08 | 0.06 | 0.04 | 0.06 | 0.05 | 0.05 | 0.08 | 0.06 | 0.08 | 0.07 | 0.04 | 0.02 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.10 | -0.14 | 2.10 | -0.14 | 1.74 | 0.97 |
| 2013 | 0.30 | 2.78 | -0.15 | 2.78 | -0.15 | 1.57 | 0.63 |
| 2014 | 0.24 | 1.53 | -0.83 | 1.53 | -0.83 | 0.86 | -0.02 |
| 2015 | -0.05 | 0.48 | -1.82 | 0.48 | -1.82 | 1.04 | 0.31 |
| 2016 | 0.00 | 1.09 | -0.87 | 1.09 | -0.87 | 1.39 | 0.60 |
| 2017 | 0.04 | 1.97 | -0.36 | 1.97 | -0.36 | -0.21 | -1.02 |
| 2018 | 0.04 | 1.18 | -1.12 | 1.18 | -1.12 | 0.57 | -0.20 |
| 2019 | 0.19 | 0.88 | -1.13 | 0.88 | -1.13 | 0.77 | 0.06 |
| 2020 | -0.01 | 0.05 | -1.26 | 0.05 | -1.26 | -0.30 | -0.78 |
| 2021 | -0.10 | 0.75 | -1.22 | 0.75 | -1.22 | 2.97 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.37% against 1.35%).
- Against the market: long side 1.52% a year (Sharpe 0.65), short side -0.19% (Sharpe -0.08; positive = its names lagged the market); long share 114%. Raw: long 9.40%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.75% | 0.87 | 0.34 |
| mid | 30% | 0.40% | 0.53 | 0.26 |
| high | 15% | 0.20% | 0.27 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.048% | -3.6% | 1829 |
| FLS@2004-01-02 | FLS | 0.046% | 3.4% | 890 |
| DXPE@2004-01-02 | DXPE | -0.046% | -3.4% | 863 |
| AMTD@2004-01-02 | AMTD | 0.045% | 3.3% | 1504 |
| ENSG@2007-11-09 | ENSG | 0.042% | 3.1% | 1743 |
| GCA@2005-09-23 | EVRI | 0.042% | 3.1% | 696 |
| MLI@2004-01-02 | MLI | -0.038% | -2.8% | 2280 |
| SEM@2009-09-25 | SEM | 0.037% | 2.8% | 808 |
| ARC@2004-02-12 | HTH | -0.037% | -2.8% | 1729 |
| MSA@2004-01-02 | MSA | 0.037% | 2.7% | 1835 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00354 | 66.0% | 0.2336% | 1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00278 | 83.0% | -0.2308% | -1.7% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00302 | 69.6% | -0.2102% | -1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00225 | 92.6% | -0.2087% | -1.6% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | 0.00329 | -45.4% | -0.1494% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00167 | 84.2% | -0.1402% | -1.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00275 | 44.0% | 0.1211% | 0.9% |  |
| 2015-08-04 | TNET@2014-03-27 | TNET | -0.00307 | -38.8% | 0.1190% | 0.9% |  |
| 2020-03-19 | QSII@2004-01-02 | NXGN | 0.00304 | 38.8% | 0.1181% | 0.9% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00195 | -60.5% | 0.1180% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.11 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **82,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
