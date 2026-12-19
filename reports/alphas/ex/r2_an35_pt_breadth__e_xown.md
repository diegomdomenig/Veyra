# r2_an35_pt_breadth__e_xown

As xown with each item's signed direction e (rating change, else pt_dir).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.75 |
| residual Sharpe after momentum and reversal | 0.69 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.80 |
| rank IC x 100 | 0.31 | 0.44 |
| IC t-stat | 4.35 | 5.12 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.41 |
| Sharpe, gross, best-net half-life | 0.71 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.69** | 0.24 | 0.12 | 0.36 |
| unsmoothed (h0) | 0.94 | 0.69 | 0.24 | 0.12 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | -0.01 | 0.15 | 0.03 | 0.00 | -0.04 | 0.64 | -0.17 | 0.34 | 0.06 | -0.37 | -0.24 | -0.23 | -0.18 | 0.28 | 0.51 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.94 | 0.00% | 1.55% | 12.3% |
| 2 | 0.17 | 0.82 | 0.33% | 0.97% | 7.7% |
| 5 | 0.26 | 0.81 | 0.48% | 0.78% | 6.2% |
| 10 | 0.30 | 0.78 | 0.56% | 0.65% | 5.2% |
| 20 | 0.33 | 0.73 | 0.64% | 0.53% | 4.2% |
| 40 | 0.38 | 0.72 | 0.78% | 0.43% | 3.4% |
| 60 | 0.41 | 0.71 | 0.88% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.30 | 0.31 | 0.31 | 0.33 | 0.33 | 0.31 | 0.31 | 0.27 | 0.30 | 0.28 | 0.27 | 0.26 | 0.30 | 0.29 | 0.28 | 0.26 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.77 | -0.53 | 0.77 | -0.53 | 0.34 | -0.01 |
| 2013 | 0.73 | 2.81 | 1.38 | 2.81 | 1.38 | 1.92 | 1.43 |
| 2014 | 0.24 | 0.79 | -0.40 | 0.79 | -0.40 | 1.94 | 1.47 |
| 2015 | 0.24 | 2.70 | 1.57 | 2.70 | 1.57 | 1.87 | 1.41 |
| 2016 | -0.07 | -0.69 | -1.72 | -0.69 | -1.72 | -0.62 | -1.02 |
| 2017 | -0.08 | 0.92 | -0.30 | 0.92 | -0.30 | 1.29 | 0.79 |
| 2018 | 0.12 | -0.03 | -0.98 | -0.03 | -0.98 | 0.42 | 0.08 |
| 2019 | 0.28 | 0.10 | -0.88 | 0.10 | -0.88 | -0.44 | -0.77 |
| 2020 | 0.50 | 0.90 | 0.25 | 0.90 | 0.25 | 0.16 | -0.03 |
| 2021 | 0.88 | 1.82 | 1.12 | 1.82 | 1.12 | 1.92 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.83% against 1.81%).
- Against the market: long side 1.07% a year (Sharpe 0.76), short side 0.73% (Sharpe 0.56; positive = its names lagged the market); long share 60%. Raw: long 8.95%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.50% | 0.70 | 0.18 |
| mid | 29% | 0.53% | 0.56 | 0.32 |
| high | 43% | 0.77% | 0.55 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | 0.049% | 2.7% | 1992 |
| NFLX@2004-01-02 | NFLX | 0.049% | 2.7% | 2505 |
| RIMM@2004-01-02 | BB | 0.047% | 2.6% | 2035 |
| AVII@2004-01-02 | SRPT | -0.045% | -2.5% | 2202 |
| AMD@2004-01-02 | AMD | 0.041% | 2.3% | 1525 |
| AEOS@2004-01-02 | AEO | 0.040% | 2.2% | 2253 |
| GME@2004-01-02 | GME | -0.038% | -2.1% | 1978 |
| RRGB@2004-01-02 | RRGB | -0.037% | -2.1% | 2016 |
| TLRY@2018-07-19 | TLRY | 0.036% | 2.0% | 555 |
| APA@2004-01-02 | APA | -0.036% | -2.0% | 2324 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00144 | 199.7% | -0.2874% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00282 | -92.8% | 0.2611% | 1.4% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00186 | 114.4% | -0.2127% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00169 | 108.3% | -0.1833% | -1.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00174 | 95.9% | 0.1672% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1658% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1654% | 0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00193 | 84.4% | 0.1629% | 0.9% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00317 | -50.7% | -0.1610% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1512% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.25 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **92,745**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
