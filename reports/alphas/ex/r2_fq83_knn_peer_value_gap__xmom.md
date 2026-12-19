# r2_fq83_knn_peer_value_gap__xmom

Rank of the main score less its fit on the rank of 12-1 momentum.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / -130% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.20 |
| residual Sharpe after momentum and reversal | 0.26 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.18 |
| rank IC x 100 | -0.23 | -0.39 |
| IC t-stat | -1.67 | -2.36 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.58 |
| Sharpe, gross, best-net half-life | 0.11 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.12 |
| best-net half-life | 2 | 2 |
| style R² | 0.49 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.26** | -0.18 | 0.09 | 0.14 |
| unsmoothed (h0) | 0.22 | 0.26 | -0.18 | 0.09 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.34 | -0.05 | 0.07 | -0.03 | -0.38 | -0.07 | -0.47 | 0.07 | 0.32 | 0.39 | 0.45 | 0.42 | -0.26 | 0.49 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.22 | -0.52% | 0.80% | 6.3% |
| 2 | -0.19 | 0.11 | -0.44% | 0.45% | 3.5% |
| 5 | -0.25 | 0.02 | -0.58% | 0.36% | 2.9% |
| 10 | -0.31 | -0.07 | -0.73% | 0.32% | 2.6% |
| 20 | -0.34 | -0.11 | -0.80% | 0.30% | 2.4% |
| 40 | -0.35 | -0.12 | -0.82% | 0.28% | 2.2% |
| 60 | -0.36 | -0.14 | -0.84% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.25 | -0.26 | -0.27 | -0.28 | -0.28 | -0.29 | -0.30 | -0.31 | -0.31 | -0.32 | -0.33 | -0.35 | -0.37 | -0.36 | -0.37 | -0.38 | -0.39 | -0.39 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.32 | 0.68 | 1.32 | 0.68 | 1.20 | 0.78 |
| 2013 | 0.38 | 1.33 | 0.74 | 1.33 | 0.74 | 1.20 | 0.80 |
| 2014 | 0.38 | 0.86 | 0.36 | 0.86 | 0.36 | 0.78 | 0.45 |
| 2015 | -0.51 | -0.05 | -0.67 | -0.05 | -0.67 | -0.24 | -0.64 |
| 2016 | 0.69 | 2.11 | 1.59 | 2.11 | 1.59 | 1.95 | 1.61 |
| 2017 | -0.55 | -0.98 | -1.49 | -0.98 | -1.49 | -1.10 | -1.44 |
| 2018 | -0.91 | -1.17 | -1.65 | -1.17 | -1.65 | -1.33 | -1.65 |
| 2019 | -1.25 | -1.66 | -2.22 | -1.66 | -2.22 | -1.65 | -2.01 |
| 2020 | -1.09 | -1.26 | -1.62 | -1.26 | -1.62 | -1.55 | -1.79 |
| 2021 | 0.30 | 1.90 | 1.65 | 1.90 | 1.65 | 1.86 | 1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.52% against 0.52%).
- Against the market: long side 1.13% a year (Sharpe 0.76), short side -0.60% (Sharpe -0.28; positive = its names lagged the market); long share 215%. Raw: long 9.01%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 0.74% | 0.68 | 0.33 |
| mid | -18% | -0.09% | -0.07 | 0.33 |
| high | -23% | -0.12% | -0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.120% | -22.9% | 544 |
| UBNT@2011-10-14 | UI | -0.068% | -13.1% | 2287 |
| TSLA@2010-06-29 | TSLA | -0.068% | -13.0% | 2477 |
| POOL@2004-01-02 | POOL | -0.063% | -12.1% | 2517 |
| AAON@2004-01-02 | AAON | -0.063% | -12.0% | 2455 |
| LULU@2007-07-30 | LULU | -0.061% | -11.7% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.060% | -11.5% | 2476 |
| CVNA@2017-04-28 | CVNA | -0.060% | -11.5% | 883 |
| EXAS@2004-01-02 | EXAS | -0.057% | -11.0% | 1868 |
| MPWR@2004-11-19 | MPWR | -0.057% | -10.9% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00330 | 151.2% | -0.4995% | -9.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00194 | 172.2% | -0.3345% | -6.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00222 | 99.8% | -0.2217% | -4.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2156% | 4.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00209 | 97.6% | -0.2039% | -3.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00228 | 85.3% | 0.1949% | 3.7% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00323 | -56.4% | 0.1822% | 3.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00232 | 75.0% | -0.1742% | -3.3% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00223 | -73.9% | 0.1647% | 3.2% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00392 | 38.4% | -0.1507% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.25 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **81,097**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
