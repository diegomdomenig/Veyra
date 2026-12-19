# r2_an79_sr_confirmed_move__z2_s2_conf

Confirmed leg of z2_s2: x = s min(conf, 5) / 2 where conf >= 2 (|z[d]| >= 2), DECAY(x, d+2, 21).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.40 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.53 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 27% / 35% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / -0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.40 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.19 | 0.11 |
| residual Sharpe after momentum and reversal | 0.40 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.43 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 2.99 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.38 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.26 |
| best-net half-life | 40 | 40 |
| style R² | 0.39 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.52 | **0.40** | 0.57 | -0.04 | 0.38 |
| unsmoothed (h0) | 0.19 | 0.18 | 0.40 | -0.20 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.13 | 0.05 | -0.03 | -0.02 | 0.59 | 0.00 | 0.24 | 0.13 | -0.25 | -0.27 | -0.22 | -0.21 | 0.22 | 0.39 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.19 | -2.40% | 3.51% | 27.8% |
| 2 | -0.45 | -0.07 | -2.86% | 2.18% | 17.3% |
| 5 | -0.44 | -0.12 | -2.40% | 1.51% | 12.0% |
| 10 | -0.18 | 0.09 | -0.86% | 1.06% | 8.4% |
| 20 | 0.17 | 0.39 | 0.75% | 0.73% | 5.8% |
| 40 | 0.33 | 0.52 | 1.39% | 0.54% | 4.3% |
| 60 | 0.23 | 0.42 | 0.85% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.15 | 0.12 | 0.11 | 0.09 | 0.05 | 0.06 | -0.00 | -0.03 | -0.04 | 0.05 | 0.07 | 0.04 | 0.05 | 0.02 | -0.01 | -0.01 | 0.05 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.39 | 0.14 | -1.25 | -2.01 | 0.39 | 0.14 |
| 2013 | 0.17 | 1.00 | 0.73 | 0.58 | -0.06 | 1.00 | 0.73 |
| 2014 | 0.14 | 1.57 | 1.32 | -0.34 | -0.95 | 1.57 | 1.32 |
| 2015 | 0.15 | 0.72 | 0.53 | 1.39 | 0.79 | 0.72 | 0.53 |
| 2016 | 0.21 | -1.20 | -1.40 | 0.04 | -0.44 | -1.20 | -1.40 |
| 2017 | 0.43 | 0.95 | 0.81 | -0.19 | -0.48 | 0.95 | 0.81 |
| 2018 | 0.02 | 2.02 | 1.85 | 0.80 | 0.09 | 2.02 | 1.85 |
| 2019 | 0.21 | -1.47 | -1.68 | -0.07 | -0.61 | -1.47 | -1.68 |
| 2020 | 0.26 | -0.09 | -0.26 | 0.87 | 0.35 | -0.09 | -0.26 |
| 2021 | 0.29 | 1.42 | 1.25 | -0.02 | -0.49 | 1.42 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.52

- Top 1% of name-days: -38% of the gross P&L (27% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.17% against 2.17%).
- Against the market: long side 2.18% a year (Sharpe 0.59), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 10.13%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.29% | 1.02 | 0.10 |
| mid | -8% | -0.17% | -0.08 | 0.26 |
| high | 49% | 1.06% | 0.34 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANET@2014-06-06 | ANET | 0.229% | 10.5% | 1108 |
| QDEL@2004-01-02 | QDEL | 0.227% | 10.4% | 1112 |
| LNKD@2011-05-19 |  | -0.220% | -10.1% | 980 |
| NVDA@2004-01-02 | NVDA | 0.205% | 9.4% | 2434 |
| SAGE@2014-07-18 | SAGE | 0.200% | 9.2% | 1040 |
| AVII@2004-01-02 | SRPT | -0.177% | -8.1% | 2160 |
| STX@2004-01-02 | STX | -0.170% | -7.8% | 2507 |
| PTCT@2013-06-20 | PTCT | 0.168% | 7.7% | 1242 |
| TDSC@2004-01-02 | DDD | 0.150% | 6.9% | 1357 |
| APC@2004-01-02 |  | 0.147% | 6.8% | 1787 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-18 | QDEL@2004-01-02 | QDEL | 0.10309 | 14.2% | 1.4682% | 6.8% |  |
| 2017-08-22 | DSW@2005-06-29 | DSW | 0.07893 | 17.5% | 1.3784% | 6.3% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01736 | 70.0% | 1.2159% | 5.6% |  |
| 2018-02-07 | MTSI@2012-03-15 | MTSI | -0.03083 | -36.7% | 1.1322% | 5.2% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01879 | -57.2% | 1.0760% | 5.0% |  |
| 2017-10-23 | STX@2004-01-02 | STX | -0.08021 | 12.6% | -1.0124% | -4.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02233 | -35.5% | 0.7928% | 3.7% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.01712 | -43.6% | -0.7469% | -3.4% |  |
| 2015-10-23 | GOOG@2004-08-19 | GOOG | 0.09677 | 7.7% | 0.7455% | 3.4% |  |
| 2015-08-26 | GOOG@2004-08-19 | GOOG | 0.09168 | 8.0% | 0.7334% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -144% of the gross P&L (16% of the absolute contributions); top 10 names: -114%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.53% against 1.32%).
- Against the market: long side 1.96% a year (Sharpe 0.36), short side -0.64% (Sharpe -0.12; positive = its names lagged the market); long share 149%. Raw: long 9.70%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.49% | 0.20 | 0.08 |
| mid | -37% | -0.48% | -0.13 | 0.21 |
| high | 99% | 1.31% | 0.24 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.657% | -49.8% | 21 |
| AVII@2004-01-02 | SRPT | -0.585% | -44.4% | 397 |
| PCG@2004-01-02 | PCG | -0.496% | -37.6% | 114 |
| LBIO@2015-02-26 | IOVA | -0.407% | -30.9% | 65 |
| FNSR@2004-01-02 | FNSR | 0.323% | 24.5% | 89 |
| FSLR@2006-11-17 | FSLR | 0.321% | 24.4% | 229 |
| ALNY@2004-05-28 | ALNY | -0.306% | -23.2% | 128 |
| PLUG@2004-01-02 | PLUG | 0.294% | 22.3% | 42 |
| URBN@2004-01-02 | URBN | 0.294% | 22.3% | 269 |
| ORCL@2004-01-02 | ORCL | -0.281% | -21.3% | 284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.13859 | 35.6% | -4.9407% | -37.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.05571 | 74.6% | -4.1556% | -31.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.07922 | -40.7% | 3.2217% | 24.5% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | 0.13013 | 22.3% | 2.9055% | 22.1% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.03937 | -52.4% | -2.0613% | -15.6% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.05349 | -38.1% | -2.0352% | -15.5% |  |
| 2021-01-04 | ARCT@2017-11-16 | ARCT | -0.14573 | 12.7% | -1.8544% | -14.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.02430 | 70.0% | 1.7024% | 12.9% |  |
| 2016-09-20 | AERI@2013-10-25 | AERI | 0.12864 | 13.1% | 1.6815% | 12.8% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.08151 | 18.7% | -1.5234% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.12 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **94,831**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
