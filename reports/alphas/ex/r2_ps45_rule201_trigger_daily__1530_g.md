# r2_ps45_rule201_trigger_daily__1530_g

__1530 gated: only event names are scored and neutralised among themselves (no hedge by the non-event names).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.21 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.10 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -224% / 28% / -32% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0115 / -2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 7.6% |
| cost-model cost a year | 7.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.09% / 0.82% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.02 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.59 |
| residual Sharpe after momentum and reversal | -0.21 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.01 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -0.93 | -0.98 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.92 |
| Sharpe, gross, best-net half-life | -0.07 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.06 | **-0.21** | -0.02 | 0.22 | 0.04 |
| unsmoothed (h0) | -0.41 | -0.44 | 0.04 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.09 | 0.06 | -0.05 | 0.01 | 0.12 | 0.01 | -0.21 | -0.01 | -0.04 | 0.08 | 0.04 | 0.05 | 0.06 | -0.03 | 0.08 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | -0.41 | -15.51% | 10.87% | 86.3% |
| 2 | -1.63 | -0.99 | -13.01% | 4.89% | 38.8% |
| 5 | -1.08 | -0.58 | -6.15% | 2.60% | 20.6% |
| 10 | -0.70 | -0.29 | -3.18% | 1.65% | 13.1% |
| 20 | -0.43 | -0.08 | -1.76% | 1.20% | 9.5% |
| 40 | -0.37 | -0.06 | -1.49% | 1.01% | 8.0% |
| 60 | -0.36 | -0.07 | -1.49% | 0.95% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.19 | -0.05 | 0.03 | -0.02 | -0.02 | 0.05 | -0.16 | -0.03 | 0.11 | -0.03 | -0.00 | -0.07 | 0.05 | 0.11 | 0.08 | 0.02 | -0.05 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.53 | -0.72 | -1.29 | -2.04 | -0.52 | -0.71 |
| 2013 | -0.03 | -0.52 | -0.86 | -1.43 | -2.07 | -0.26 | -0.59 |
| 2014 | -0.17 | -0.07 | -0.38 | -0.82 | -1.75 | -0.08 | -0.39 |
| 2015 | -0.04 | -2.01 | -2.38 | -1.32 | -2.34 | -2.09 | -2.43 |
| 2016 | 0.19 | 1.85 | 1.53 | 0.55 | -0.56 | 1.66 | 1.37 |
| 2017 | -0.19 | -1.42 | -1.74 | 0.72 | -0.29 | -1.43 | -1.73 |
| 2018 | -0.09 | -0.07 | -0.52 | -0.89 | -1.97 | -0.09 | -0.51 |
| 2019 | 0.06 | -0.31 | -0.71 | 1.05 | 0.01 | -0.33 | -0.71 |
| 2020 | -0.39 | 1.14 | 0.80 | -1.57 | -2.74 | 1.11 | 0.79 |
| 2021 | 0.09 | 0.48 | 0.21 | 0.86 | -0.23 | 0.43 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.06

- Top 1% of name-days: -224% of the gross P&L (28% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.35% against -0.23%).
- Against the market: long side -1.11% a year (Sharpe -0.20), short side 0.89% (Sharpe 0.19; positive = its names lagged the market); long share 514%. Raw: long 6.75%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 589% | -1.35% | -0.59 | 0.35 |
| mid | -419% | 0.96% | 0.34 | 0.37 |
| high | -71% | 0.16% | 0.08 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.294% | -128.0% | 2327 |
| MOXC@2016-11-15 | MOXC | -0.285% | 123.9% | 84 |
| BVSN@2004-01-02 | BVSN | -0.252% | 109.5% | 229 |
| CWEI@2004-01-02 |  | 0.244% | -106.3% | 1340 |
| CCw@2015-06-19 | CC | 0.239% | -104.1% | 1384 |
| LIVE@2008-02-01 | LIVE | 0.204% | -88.6% | 19 |
| NTE@2004-01-02 | NTP | -0.199% | 86.6% | 438 |
| NTLA@2016-05-06 | NTLA | -0.170% | 73.9% | 1048 |
| TKMR@2010-11-15 | ABUS | -0.159% | 69.3% | 441 |
| ROSG@2007-02-27 | ROSG | 0.156% | -67.8% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01696 | 199.7% | 3.3872% | -147.5% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.05929 | 41.2% | -2.4413% | 106.3% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.06659 | -35.6% | -2.3731% | 103.3% |  |
| 2016-07-06 | CCw@2015-06-19 | CC | 0.08986 | -22.5% | -2.0203% | 88.0% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | 0.09480 | -17.6% | -1.6637% | 72.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00513 | 295.4% | -1.5146% | 66.0% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | 0.08748 | 17.1% | 1.4936% | -65.0% |  |
| 2017-12-04 | ICHR@2016-12-09 | ICHR | 0.11247 | -10.8% | -1.2152% | 52.9% |  |
| 2012-08-02 | ROSG@2007-02-27 | ROSG | -0.05140 | -19.0% | 0.9759% | -42.5% |  |
| 2016-07-07 | CCw@2015-06-19 | CC | 0.08955 | 10.6% | 0.9513% | -41.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 28% of the gross P&L (18% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -5.09% against -4.53%).
- Against the market: long side -4.37% a year (Sharpe -0.37), short side -0.17% (Sharpe -0.02; positive = its names lagged the market); long share 96%. Raw: long -0.60%, short -3.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -4.35% | -0.60 | 0.16 |
| mid | -2% | 0.11% | 0.01 | 0.17 |
| high | 7% | -0.30% | -0.05 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 1.257% | -27.7% | 109 |
| OCGN@2019-09-30 | OCGN | -0.643% | 14.2% | 47 |
| GME@2004-01-02 | GME | 0.638% | -14.1% | 24 |
| ALLK@2018-07-19 | ALLK | 0.620% | -13.7% | 33 |
| ADPT@2014-06-25 | ADPT | -0.581% | 12.8% | 29 |
| MARA@2014-07-28 | MARA | 0.549% | -12.1% | 59 |
| HXM@2004-06-29 | HXM | -0.461% | 10.2% | 10 |
| WLL@2004-01-02 | WLL | -0.454% | 10.0% | 147 |
| CALA@2014-10-02 | CALA | -0.431% | 9.5% | 16 |
| DCPH@2017-09-28 | DCPH | 0.430% | -9.5% | 31 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.23614 | 44.4% | 10.4842% | -23.2% |  |
| 2020-11-03 | ALLK@2018-07-19 | ALLK | 0.46951 | 11.1% | 5.1948% | -11.5% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.05858 | 79.9% | 4.6836% | -10.3% |  |
| 2013-04-15 | HXM@2004-06-29 | HXM | 0.22446 | -19.5% | -4.3677% | 9.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.05489 | -68.0% | -3.7320% | 8.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.05119 | 70.5% | 3.6076% | -8.0% |  |
| 2021-12-03 | MARA@2014-07-28 | MARA | -0.23030 | -15.1% | 3.4872% | -7.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.05777 | -60.0% | 3.4663% | -7.7% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.06216 | -53.5% | -3.3272% | 7.3% |  |
| 2020-08-17 | BTAI@2018-03-08 | BTAI | 0.22846 | 13.6% | 3.0993% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **46,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
