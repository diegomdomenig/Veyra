# r2_fc12_expected_sue_next__lag4_w1

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 16% / -8% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.82 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 16.2% |
| cost-model cost a year | 8.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.65% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.98 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.91 | 0.88 |
| residual Sharpe after momentum and reversal | 0.91 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.98 |
| rank IC x 100 | 0.16 | 0.09 |
| IC t-stat | 1.80 | 0.99 |
| P&L t-stat, gross, unsmoothed | 2.82 | 2.67 |
| Sharpe, gross, best-net half-life | 0.89 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.91** | 0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.91 | 0.91 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.00 | -0.01 | -0.02 | -0.03 | 0.01 | 0.04 | -0.04 | 0.05 | 0.01 | -0.01 | -0.03 | 0.01 | -0.03 | 0.01 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.91 | -0.27% | 4.07% | 32.3% |
| 2 | 0.13 | 0.89 | 0.37% | 2.04% | 16.2% |
| 5 | 0.06 | 0.77 | 0.16% | 1.63% | 12.9% |
| 10 | -0.11 | 0.57 | -0.28% | 1.52% | 12.0% |
| 20 | -0.17 | 0.46 | -0.40% | 1.27% | 10.1% |
| 40 | -0.73 | -0.36 | -1.34% | 0.43% | 3.4% |
| 60 | -0.74 | -0.38 | -1.35% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.02 | 0.09 | 0.07 | 0.06 | -0.04 | 0.00 | -0.04 | -0.01 | -0.11 | -0.05 | -0.00 | 0.09 | 0.11 | 0.08 | 0.01 | -0.07 | -0.13 | -0.10 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 1.02 | 0.41 | 1.02 | 0.41 | 0.64 | 0.24 |
| 2013 | 0.10 | 0.18 | -0.66 | 0.18 | -0.66 | 1.55 | 0.77 |
| 2014 | -0.06 | -0.07 | -1.24 | -0.07 | -1.24 | 0.32 | -0.55 |
| 2015 | 0.08 | 2.21 | 1.10 | 2.21 | 1.10 | 1.57 | 0.69 |
| 2016 | -0.14 | -0.16 | -1.18 | -0.16 | -1.18 | 1.68 | 0.92 |
| 2017 | 0.74 | 1.81 | 0.70 | 1.81 | 0.70 | 1.65 | 0.85 |
| 2018 | -0.44 | -0.12 | -1.15 | -0.12 | -1.15 | 0.47 | -0.27 |
| 2019 | 0.25 | 1.75 | 0.69 | 1.75 | 0.69 | 1.14 | 0.34 |
| 2020 | 0.13 | 0.98 | 0.11 | 0.98 | 0.11 | -0.48 | -1.21 |
| 2021 | 0.49 | 1.61 | 0.71 | 1.61 | 0.71 | 0.44 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 17% of the gross P&L (16% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.87% against 3.88%).
- Against the market: long side 1.50% a year (Sharpe 0.42), short side 2.38% (Sharpe 0.67; positive = its names lagged the market); long share 39%. Raw: long 4.92%, short -1.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.73% | 0.58 | 0.09 |
| mid | 35% | 1.34% | 0.53 | 0.10 |
| high | 21% | 0.81% | 0.34 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.351% | -9.1% | 69 |
| ASPS@2009-08-10 | ASPS | -0.261% | -6.7% | 92 |
| TDSC@2004-01-02 | DDD | -0.178% | -4.6% | 92 |
| ATNX@2017-06-14 | ATNX | 0.169% | 4.4% | 7 |
| AEGR@2010-10-22 | AEGR | 0.156% | 4.0% | 31 |
| FGEN@2014-11-14 | FGEN | -0.156% | -4.0% | 36 |
| MANH@2004-01-02 | MANH | 0.153% | 4.0% | 79 |
| NPTN@2011-02-02 | NPTN | 0.149% | 3.8% | 38 |
| DEPO@2004-01-02 | DEPO | 0.146% | 3.8% | 40 |
| NVAX@2004-01-02 | NVAX | -0.143% | -3.7% | 26 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.05190 | -64.0% | -3.3219% | -8.6% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.06046 | -28.4% | -1.7172% | -4.4% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.03114 | -54.9% | 1.7088% | 4.4% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.04257 | 40.0% | -1.7021% | -4.4% |  |
| 2021-03-02 | FGEN@2014-11-14 | FGEN | 0.05893 | -24.7% | -1.4530% | -3.8% |  |
| 2015-05-12 | DEPO@2004-01-02 | DEPO | -0.08335 | -16.3% | 1.3591% | 3.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01466 | 87.7% | 1.2856% | 3.3% |  |
| 2018-03-02 | NKTR@2004-01-02 | NKTR | -0.05393 | 21.7% | -1.1685% | -3.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02694 | -39.7% | 1.0687% | 2.8% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.03163 | -33.1% | -1.0480% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.00 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **62,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
