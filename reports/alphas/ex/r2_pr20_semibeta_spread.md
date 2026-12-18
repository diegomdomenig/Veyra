# r2_pr20_semibeta_spread

(βN − βM⁻) ⟂ β over 252 sessions of daily returns: crash beta minus hedge beta.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 13% / 0% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.36% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.17 |
| residual Sharpe after momentum and reversal | 0.04 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.16 |
| rank IC x 100 | -0.35 | -0.43 |
| IC t-stat | -2.01 | -2.30 |
| P&L t-stat, gross, unsmoothed | 0.63 | 0.46 |
| Sharpe, gross, best-net half-life | 0.17 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.10 |
| best-net half-life | 2 | 2 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.04** | -0.41 | 0.50 | 0.53 |
| unsmoothed (h0) | 0.24 | 0.04 | -0.41 | 0.50 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | 0.01 | -0.02 | 0.01 | 0.25 | -0.54 | -0.43 | -0.01 | -0.22 | 0.12 | 0.26 | 0.20 | 0.22 | 0.05 | 0.61 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.24 | -0.39% | 1.01% | 8.0% |
| 2 | -0.06 | 0.17 | -0.22% | 0.56% | 4.5% |
| 5 | -0.10 | 0.11 | -0.33% | 0.44% | 3.5% |
| 10 | -0.17 | 0.03 | -0.52% | 0.38% | 3.0% |
| 20 | -0.24 | -0.05 | -0.73% | 0.34% | 2.7% |
| 40 | -0.30 | -0.11 | -0.88% | 0.31% | 2.5% |
| 60 | -0.34 | -0.15 | -1.01% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.36 | -0.36 | -0.39 | -0.40 | -0.40 | -0.40 | -0.41 | -0.40 | -0.41 | -0.40 | -0.41 | -0.42 | -0.42 | -0.42 | -0.44 | -0.43 | -0.46 | -0.45 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.22 | -0.29 | 0.22 | -0.29 | 0.14 | -0.19 |
| 2013 | 0.00 | 0.20 | -0.39 | 0.20 | -0.39 | 0.18 | -0.20 |
| 2014 | -0.45 | -0.42 | -0.92 | -0.42 | -0.92 | -0.40 | -0.71 |
| 2015 | -1.73 | -1.09 | -1.42 | -1.09 | -1.42 | -1.20 | -1.41 |
| 2016 | 0.21 | 0.80 | 0.39 | 0.80 | 0.39 | 0.79 | 0.52 |
| 2017 | -0.17 | -0.40 | -0.92 | -0.40 | -0.92 | -0.13 | -0.46 |
| 2018 | -1.08 | -0.84 | -1.27 | -0.84 | -1.27 | -0.94 | -1.21 |
| 2019 | 0.12 | 0.93 | 0.55 | 0.93 | 0.55 | 1.03 | 0.79 |
| 2020 | 0.28 | 1.56 | 1.40 | 1.56 | 1.40 | 1.37 | 1.24 |
| 2021 | -0.33 | -0.34 | -0.81 | -0.34 | -0.81 | -0.36 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 187% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.85% against 0.87%).
- Against the market: long side 0.37% a year (Sharpe 0.17), short side 0.49% (Sharpe 0.26; positive = its names lagged the market); long share 43%. Raw: long 8.23%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.13% | 0.09 | 0.35 |
| mid | 45% | 0.39% | 0.27 | 0.34 |
| high | 40% | 0.35% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAGE@2014-07-18 | SAGE | 0.043% | 5.0% | 1638 |
| CCw@2015-06-19 | CC | -0.038% | -4.4% | 1385 |
| MED@2004-01-02 | MED | -0.037% | -4.2% | 2517 |
| PI@2016-07-21 | PI | 0.036% | 4.2% | 1113 |
| TDSC@2004-01-02 | DDD | -0.035% | -4.0% | 2434 |
| HTI@2004-11-01 | HALO | 0.033% | 3.8% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.033% | -3.8% | 2517 |
| GIII@2004-01-02 | GIII | 0.033% | 3.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.032% | 3.7% | 1742 |
| NVAX@2004-01-02 | NVAX | -0.032% | -3.7% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00129 | 199.7% | -0.2586% | -3.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2242% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00140 | 140.1% | -0.1958% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1672% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00112 | 145.0% | -0.1623% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00088 | 172.2% | -0.1519% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1479% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1380% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1354% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00137 | 98.0% | -0.1344% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.30 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **4,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
