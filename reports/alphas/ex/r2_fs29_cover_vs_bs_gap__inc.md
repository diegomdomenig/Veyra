# r2_fs29_cover_vs_bs_gap__inc

Increase leg: -X where 0.3% < X < 5% (small unannounced issuance), 0 for other filers in the 42-session hold.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -343% / 23% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.58% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.23 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.20 | 0.13 |
| residual Sharpe after momentum and reversal | 0.26 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.28 |
| rank IC x 100 | 0.02 | 0.44 |
| IC t-stat | 0.14 | 2.96 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.43 |
| Sharpe, gross, best-net half-life | 0.15 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.26** | -0.18 | 0.05 | 0.06 |
| unsmoothed (h0) | 0.20 | 0.26 | -0.18 | 0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.25 | 0.00 | 0.04 | -0.10 | -0.35 | -0.00 | -0.32 | 0.07 | 0.23 | 0.29 | 0.31 | 0.30 | -0.30 | 0.28 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.20 | -1.71% | 2.11% | 16.7% |
| 2 | -0.64 | 0.05 | -1.91% | 1.80% | 14.3% |
| 5 | -0.55 | 0.11 | -1.47% | 1.52% | 12.1% |
| 10 | -0.47 | 0.04 | -1.13% | 0.98% | 7.8% |
| 20 | -0.16 | 0.14 | -0.39% | 0.47% | 3.7% |
| 40 | -0.13 | 0.15 | -0.30% | 0.40% | 3.2% |
| 60 | -0.13 | 0.15 | -0.29% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | -0.12 | -0.03 | -0.06 | -0.04 | -0.03 | -0.01 | -0.08 | -0.10 | -0.14 | -0.11 | -0.12 | -0.14 | -0.08 | -0.11 | -0.09 | -0.12 | -0.14 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.60 | -1.51 | -0.60 | -1.51 | 0.84 | 0.50 |
| 2013 | -0.40 | -1.01 | -1.85 | -1.01 | -1.85 | 0.20 | -0.16 |
| 2014 | -0.25 | -0.16 | -0.95 | -0.16 | -0.95 | -0.40 | -0.74 |
| 2015 | -0.38 | 0.37 | -0.31 | 0.37 | -0.31 | -0.32 | -0.61 |
| 2016 | 0.69 | 0.70 | -0.00 | 0.70 | -0.00 | 1.59 | 1.32 |
| 2017 | 0.44 | -1.31 | -2.24 | -1.31 | -2.24 | -0.88 | -1.19 |
| 2018 | 0.78 | 0.41 | -0.37 | 0.41 | -0.37 | 0.45 | 0.17 |
| 2019 | 0.41 | 1.02 | 0.23 | 1.02 | 0.23 | -0.14 | -0.39 |
| 2020 | -0.24 | -0.11 | -0.72 | -0.11 | -0.72 | -0.30 | -0.52 |
| 2021 | -0.57 | 1.57 | 0.98 | 1.57 | 0.98 | 0.49 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -343% of the gross P&L (23% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.45% against 0.65%).
- Against the market: long side 1.73% a year (Sharpe 0.60), short side -1.07% (Sharpe -0.28; positive = its names lagged the market); long share 265%. Raw: long 9.59%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.56% | 0.26 | 0.39 |
| mid | -42% | -0.27% | -0.13 | 0.36 |
| high | 56% | 0.36% | 0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.564% | 87.0% | 1493 |
| CVM@2004-01-02 | CVM | -0.216% | -33.4% | 205 |
| RARE@2014-01-31 | RARE | -0.164% | -25.3% | 1131 |
| LE@2014-04-07 | LE | 0.158% | 24.4% | 1055 |
| PLCE@2004-01-02 | PLCE | 0.156% | 24.1% | 1649 |
| PMTC@2004-01-02 | PTC | -0.155% | -24.0% | 1682 |
| RDYN@2006-06-28 | CSII | 0.154% | 23.7% | 1085 |
| AYI@2004-01-02 | AYI | -0.142% | -21.9% | 840 |
| CA@2004-01-02 |  | -0.140% | -21.7% | 1150 |
| NTLA@2016-05-06 | NTLA | -0.138% | -21.3% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02154 | 134.8% | 2.9039% | 44.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02732 | 72.5% | -1.9815% | -30.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.02515 | 67.9% | 1.7069% | 26.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01816 | 92.7% | 1.6840% | 26.0% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.04911 | -30.2% | 1.4827% | 22.9% |  |
| 2016-07-28 | TGI@2004-01-02 | TGI | -0.04940 | -23.9% | 1.1787% | 18.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.01926 | -60.0% | -1.1553% | -17.8% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.04891 | 23.6% | -1.1520% | -17.8% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03813 | 28.6% | -1.0909% | -16.9% |  |
| 2019-02-08 | ARWR@2004-09-03 | ARWR | -0.05634 | 17.7% | -0.9997% | -15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.13 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **10,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
