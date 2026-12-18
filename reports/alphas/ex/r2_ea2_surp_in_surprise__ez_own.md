# r2_ea2_surp_in_surprise__ez_own

EA2 control: the firm's usual surprise (median of the previous 8 over their std), on releases with their own history only (at least 4); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.87** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.79 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.27 |
| residual Sharpe after momentum and reversal | 0.79 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.61 |
| rank IC x 100 | 0.17 | 0.25 |
| IC t-stat | 2.67 | 2.95 |
| P&L t-stat, gross, unsmoothed | -0.74 | -0.78 |
| Sharpe, gross, best-net half-life | 0.87 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.87 | **0.79** | 0.08 | 0.00 | 0.07 |
| unsmoothed (h0) | -0.23 | -0.35 | 0.10 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.10 | 0.13 | -0.02 | -0.01 | 0.23 | 0.01 | 0.32 | 0.04 | -0.21 | -0.20 | 0.03 | -0.15 | 0.16 | 0.20 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | -0.23 | -2.41% | 1.83% | 14.5% |
| 2 | -0.86 | 0.09 | -1.25% | 1.17% | 9.3% |
| 5 | -0.33 | 0.40 | -0.45% | 0.78% | 6.2% |
| 10 | 0.08 | 0.63 | 0.11% | 0.51% | 4.0% |
| 20 | 0.31 | 0.75 | 0.41% | 0.36% | 2.8% |
| 40 | 0.44 | 0.82 | 0.57% | 0.29% | 2.3% |
| 60 | 0.50 | 0.87 | 0.65% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.22 | 0.23 | 0.23 | 0.24 | 0.23 | 0.23 | 0.23 | 0.27 | 0.28 | 0.29 | 0.28 | 0.27 | 0.29 | 0.29 | 0.29 | 0.31 | 0.31 | 0.34 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.01 | 0.18 | -0.19 | -0.39 | -1.27 | 0.18 | -0.19 |
| 2014 | 0.13 | 1.54 | 1.08 | 1.04 | -0.72 | 1.54 | 1.08 |
| 2015 | 0.44 | 2.68 | 2.25 | 1.56 | 0.14 | 2.68 | 2.25 |
| 2016 | -0.36 | -0.58 | -0.93 | -2.62 | -3.94 | -0.58 | -0.93 |
| 2017 | 0.25 | 1.40 | 1.00 | 0.12 | -1.47 | 1.40 | 1.00 |
| 2018 | 0.37 | 2.19 | 1.80 | 0.23 | -1.57 | 2.19 | 1.80 |
| 2019 | 0.12 | -0.24 | -0.66 | -0.57 | -2.15 | -0.24 | -0.66 |
| 2020 | 0.08 | -0.43 | -0.84 | -0.85 | -1.99 | -0.43 | -0.84 |
| 2021 | 0.39 | 2.08 | 1.76 | -0.00 | -1.24 | 2.08 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.87

- Top 1% of name-days: -44% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.26% against 1.13%).
- Against the market: long side 0.76% a year (Sharpe 0.89), short side 0.38% (Sharpe 0.48; positive = its names lagged the market); long share 67%. Raw: long 7.04%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.63% | 0.72 | 0.29 |
| mid | 31% | 0.35% | 0.38 | 0.29 |
| high | 13% | 0.15% | 0.22 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -6.7% | 1873 |
| SJM@2004-01-02 | SJM | 0.062% | 5.5% | 2159 |
| STMP@2004-01-02 |  | 0.060% | 5.3% | 2078 |
| TSLA@2010-06-29 | TSLA | -0.053% | -4.7% | 2115 |
| THO@2004-01-02 | THO | -0.049% | -4.4% | 2156 |
| COO@2004-01-02 | COO | -0.039% | -3.5% | 2158 |
| HZNP@2011-07-28 | HZNP | 0.036% | 3.2% | 1966 |
| PEGA@2004-01-02 | PEGA | -0.036% | -3.2% | 2159 |
| SPLK@2012-04-19 | SPLK | -0.036% | -3.2% | 2159 |
| ADM@2004-01-02 | ADM | -0.035% | -3.1% | 2159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.09637 | 6.1% | 0.5881% | 5.2% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.11187 | -5.1% | -0.5749% | -5.1% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.05369 | -8.6% | 0.4599% | 4.1% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.14673 | 3.1% | 0.4489% | 4.0% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.03272 | -11.2% | -0.3663% | -3.2% |  |
| 2013-06-07 | TTWO@2004-01-02 | TTWO | -0.05987 | 5.6% | -0.3351% | -3.0% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12844 | -2.4% | -0.3091% | -2.7% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.10675 | -2.8% | 0.3041% | 2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00154 | 168.1% | -0.2583% | -2.3% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.10729 | 2.4% | 0.2582% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 207% of the gross P&L (15% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.08% against -0.37%).
- Against the market: long side 0.53% a year (Sharpe 0.37), short side -0.91% (Sharpe -0.67; positive = its names lagged the market); long share -140%. Raw: long 6.82%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | -0.12% | -0.12 | 0.28 |
| mid | 39% | -0.14% | -0.14 | 0.29 |
| high | 29% | -0.11% | -0.11 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.248% | 67.2% | 1255 |
| THO@2004-01-02 | THO | -0.081% | 22.1% | 1442 |
| SFIX@2017-11-17 | SFIX | 0.058% | -15.8% | 394 |
| JCP@2004-01-02 | JCP | 0.056% | -15.2% | 616 |
| CSIQ@2006-11-09 | CSIQ | 0.056% | -15.1% | 1246 |
| HRB@2004-01-02 | HRB | -0.055% | 15.0% | 1383 |
| ZGNX@2010-11-23 | ZGNX | 0.052% | -14.2% | 965 |
| CMTL@2004-01-02 | CMTL | 0.051% | -13.7% | 1274 |
| MOV@2004-01-02 | MOV | -0.047% | 12.7% | 1399 |
| SPLK@2012-04-19 | SPLK | -0.046% | 12.4% | 1402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00494 | 134.8% | -0.6658% | 18.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00642 | 92.7% | -0.5953% | 16.2% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.11314 | -5.1% | -0.5814% | 15.8% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00968 | 57.4% | -0.5555% | 15.1% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.10296 | -5.2% | -0.5387% | 14.6% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.14673 | 3.1% | 0.4489% | -12.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00238 | 172.2% | 0.4100% | -11.1% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00706 | 51.1% | -0.3608% | 9.8% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.12531 | -2.8% | 0.3570% | -9.7% |  |
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.03067 | -11.2% | -0.3434% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **22,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
