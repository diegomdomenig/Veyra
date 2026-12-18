# r2_fc3_fund_breadth__disagree

The main score where its sign disagrees with the EPS SUE's (good breadth behind a weak headline and the reverse; names outside at 0).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 22% / 17% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.42 |
| residual Sharpe after momentum and reversal | 0.39 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.55 |
| rank IC x 100 | 0.12 | 0.11 |
| IC t-stat | 2.12 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.25 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.39** | 0.22 | 0.01 | 0.17 |
| unsmoothed (h0) | 0.38 | 0.26 | 0.21 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.09 | 0.07 | -0.05 | -0.01 | 0.35 | -0.03 | 0.30 | 0.03 | -0.28 | -0.21 | -0.24 | -0.16 | 0.40 | 0.28 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.38 | -0.53% | 1.42% | 11.3% |
| 2 | 0.03 | 0.43 | 0.10% | 0.91% | 7.2% |
| 5 | 0.13 | 0.47 | 0.39% | 0.73% | 5.8% |
| 10 | 0.17 | 0.48 | 0.48% | 0.61% | 4.8% |
| 20 | 0.20 | 0.48 | 0.53% | 0.50% | 3.9% |
| 40 | 0.26 | 0.52 | 0.64% | 0.40% | 3.2% |
| 60 | 0.26 | 0.52 | 0.63% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.11 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.15 | 0.14 | 0.15 | 0.15 | 0.16 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.19 | 0.89 | 0.11 | -0.61 | 1.19 | 0.89 |
| 2013 | -0.16 | -0.96 | -1.35 | -1.52 | -2.33 | -0.96 | -1.35 |
| 2014 | 0.18 | 0.79 | 0.43 | 1.28 | 0.52 | 0.79 | 0.43 |
| 2015 | 0.02 | 0.61 | 0.31 | 0.06 | -0.58 | 0.61 | 0.31 |
| 2016 | -0.12 | -1.50 | -1.73 | -2.01 | -2.53 | -1.50 | -1.73 |
| 2017 | 0.24 | 3.89 | 3.65 | 2.14 | 1.60 | 3.89 | 3.65 |
| 2018 | 0.39 | 1.14 | 0.84 | 1.51 | 0.90 | 1.14 | 0.84 |
| 2019 | 0.10 | -0.93 | -1.28 | 0.71 | 0.02 | -0.93 | -1.28 |
| 2020 | 0.34 | 0.69 | 0.50 | 1.02 | 0.62 | 0.69 | 0.50 |
| 2021 | 0.21 | 0.07 | -0.12 | 0.30 | -0.11 | 0.07 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 40% of the gross P&L (22% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.21% against 1.25%).
- Against the market: long side 0.75% a year (Sharpe 0.38), short side 0.48% (Sharpe 0.28; positive = its names lagged the market); long share 61%. Raw: long 8.63%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.16% | 0.12 | 0.29 |
| mid | 81% | 1.01% | 0.73 | 0.33 |
| high | 6% | 0.08% | 0.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.265% | -21.3% | 2258 |
| NVAX@2004-01-02 | NVAX | 0.230% | 18.4% | 469 |
| CPE@2004-01-02 | CPE | 0.169% | 13.6% | 292 |
| UBNT@2011-10-14 | UI | -0.114% | -9.2% | 2300 |
| DXCM@2005-04-14 | DXCM | 0.108% | 8.6% | 2432 |
| ZGNX@2010-11-23 | ZGNX | 0.096% | 7.7% | 1574 |
| PLUG@2004-01-02 | PLUG | -0.085% | -6.8% | 414 |
| FLGT@2016-09-29 | FLGT | 0.081% | 6.5% | 442 |
| CLVS@2011-11-16 | CLVS | -0.077% | -6.2% | 690 |
| NTLA@2016-05-06 | NTLA | 0.073% | 5.8% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00541 | 172.2% | 0.9321% | 7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00499 | 134.8% | -0.6731% | -5.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00611 | 103.9% | -0.6353% | -5.1% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00955 | -50.3% | 0.4807% | 3.9% |  |
| 2014-11-07 | ECOM@2013-05-23 | ECOM | -0.01016 | 46.3% | -0.4706% | -3.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00490 | 92.7% | -0.4545% | -3.6% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00748 | -57.8% | 0.4323% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00253 | 168.1% | 0.4259% | 3.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.01062 | 37.1% | -0.3945% | -3.2% |  |
| 2014-10-08 | ARWR@2004-09-03 | ARWR | -0.00866 | -43.8% | 0.3794% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.29% against 1.15%).
- Against the market: long side 0.78% a year (Sharpe 0.32), short side 0.37% (Sharpe 0.17; positive = its names lagged the market); long share 68%. Raw: long 8.65%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.57% | 0.33 | 0.30 |
| mid | 64% | 0.73% | 0.40 | 0.33 |
| high | -14% | -0.16% | -0.09 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.388% | -33.9% | 475 |
| NVAX@2004-01-02 | NVAX | 0.303% | 26.5% | 367 |
| ZGNX@2010-11-23 | ZGNX | 0.142% | 12.4% | 588 |
| CLVS@2011-11-16 | CLVS | -0.126% | -11.0% | 209 |
| SM@2004-01-02 | SM | -0.113% | -9.9% | 412 |
| RUBI@2014-04-02 | MGNI | -0.102% | -8.9% | 135 |
| CPE@2004-01-02 | CPE | 0.101% | 8.9% | 129 |
| ATRO@2004-01-02 | ATRO | 0.093% | 8.1% | 423 |
| TTPH@2013-03-20 | TTPH | 0.092% | 8.1% | 140 |
| UBNT@2011-10-14 | UI | -0.091% | -8.0% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00761 | 172.2% | 1.3106% | 11.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00848 | 134.8% | -1.1432% | -10.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00864 | 92.7% | -0.8012% | -7.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00697 | 103.9% | -0.7245% | -6.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00654 | 95.9% | -0.6275% | -5.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00957 | -57.8% | 0.5527% | 4.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00805 | 67.9% | -0.5466% | -4.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00807 | 62.9% | 0.5082% | 4.4% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.01014 | 49.8% | -0.5056% | -4.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00825 | -60.0% | 0.4952% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.17 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **58,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
