# r2_al62_tech_peer_momentum__xind_l2_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), peers outside own 2-digit SIC, residual on the company's own sum over the same window.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.74 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 13.6% |
| cost-model cost a year | 6.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.85% / -1.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.90 |
| residual Sharpe after momentum and reversal | 0.80 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.94 |
| rank IC x 100 | 0.27 | 0.29 |
| IC t-stat | 2.31 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.55 | 3.04 |
| Sharpe, gross, best-net half-life | 0.58 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.80** | 0.01 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.75 | 0.80 | 0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.05 | -0.02 | 0.01 | -0.03 | 0.15 | 0.04 | 0.10 | 0.02 | -0.09 | -0.05 | -0.06 | -0.08 | 0.06 | 0.03 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 0.75 | -10.75% | 12.20% | 96.8% |
| 2 | -2.61 | 0.52 | -6.20% | 7.18% | 57.0% |
| 5 | -1.72 | 0.46 | -4.10% | 4.95% | 39.3% |
| 10 | -1.07 | 0.54 | -2.58% | 3.63% | 28.8% |
| 20 | -0.52 | 0.62 | -1.33% | 2.66% | 21.1% |
| 40 | -0.13 | 0.67 | -0.37% | 2.00% | 15.9% |
| 60 | -0.08 | 0.58 | -0.23% | 1.72% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.02 | -0.10 | 0.04 | 0.11 | 0.08 | 0.10 | -0.03 | 0.02 | 0.08 | 0.10 | 0.13 | -0.01 | -0.14 | 0.01 | -0.03 | 0.06 | 0.10 | -0.04 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 0.97 | -4.98 | 0.97 | -4.98 | -0.17 | -0.80 |
| 2013 | 0.22 | 2.21 | -5.05 | 2.21 | -5.05 | 1.24 | 0.32 |
| 2014 | 0.53 | 1.98 | -3.76 | 1.98 | -3.76 | 1.54 | 1.11 |
| 2015 | -0.35 | -1.13 | -7.07 | -1.13 | -7.07 | 0.57 | -0.17 |
| 2016 | -0.09 | -0.05 | -5.91 | -0.05 | -5.91 | -0.19 | -0.98 |
| 2017 | 0.85 | 2.09 | -3.95 | 2.09 | -3.95 | 0.31 | -0.52 |
| 2018 | -0.01 | -0.06 | -6.05 | -0.06 | -6.05 | 0.77 | 0.03 |
| 2019 | 0.38 | 1.52 | -4.29 | 1.52 | -4.29 | 1.67 | 0.87 |
| 2020 | 0.72 | 0.99 | -2.70 | 0.99 | -2.70 | 0.04 | -0.59 |
| 2021 | -0.45 | -0.51 | -5.62 | -0.51 | -5.62 | 0.03 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.73% against 1.70%).
- Against the market: long side 2.41% a year (Sharpe 0.96), short side -0.71% (Sharpe -0.29; positive = its names lagged the market); long share 142%. Raw: long 10.29%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.71% | 0.61 | 0.25 |
| mid | 35% | 0.59% | 0.46 | 0.30 |
| high | 23% | 0.40% | 0.34 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.113% | -6.6% | 1804 |
| FARO@2004-01-02 | FARO | 0.084% | 4.9% | 2517 |
| BE@2018-07-25 | BE | 0.078% | 4.6% | 547 |
| MGNX@2013-10-10 | MGNX | 0.069% | 4.1% | 1742 |
| CGNX@2004-01-02 | CGNX | 0.067% | 4.0% | 2517 |
| DAN@2008-02-01 | DAN | -0.067% | -3.9% | 1991 |
| SZYM@2011-05-27 | SZYM | 0.067% | 3.9% | 523 |
| DBD@2004-01-02 | DBD | 0.061% | 3.6% | 1932 |
| SSYS@2004-01-02 | SSYS | -0.060% | -3.5% | 2517 |
| FLDM@2011-02-10 | FLDM | -0.058% | -3.4% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00205 | 295.4% | 0.6057% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00277 | 168.1% | -0.4659% | -2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00181 | 199.7% | -0.3618% | -2.1% |  |
| 2017-11-09 | SAGE@2014-07-18 | SAGE | 0.00665 | 54.2% | 0.3606% | 2.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00430 | 83.4% | -0.3589% | -2.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00347 | 91.1% | 0.3157% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00132 | 230.9% | 0.3046% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00171 | 170.8% | 0.2916% | 1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00259 | 112.2% | -0.2900% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2382% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.33 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **57,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
