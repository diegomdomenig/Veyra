# r2_an34_pt_against_price__ctrl_rev_mkt

Control: as ctrl_rev (reversal of the move since the old target on every big revision), market + style.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.04 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.22 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 33% / 74% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0064 / -2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -2.75% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / -1.17% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.03 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.22 | -0.03 |
| residual Sharpe after momentum and reversal | 0.04 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.05 |
| rank IC x 100 | -0.23 | -0.27 |
| IC t-stat | -2.43 | -2.21 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.11 |
| Sharpe, gross, best-net half-life | -0.24 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.21 |
| best-net half-life | 5 | 2 |
| style R² | 0.53 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.22 | **0.04** | -0.77 | 0.16 | 0.49 |
| unsmoothed (h0) | -0.22 | -0.01 | -0.76 | 0.20 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.19 | -0.07 | -0.05 | 0.02 | 0.08 | -0.66 | -0.09 | -0.25 | -0.20 | 0.30 | 0.31 | 0.28 | 0.22 | -0.20 | 0.53 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.22 | -3.35% | 1.66% | 13.2% |
| 2 | -0.45 | -0.22 | -2.87% | 1.22% | 9.7% |
| 5 | -0.43 | -0.24 | -2.75% | 0.99% | 7.8% |
| 10 | -0.45 | -0.28 | -2.84% | 0.79% | 6.3% |
| 20 | -0.51 | -0.38 | -3.27% | 0.62% | 4.9% |
| 40 | -0.62 | -0.50 | -3.85% | 0.48% | 3.8% |
| 60 | -0.63 | -0.52 | -3.94% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.23 | -0.27 | -0.27 | -0.29 | -0.28 | -0.30 | -0.31 | -0.30 | -0.29 | -0.30 | -0.29 | -0.29 | -0.29 | -0.31 | -0.32 | -0.30 | -0.29 | -0.27 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.39 | -0.67 | -0.45 | -0.81 | -0.07 | -0.30 |
| 2013 | -0.39 | -1.26 | -1.64 | -1.28 | -1.74 | -1.44 | -1.75 |
| 2014 | -0.21 | -0.60 | -0.87 | -0.43 | -0.75 | -0.73 | -0.96 |
| 2015 | -0.64 | -1.69 | -1.87 | -1.61 | -1.84 | -1.58 | -1.74 |
| 2016 | 0.06 | 0.14 | -0.08 | -0.14 | -0.41 | 0.40 | 0.21 |
| 2017 | 0.28 | 1.07 | 0.88 | 0.16 | -0.08 | 1.16 | 0.99 |
| 2018 | -0.23 | 0.01 | -0.24 | 0.52 | 0.19 | -0.47 | -0.67 |
| 2019 | -0.24 | 0.36 | 0.12 | 0.42 | 0.10 | 0.40 | 0.20 |
| 2020 | -0.38 | -0.34 | -0.52 | -0.06 | -0.29 | -0.41 | -0.55 |
| 2021 | -0.30 | 0.54 | 0.26 | 0.70 | 0.34 | 0.34 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.22

- Top 1% of name-days: -116% of the gross P&L (33% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -1.39% against -1.40%).
- Against the market: long side -0.23% a year (Sharpe -0.06), short side -1.18% (Sharpe -0.28; positive = its names lagged the market); long share 16%. Raw: long 7.36%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.08% | -0.05 | 0.11 |
| mid | -19% | 0.26% | 0.11 | 0.25 |
| high | 113% | -1.59% | -0.32 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.270% | 19.3% | 2405 |
| FSLR@2006-11-17 | FSLR | -0.264% | 18.8% | 2069 |
| WLL@2004-01-02 | WLL | -0.250% | 17.8% | 1942 |
| OMER@2009-10-08 | OMER | -0.201% | 14.3% | 376 |
| NVDA@2004-01-02 | NVDA | -0.197% | 14.0% | 2422 |
| SPWRA@2008-09-30 | SPWR | -0.187% | 13.3% | 1592 |
| OSTK@2004-01-02 | OSTK | -0.180% | 12.8% | 739 |
| SOLR@2008-07-24 |  | 0.180% | -12.8% | 283 |
| LEAF@2013-10-16 | OMF | 0.169% | -12.0% | 1113 |
| AVII@2004-01-02 | SRPT | 0.165% | -11.7% | 1988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01348 | -92.8% | 1.2506% | -8.9% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01523 | 81.6% | -1.2420% | 8.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01471 | 74.6% | 1.0974% | -7.8% |  |
| 2012-08-08 | DF@2004-01-02 | DF | -0.02372 | 40.6% | -0.9625% | 6.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00685 | 140.1% | -0.9597% | 6.8% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.02968 | -32.2% | 0.9564% | -6.8% |  |
| 2017-06-14 | WLL@2004-01-02 | WLL | 0.07391 | -12.5% | -0.9225% | 6.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01238 | 71.9% | 0.8905% | -6.3% |  |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.06059 | 14.5% | -0.8788% | 6.3% |  |
| 2017-11-07 | LEAF@2013-10-16 | OMF | -0.06586 | -12.1% | 0.7954% | -5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -31% of the gross P&L (21% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -1.45% against -1.45%).
- Against the market: long side 0.02% a year (Sharpe 0.00), short side -1.47% (Sharpe -0.34; positive = its names lagged the market); long share -1%. Raw: long 7.54%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.29% | -0.18 | 0.11 |
| mid | -30% | 0.43% | 0.17 | 0.25 |
| high | 110% | -1.59% | -0.31 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.375% | 25.9% | 175 |
| WLL@2004-01-02 | WLL | -0.329% | 22.7% | 607 |
| BLUE@2013-06-19 | BLUE | -0.301% | 20.8% | 740 |
| FSLR@2006-11-17 | FSLR | -0.237% | 16.3% | 866 |
| NVDA@2004-01-02 | NVDA | -0.195% | 13.5% | 1403 |
| OSTK@2004-01-02 | OSTK | -0.195% | 13.5% | 246 |
| PCYC@2004-01-02 | PCYC | -0.192% | 13.2% | 353 |
| MW@2004-01-02 | TLRD | 0.172% | -11.9% | 168 |
| SOLR@2008-07-24 |  | 0.171% | -11.8% | 155 |
| FOSL@2004-01-02 | FOSL | 0.166% | -11.5% | 213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.04601 | -32.2% | 1.4824% | -10.3% |  |
| 2017-11-02 | FNSR@2004-01-02 | FNSR | 0.09197 | -14.2% | -1.3073% | 9.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01235 | -92.8% | 1.1456% | -7.9% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01377 | 81.6% | -1.1233% | 7.8% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.03869 | 28.7% | -1.1104% | 7.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01467 | 74.6% | 1.0946% | -7.6% |  |
| 2017-06-14 | WLL@2004-01-02 | WLL | 0.08315 | -12.5% | -1.0378% | 7.2% |  |
| 2017-06-07 | BLUE@2013-06-19 | BLUE | -0.08973 | 11.2% | -1.0006% | 6.9% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.06097 | 16.2% | 0.9875% | -6.8% |  |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.06465 | 14.5% | -0.9377% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **92,381**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
