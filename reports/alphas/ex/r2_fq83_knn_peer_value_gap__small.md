# r2_fq83_knn_peer_value_gap__small

The main score outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / -2% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 7.2% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.56% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.64 |
| residual Sharpe after momentum and reversal | 0.84 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.60 |
| rank IC x 100 | -0.02 | -0.10 |
| IC t-stat | -0.32 | -1.19 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.93 |
| Sharpe, gross, best-net half-life | 0.62 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.34 |
| best-net half-life | 0 | 0 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.84** | -0.38 | 0.09 | 0.26 |
| unsmoothed (h0) | 0.62 | 0.84 | -0.38 | 0.09 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | -0.27 | -0.01 | 0.01 | -0.02 | -0.50 | -0.09 | -0.34 | 0.00 | 0.25 | 0.36 | 0.39 | 0.34 | -0.21 | 0.40 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.62 | 1.00% | 0.91% | 7.2% |
| 2 | 0.27 | 0.50 | 0.95% | 0.52% | 4.1% |
| 5 | 0.22 | 0.42 | 0.77% | 0.42% | 3.4% |
| 10 | 0.18 | 0.36 | 0.60% | 0.37% | 3.0% |
| 20 | 0.14 | 0.32 | 0.47% | 0.34% | 2.7% |
| 40 | 0.08 | 0.25 | 0.27% | 0.31% | 2.5% |
| 60 | 0.02 | 0.19 | 0.07% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.03 | -0.06 | -0.06 | -0.07 | -0.08 | -0.08 | -0.10 | -0.11 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.14 | -0.13 | -0.14 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.98 | 1.53 | 1.98 | 1.53 | 1.98 | 1.53 |
| 2013 | 0.11 | 0.17 | -0.32 | 0.17 | -0.32 | 0.17 | -0.32 |
| 2014 | 0.04 | 1.77 | 1.36 | 1.77 | 1.36 | 1.77 | 1.36 |
| 2015 | -0.32 | 0.38 | -0.01 | 0.38 | -0.01 | 0.38 | -0.01 |
| 2016 | 0.42 | 1.75 | 1.39 | 1.75 | 1.39 | 1.75 | 1.39 |
| 2017 | -0.24 | -0.45 | -0.80 | -0.45 | -0.80 | -0.45 | -0.80 |
| 2018 | -0.21 | -0.41 | -0.77 | -0.41 | -0.77 | -0.41 | -0.77 |
| 2019 | -0.36 | -0.43 | -0.74 | -0.43 | -0.74 | -0.43 | -0.74 |
| 2020 | -0.31 | 0.30 | 0.04 | 0.30 | 0.04 | 0.30 | 0.04 |
| 2021 | 0.24 | 1.57 | 1.31 | 1.57 | 1.31 | 1.57 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.10% against 2.16%).
- Against the market: long side 2.56% a year (Sharpe 0.83), short side -0.41% (Sharpe -0.13; positive = its names lagged the market); long share 119%. Raw: long 10.45%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.77% | 0.34 | 0.64 |
| mid | 57% | 1.23% | 0.60 | 0.33 |
| high | 7% | 0.15% | 0.19 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.231% | -10.7% | 541 |
| KLIC@2004-01-02 | KLIC | 0.145% | 6.7% | 2507 |
| NUVA@2004-05-13 | NUVA | 0.143% | 6.6% | 1580 |
| USNA@2004-01-02 | USNA | 0.134% | 6.2% | 2420 |
| COKE@2004-01-02 | COKE | 0.120% | 5.6% | 2422 |
| BLNK@2018-02-14 | BLNK | -0.117% | -5.4% | 313 |
| ZGNX@2010-11-23 | ZGNX | -0.117% | -5.4% | 287 |
| ZOLT@2004-01-02 |  | -0.113% | -5.3% | 543 |
| AAON@2004-01-02 | AAON | -0.109% | -5.0% | 2280 |
| ADS@2004-01-02 | ADS | 0.105% | 4.9% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00505 | 172.2% | -0.8700% | -4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00570 | 151.2% | -0.8622% | -4.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01901 | 38.4% | -0.7306% | -3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00629 | 68.6% | -0.4316% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00291 | 130.0% | 0.3789% | 1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00425 | 87.7% | 0.3725% | 1.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00487 | -73.9% | 0.3597% | 1.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00464 | 75.0% | -0.3476% | -1.6% |  |
| 2012-03-09 | JVA@2005-05-03 | JVA | -0.00973 | 35.0% | -0.3410% | -1.6% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00589 | -56.4% | 0.3319% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.08 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **80,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
