# r2_in32_plan_stop__large

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 22% / 155% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0037 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -0.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.20 |
| residual Sharpe after momentum and reversal | 0.22 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.38 |
| rank IC x 100 | -0.14 | -0.29 |
| IC t-stat | -1.02 | -2.00 |
| P&L t-stat, gross, unsmoothed | 0.96 | 0.64 |
| Sharpe, gross, best-net half-life | 0.41 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.22** | 0.33 | 0.02 | 0.26 |
| unsmoothed (h0) | 0.30 | 0.11 | 0.35 | 0.02 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.21 | 0.04 | -0.02 | 0.04 | 0.46 | -0.04 | 0.46 | -0.02 | -0.40 | -0.37 | -0.36 | -0.37 | 0.36 | 0.47 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.30 | -0.11% | 0.81% | 6.5% |
| 2 | 0.02 | 0.29 | 0.05% | 0.59% | 4.7% |
| 5 | 0.02 | 0.26 | 0.07% | 0.49% | 3.9% |
| 10 | 0.02 | 0.25 | 0.07% | 0.43% | 3.4% |
| 20 | 0.06 | 0.27 | 0.17% | 0.38% | 3.0% |
| 40 | 0.16 | 0.36 | 0.46% | 0.34% | 2.7% |
| 60 | 0.21 | 0.41 | 0.61% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.15 | -0.15 | -0.15 | -0.15 | -0.18 | -0.18 | -0.16 | -0.16 | -0.16 | -0.17 | -0.17 | -0.19 | -0.18 | -0.18 | -0.17 | -0.19 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.27 | 0.03 | -0.17 | -0.56 | 0.27 | 0.03 |
| 2013 | 0.11 | 0.31 | 0.04 | 0.92 | 0.50 | 0.31 | 0.04 |
| 2014 | -0.41 | 1.13 | 0.87 | 1.04 | 0.64 | 1.13 | 0.87 |
| 2015 | -0.21 | 0.93 | 0.69 | 0.58 | 0.18 | 0.93 | 0.69 |
| 2016 | 0.84 | -1.96 | -2.15 | -1.14 | -1.49 | -1.96 | -2.15 |
| 2017 | -0.47 | 0.61 | 0.36 | 0.32 | -0.09 | 0.61 | 0.36 |
| 2018 | -0.23 | 2.02 | 1.81 | 1.75 | 1.38 | 2.02 | 1.81 |
| 2019 | -0.71 | 0.13 | -0.07 | -0.39 | -0.75 | 0.13 | -0.07 |
| 2020 | -0.37 | 2.02 | 1.87 | 1.73 | 1.48 | 2.02 | 1.87 |
| 2021 | 0.24 | -1.13 | -1.29 | -1.36 | -1.63 | -1.13 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: 127% of the gross P&L (22% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.46% against 1.18%).
- Against the market: long side 2.01% a year (Sharpe 0.46), short side -0.79% (Sharpe -0.30; positive = its names lagged the market); long share 164%. Raw: long 9.83%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.48 | 0.01 |
| mid | -35% | -0.41% | -0.34 | 0.29 |
| high | 128% | 1.50% | 0.58 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.362% | 30.7% | 2517 |
| FB@2012-05-18 | FB | 0.187% | 15.8% | 2161 |
| AMD@2004-01-02 | AMD | 0.177% | 15.0% | 1531 |
| VRTX@2004-01-02 | VRTX | 0.174% | 14.7% | 2517 |
| TTD@2016-09-21 | TTD | 0.167% | 14.2% | 1069 |
| CRM@2004-06-23 | CRM | 0.166% | 14.1% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.158% | 13.4% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.153% | 12.9% | 1825 |
| ILMN@2004-01-02 | ILMN | 0.145% | 12.3% | 2517 |
| ANET@2014-06-06 | ANET | 0.134% | 11.4% | 1659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00191 | 295.4% | -0.5651% | -4.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00975 | 55.4% | 0.5395% | 4.6% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00856 | -43.6% | -0.3736% | -3.2% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00820 | -44.2% | -0.3627% | -3.1% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.00694 | -48.1% | -0.3338% | -2.8% |  |
| 2012-04-20 | RVBD@2006-09-21 | RVBD | 0.01104 | -28.8% | -0.3175% | -2.7% |  |
| 2017-09-28 | DXCM@2005-04-14 | DXCM | 0.00918 | -32.7% | -0.2996% | -2.5% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00493 | 59.1% | 0.2914% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00208 | 134.8% | -0.2805% | -2.4% |  |
| 2019-06-10 | DATA@2013-05-17 | DATA | 0.00832 | 33.7% | 0.2804% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 181% of the gross P&L (25% of the absolute contributions); top 10 names: 212%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.20% against 0.95%).
- Against the market: long side 1.78% a year (Sharpe 0.35), short side -0.75% (Sharpe -0.25; positive = its names lagged the market); long share 173%. Raw: long 9.57%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -65% | -0.62% | -0.42 | 0.28 |
| high | 165% | 1.57% | 0.57 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.322% | 33.8% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.274% | 28.8% | 2517 |
| AMD@2004-01-02 | AMD | 0.229% | 24.0% | 1531 |
| CIEN@2004-01-02 | CIEN | 0.194% | 20.4% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.174% | 18.2% | 1653 |
| CRM@2004-06-23 | CRM | 0.173% | 18.1% | 2517 |
| ANET@2014-06-06 | ANET | 0.170% | 17.9% | 1659 |
| Z@2011-07-20 | Z | 0.164% | 17.3% | 2390 |
| TTD@2016-09-21 | TTD | 0.161% | 16.9% | 1069 |
| FB@2012-05-18 | FB | 0.156% | 16.4% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01043 | 72.9% | 0.7596% | 8.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00996 | 61.9% | 0.6167% | 6.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01075 | 55.4% | 0.5954% | 6.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00621 | -92.8% | -0.5758% | -6.1% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00187 | 295.4% | -0.5532% | -5.8% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.01104 | -44.2% | -0.4886% | -5.1% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00912 | -53.5% | -0.4883% | -5.1% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.00872 | -49.4% | -0.4313% | -4.5% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.00823 | 51.9% | 0.4266% | 4.5% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.00829 | -48.1% | -0.3990% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.01 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **70,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
