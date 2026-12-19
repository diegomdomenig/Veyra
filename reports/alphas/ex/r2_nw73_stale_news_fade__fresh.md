# r2_nw73_stale_news_fade__fresh

Contrast leg: +z[k] on events with ST <= 0.2 (fresh news continues; variant d).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 46% / 16% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.35 |
| residual Sharpe after momentum and reversal | 0.96 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.44 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.65 | 0.10 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.17 |
| Sharpe, gross, best-net half-life | 0.27 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.96** | 0.01 | -0.53 | 0.19 |
| unsmoothed (h0) | 0.42 | 0.81 | 0.00 | -0.72 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.16 | 0.04 | 0.05 | -0.01 | -0.06 | 0.31 | 0.11 | 0.15 | 0.18 | -0.13 | -0.17 | -0.14 | -0.13 | 0.11 | 0.16 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.42 | -7.60% | 10.08% | 80.0% |
| 2 | -0.56 | 0.53 | -2.57% | 4.75% | 37.7% |
| 5 | -0.46 | 0.43 | -1.55% | 2.77% | 22.0% |
| 10 | -0.40 | 0.33 | -1.09% | 1.74% | 13.8% |
| 20 | -0.28 | 0.31 | -0.64% | 1.09% | 8.7% |
| 40 | -0.23 | 0.25 | -0.47% | 0.75% | 6.0% |
| 60 | -0.17 | 0.27 | -0.34% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.03 | -0.00 | -0.01 | -0.09 | -0.03 | -0.04 | -0.00 | -0.02 | -0.04 | -0.02 | 0.00 | 0.04 | 0.00 | 0.02 | 0.00 | -0.02 | -0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.88 | 0.46 | 1.39 | -0.59 | -0.04 | -0.54 |
| 2013 | 0.01 | 0.13 | -1.48 | 0.09 | -2.28 | 1.91 | 1.42 |
| 2014 | -0.05 | 0.63 | -0.96 | 1.51 | -0.95 | 0.44 | -0.11 |
| 2015 | 0.15 | 0.26 | -1.02 | 0.20 | -1.87 | 0.53 | 0.08 |
| 2016 | 0.02 | 0.87 | -0.36 | 0.12 | -1.83 | -1.62 | -2.21 |
| 2017 | -0.14 | -1.01 | -2.36 | -1.11 | -2.98 | 0.70 | 0.27 |
| 2018 | -0.16 | 0.88 | -0.37 | 0.55 | -1.26 | 0.51 | 0.05 |
| 2019 | 0.04 | 0.61 | -0.50 | 0.31 | -1.30 | 0.51 | 0.08 |
| 2020 | 0.13 | -0.15 | -0.80 | -0.38 | -1.24 | -1.13 | -1.47 |
| 2021 | 0.10 | 1.53 | 0.71 | 2.34 | 0.96 | 1.33 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: 117% of the gross P&L (46% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.65% against 2.43%).
- Against the market: long side 1.11% a year (Sharpe 0.30), short side 1.32% (Sharpe 0.34; positive = its names lagged the market); long share 46%. Raw: long 8.97%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.63% | 0.28 | 0.16 |
| mid | 48% | 1.16% | 0.39 | 0.27 |
| high | 27% | 0.65% | 0.23 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.199% | 8.2% | 2448 |
| ALNY@2004-05-28 | ALNY | 0.193% | 7.9% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.192% | 7.9% | 422 |
| AIMT@2015-08-06 |  | -0.182% | -7.5% | 688 |
| CCXI@2012-02-08 | CCXI | -0.180% | -7.4% | 409 |
| CYRX@2015-07-24 | CYRX | 0.177% | 7.3% | 586 |
| SGMO@2004-01-02 | SGMO | -0.157% | -6.5% | 1735 |
| ARCT@2017-11-16 | ARCT | 0.155% | 6.3% | 311 |
| HXM@2004-06-29 | HXM | -0.153% | -6.3% | 38 |
| AER@2006-11-21 | AER | 0.152% | 6.2% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01917 | 96.0% | -1.8395% | -7.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02527 | 68.1% | 1.7199% | 7.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00879 | 171.6% | -1.5076% | -6.2% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.04201 | 27.9% | 1.1740% | 4.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01104 | 99.8% | -1.1013% | -4.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.01254 | -84.5% | -1.0604% | -4.4% | yes |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | 0.03552 | -29.3% | -1.0390% | -4.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.02052 | 48.9% | -1.0032% | -4.1% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | -0.02463 | -39.2% | 0.9652% | 4.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00785 | 121.7% | 0.9544% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 78% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 3.32% against 2.73%).
- Against the market: long side 1.19% a year (Sharpe 0.25), short side 1.56% (Sharpe 0.30; positive = its names lagged the market); long share 43%. Raw: long 8.99%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.56% | -0.17 | 0.15 |
| mid | 54% | 1.49% | 0.35 | 0.26 |
| high | 66% | 1.81% | 0.47 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.499% | -18.3% | 21 |
| ALNY@2004-05-28 | ALNY | 0.317% | 11.6% | 284 |
| AVII@2004-01-02 | SRPT | 0.309% | 11.3% | 235 |
| CYRX@2015-07-24 | CYRX | 0.293% | 10.7% | 30 |
| SGMO@2004-01-02 | SGMO | -0.285% | -10.4% | 95 |
| FB@2012-05-18 | FB | -0.249% | -9.1% | 1149 |
| F@2004-01-02 | F | -0.249% | -9.1% | 941 |
| AMD@2004-01-02 | AMD | 0.242% | 8.9% | 461 |
| HTI@2004-11-01 | HALO | 0.240% | 8.8% | 224 |
| PLUG@2004-01-02 | PLUG | 0.235% | 8.6% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.02706 | 171.6% | -4.6434% | -17.0% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.06885 | -38.4% | -2.6432% | -9.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03672 | 68.1% | 2.4993% | 9.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02243 | 99.8% | -2.2382% | -8.2% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.10517 | 18.7% | 1.9617% | 7.2% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.05939 | 27.9% | 1.6595% | 6.1% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.03375 | 48.9% | -1.6501% | -6.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.01267 | 124.5% | -1.5772% | -5.8% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.03868 | -40.1% | 1.5517% | 5.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.02596 | -59.5% | -1.5455% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.13 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **83,505**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
