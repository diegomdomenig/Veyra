# r2_in1_buy_scaled__in

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 40 sessions, ranked among the names with a live purchase only (does the scaled size order buyers?).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.06 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 487% / 12% / -728% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.11 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.07 |
| residual Sharpe after momentum and reversal | -0.02 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.04 |
| rank IC x 100 | -0.07 | -0.11 |
| IC t-stat | -1.62 | -1.98 |
| P&L t-stat, gross, unsmoothed | -0.10 | 0.22 |
| Sharpe, gross, best-net half-life | -0.07 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.03 | **-0.02** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.03 | -0.02 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.02 | -0.01 | 0.02 | 0.09 | -0.12 | -0.08 | -0.07 | 0.01 | 0.09 | 0.08 | 0.03 | 0.16 | -0.04 | 0.06 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.03 | -3.06% | 2.70% | 21.4% |
| 2 | -0.78 | -0.18 | -2.51% | 1.69% | 13.4% |
| 5 | -0.66 | -0.17 | -2.00% | 1.23% | 9.7% |
| 10 | -0.58 | -0.16 | -1.62% | 0.91% | 7.2% |
| 20 | -0.51 | -0.15 | -1.31% | 0.67% | 5.3% |
| 40 | -0.45 | -0.13 | -1.06% | 0.50% | 4.0% |
| 60 | -0.38 | -0.07 | -0.84% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.11 | -0.09 | -0.07 | -0.06 | -0.04 | -0.03 | -0.03 | -0.03 | -0.06 | -0.03 | -0.07 | -0.10 | -0.11 | -0.09 | -0.06 | -0.06 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.84 | -0.21 | 0.84 | -0.21 | 0.72 | 0.39 |
| 2013 | 0.21 | 0.74 | -0.04 | 0.74 | -0.04 | -0.50 | -0.76 |
| 2014 | -0.21 | -1.12 | -2.04 | -1.12 | -2.04 | -0.64 | -1.00 |
| 2015 | -0.36 | -0.93 | -1.85 | -0.93 | -1.85 | -2.23 | -2.56 |
| 2016 | 0.03 | 0.69 | -0.07 | 0.69 | -0.07 | 1.51 | 1.21 |
| 2017 | 0.07 | 0.51 | -0.37 | 0.51 | -0.37 | -2.41 | -2.75 |
| 2018 | -0.04 | -0.74 | -1.70 | -0.74 | -1.70 | -0.20 | -0.57 |
| 2019 | -0.09 | 0.63 | -0.26 | 0.63 | -0.26 | 3.12 | 2.80 |
| 2020 | -0.01 | -0.36 | -1.07 | -0.36 | -1.07 | 0.20 | -0.06 |
| 2021 | -0.11 | -0.68 | -1.52 | -0.68 | -1.52 | -0.50 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.03

- Top 1% of name-days: 487% of the gross P&L (12% of the absolute contributions); top 10 names: -728%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.20% against -0.11%).
- Against the market: long side 0.18% a year (Sharpe 0.05), short side -0.31% (Sharpe -0.08; positive = its names lagged the market); long share -148%. Raw: long 8.08%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -389% | 0.43% | 0.18 | 0.34 |
| mid | 672% | -0.75% | -0.32 | 0.33 |
| high | -183% | 0.20% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.249% | -223.7% | 459 |
| MNK@2013-07-01 | MNK | 0.237% | -212.2% | 713 |
| HTI@2004-11-01 | HALO | 0.175% | -157.4% | 369 |
| KOD@2018-10-04 | KOD | 0.168% | -150.8% | 152 |
| NVAX@2004-01-02 | NVAX | -0.156% | 139.7% | 131 |
| MTDR@2012-02-02 | MTDR | -0.153% | 137.6% | 1032 |
| AXK@2004-01-02 | AXDX | 0.152% | -136.7% | 530 |
| ZONA@2004-01-02 | RPRX | -0.149% | 133.5% | 153 |
| MDCO@2004-01-02 | MDCO | 0.147% | -132.1% | 360 |
| OPK@2007-06-13 | OPK | 0.140% | -125.6% | 1272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.03316 | -64.0% | 2.1228% | -190.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.02114 | 76.3% | -1.6135% | 144.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00641 | 146.0% | -0.9366% | 84.1% |  |
| 2015-07-24 | SPNC@2004-01-02 | SPNC | -0.02686 | -34.4% | 0.9226% | -82.8% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.02405 | -34.4% | 0.8285% | -74.4% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.01444 | -55.8% | 0.8049% | -72.3% |  |
| 2017-02-16 | SYNT@2004-01-02 | SYNT | -0.04583 | -17.4% | 0.7996% | -71.8% |  |
| 2020-11-09 | BHL@2004-01-02 | BHLB | -0.03484 | 21.2% | -0.7398% | 66.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00338 | 199.7% | 0.6755% | -60.6% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01565 | -39.2% | 0.6135% | -55.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.05 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **13,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
