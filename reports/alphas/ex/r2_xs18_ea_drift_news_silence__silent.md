# r2_xs18_ea_drift_news_silence__silent

SEC seasonal surprise S (mean cross-sectional z of a new eps_sue / revenue_sue, release-dated) from two sessions after the release, silent releases only (no non-LIST article in a, a+1), no multiplier; decayed over 40 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.22 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.31 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 36% / 69% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.42% / 1.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.39 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.12 | 0.05 |
| residual Sharpe after momentum and reversal | 0.22 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.37 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.29 | 1.52 |
| P&L t-stat, gross, unsmoothed | -0.39 | 0.16 |
| Sharpe, gross, best-net half-life | 0.31 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.31 | **0.22** | 0.31 | -0.04 | 0.12 |
| unsmoothed (h0) | -0.12 | -0.18 | 0.20 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.08 | 0.01 | -0.01 | 0.02 | 0.33 | 0.03 | 0.18 | 0.04 | -0.13 | -0.18 | -0.09 | -0.14 | 0.24 | 0.15 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.12 | -3.33% | 2.49% | 19.7% |
| 2 | -0.40 | -0.03 | -1.95% | 1.59% | 12.6% |
| 5 | -0.25 | 0.04 | -1.17% | 1.13% | 8.9% |
| 10 | 0.03 | 0.25 | 0.12% | 0.76% | 6.0% |
| 20 | 0.11 | 0.31 | 0.43% | 0.58% | 4.6% |
| 40 | 0.09 | 0.28 | 0.32% | 0.46% | 3.6% |
| 60 | 0.03 | 0.23 | 0.10% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.04 | 0.02 | 0.03 | 0.02 | 0.04 | 0.05 | 0.08 | 0.12 | 0.10 | 0.09 | 0.08 | 0.09 | 0.11 | 0.14 | 0.18 | 0.16 | 0.15 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -1.12 | -1.38 | 0.05 | -0.79 | -1.12 | -1.38 |
| 2013 | -0.08 | -0.65 | -0.94 | -0.68 | -1.54 | -0.65 | -0.94 |
| 2014 | -0.01 | 1.36 | 0.99 | -0.26 | -1.31 | 1.36 | 0.99 |
| 2015 | 0.15 | 0.65 | 0.39 | 0.47 | -0.16 | 0.65 | 0.39 |
| 2016 | 0.15 | -1.18 | -1.38 | -1.81 | -2.46 | -1.18 | -1.38 |
| 2017 | 0.40 | 0.75 | 0.51 | 1.57 | 0.94 | 0.75 | 0.51 |
| 2018 | 0.12 | 0.15 | -0.07 | 0.72 | 0.16 | 0.15 | -0.07 |
| 2019 | -0.12 | -1.52 | -1.74 | -0.32 | -0.98 | -1.52 | -1.74 |
| 2020 | 0.01 | 1.66 | 1.52 | 0.37 | 0.06 | 1.66 | 1.52 |
| 2021 | -0.08 | 1.59 | 1.45 | -1.17 | -1.47 | 1.59 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.31

- Top 1% of name-days: -20% of the gross P&L (36% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.23% against 1.26%).
- Against the market: long side -0.42% a year (Sharpe -0.13), short side 1.64% (Sharpe 0.49; positive = its names lagged the market); long share -35%. Raw: long 7.43%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.50 |
| mid | 32% | 0.40% | 0.17 | 0.33 |
| high | 70% | 0.88% | 0.43 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.374% | 29.6% | 159 |
| TWST@2018-10-31 | TWST | 0.368% | 29.1% | 414 |
| NVAX@2004-01-02 | NVAX | 0.307% | 24.3% | 673 |
| GHQ@2008-03-20 | IRDM | 0.233% | 18.4% | 1974 |
| APPY@2007-08-28 | RIOT | -0.216% | -17.1% | 293 |
| LINTA@2006-05-10 | QRTEA | -0.207% | -16.4% | 2497 |
| XBIT@2015-04-15 | XBIT | 0.181% | 14.3% | 200 |
| BKE@2004-01-02 | BKE | 0.180% | 14.3% | 2294 |
| PTLA@2013-05-22 |  | -0.177% | -14.0% | 1317 |
| LCI@2004-01-02 | LCI | -0.176% | -14.0% | 1352 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03329 | 64.9% | 2.1596% | 17.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.01243 | 130.0% | -1.6167% | -12.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.01819 | 71.5% | -1.2999% | -10.3% |  |
| 2016-05-06 | XENT@2014-07-24 | XENT | 0.03952 | -32.1% | -1.2687% | -10.1% |  |
| 2020-11-09 | STBA@2004-01-02 | STBA | -0.05924 | 19.2% | -1.1352% | -9.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.01639 | 66.3% | 1.0871% | 8.6% |  |
| 2021-07-26 | MARA@2014-07-28 | MARA | 0.05108 | 20.0% | 1.0240% | 8.1% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.03345 | 28.1% | -0.9389% | -7.4% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.02357 | 39.6% | 0.9334% | 7.4% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | 0.03764 | -24.1% | -0.9058% | -7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 252% of the gross P&L (19% of the absolute contributions); top 10 names: 245%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.72% against -0.63%).
- Against the market: long side -1.23% a year (Sharpe -0.31), short side 0.52% (Sharpe 0.12; positive = its names lagged the market); long share 173%. Raw: long 4.90%, short -5.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -242% | 1.52% | 0.39 | 0.45 |
| mid | 314% | -1.96% | -0.63 | 0.28 |
| high | 29% | -0.18% | -0.06 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.711% | 113.6% | 108 |
| TDCw@2007-09-12 | TDC | -0.405% | 64.7% | 80 |
| XBIT@2015-04-15 | XBIT | 0.331% | -52.9% | 149 |
| TWST@2018-10-31 | TWST | 0.326% | -52.1% | 40 |
| NTN@2004-01-02 | BTX | 0.311% | -49.6% | 30 |
| EEFT@2004-01-02 | EEFT | -0.311% | 49.6% | 633 |
| URBN@2004-01-02 | URBN | -0.281% | 44.9% | 520 |
| WMIH@2015-09-28 | COOP | -0.273% | 43.6% | 26 |
| LINTA@2006-05-10 | QRTEA | -0.269% | 42.9% | 926 |
| ATW@2004-01-02 | ATW | -0.254% | 40.6% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-22 | TDCw@2007-09-12 | TDC | -0.13435 | 26.6% | -3.5777% | 57.2% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.06286 | 39.6% | 2.4897% | -39.8% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | 0.17068 | -11.5% | -1.9603% | 31.3% |  |
| 2020-11-09 | FULT@2004-01-02 | FULT | 0.10223 | 18.8% | 1.9203% | -30.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.02464 | -69.6% | 1.7148% | -27.4% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.06093 | 28.1% | -1.7104% | 27.4% |  |
| 2021-04-22 | APPY@2007-08-28 | RIOT | 0.13435 | -11.7% | -1.5675% | 25.1% |  |
| 2021-04-19 | FMCI@2018-09-12 | TTCF | 0.13552 | -11.2% | -1.5174% | 24.3% |  |
| 2018-09-07 | APPY@2007-08-28 | RIOT | 0.05742 | -24.3% | -1.3951% | 22.3% |  |
| 2020-11-09 | EEFT@2004-01-02 | EEFT | -0.06505 | 21.2% | -1.3801% | 22.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.10 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **26,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
