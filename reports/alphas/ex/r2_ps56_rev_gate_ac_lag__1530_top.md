# r2_ps56_rev_gate_ac_lag__1530_top

__1530 within the more liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.77 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 17% / 17% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 16.7% |
| cost-model cost a year | 3.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.52 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.09 | 0.14 |
| residual Sharpe after momentum and reversal | 0.77 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.54 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.59 | 1.88 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.53 |
| Sharpe, gross, best-net half-life | 0.74 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.77** | 0.04 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.09 | 0.19 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.03 | 0.08 | -0.03 | -0.08 | 0.08 | 0.07 | 0.04 | 0.05 | -0.04 | -0.03 | -0.04 | -0.03 | 0.05 | 0.03 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.47 | 0.09 | -16.10% | 15.97% | 126.7% |
| 2 | -7.07 | -0.29 | -10.93% | 10.23% | 81.2% |
| 5 | -4.91 | -0.10 | -7.40% | 7.00% | 55.5% |
| 10 | -3.24 | 0.28 | -4.88% | 5.05% | 40.1% |
| 20 | -1.89 | 0.58 | -2.94% | 3.59% | 28.5% |
| 40 | -1.00 | 0.73 | -1.62% | 2.55% | 20.2% |
| 60 | -0.66 | 0.74 | -1.11% | 2.10% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.05 | -0.05 | 0.01 | -0.04 | -0.02 | 0.03 | 0.00 | 0.06 | 0.01 | 0.07 | -0.00 | 0.08 | 0.05 | 0.14 | -0.01 | 0.00 | -0.02 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.20 | 0.08 | 0.10 | -15.00 | 1.20 | 0.08 |
| 2013 | 0.28 | 1.42 | -0.71 | 2.47 | -12.41 | 1.42 | -0.71 |
| 2014 | 0.08 | 0.04 | -1.99 | 0.27 | -13.96 | 0.04 | -1.99 |
| 2015 | 0.12 | 1.44 | -0.05 | 1.02 | -11.54 | 1.44 | -0.05 |
| 2016 | -0.07 | -0.26 | -1.73 | -1.30 | -12.08 | -0.26 | -1.73 |
| 2017 | -0.14 | 1.79 | -0.35 | -1.73 | -17.67 | 1.79 | -0.35 |
| 2018 | -0.00 | 0.67 | -1.01 | -0.00 | -14.25 | 0.67 | -1.01 |
| 2019 | 0.15 | 0.59 | -1.14 | -0.14 | -14.15 | 0.59 | -1.14 |
| 2020 | -0.06 | 1.46 | 0.46 | -0.11 | -6.81 | 1.46 | 0.46 |
| 2021 | 0.15 | -0.31 | -1.36 | 0.59 | -9.45 | -0.31 | -1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 51% of the gross P&L (17% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.22% against 1.24%).
- Against the market: long side 0.92% a year (Sharpe 0.44), short side 0.33% (Sharpe 0.17; positive = its names lagged the market); long share 74%. Raw: long 8.77%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.11 | 0.01 |
| mid | 106% | 1.31% | 1.10 | 0.35 |
| high | -7% | -0.09% | -0.07 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.171% | 13.8% | 2327 |
| TERP@2014-07-18 |  | 0.078% | 6.3% | 1280 |
| APHA@2018-11-02 |  | -0.072% | -5.8% | 141 |
| NET@2019-09-13 | NET | -0.072% | -5.8% | 335 |
| CCw@2015-06-19 | CC | 0.067% | 5.4% | 1384 |
| IPOC@2020-06-12 | CLOV | -0.065% | -5.3% | 127 |
| PBYI@2012-10-19 | PBYI | -0.060% | -4.8% | 1950 |
| PENN@2004-01-02 | PENN | 0.055% | 4.4% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.053% | 4.3% | 984 |
| BLNK@2018-02-14 | BLNK | 0.053% | 4.2% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00875 | 199.7% | 1.7467% | 14.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01332 | 85.8% | -1.1433% | -9.2% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.01327 | 35.5% | 0.4716% | 3.8% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | -0.01254 | 32.4% | -0.4069% | -3.3% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | -0.01480 | -23.6% | 0.3495% | 2.8% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00530 | 61.9% | 0.3282% | 2.7% |  |
| 2016-07-06 | CCw@2015-06-19 | CC | 0.01427 | -22.5% | -0.3208% | -2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3187% | -2.6% |  |
| 2021-03-09 | SLTD@2015-03-04 | SUNW | 0.01365 | 21.6% | 0.2948% | 2.4% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00816 | -35.6% | 0.2910% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -224% of the gross P&L (12% of the absolute contributions); top 10 names: 195%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against 0.12%).
- Against the market: long side -0.34% a year (Sharpe -0.18), short side 0.46% (Sharpe 0.25; positive = its names lagged the market); long share -281%. Raw: long 7.55%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 152% | 0.18% | 0.20 | 0.33 |
| high | -52% | -0.06% | -0.05 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.068% | 56.7% | 2224 |
| PENN@2004-01-02 | PENN | 0.062% | 52.1% | 1543 |
| HLF@2004-12-16 | HLF | 0.049% | 40.5% | 2483 |
| PETD@2004-01-02 | PDCE | 0.047% | 39.5% | 1841 |
| OKE@2004-01-02 | OKE | 0.045% | 37.7% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.044% | -36.8% | 2006 |
| KMRT@2004-01-02 | SHLD | 0.044% | 36.4% | 856 |
| JBX@2004-01-02 | JACK | 0.042% | 35.1% | 1584 |
| MRNA@2018-12-07 | MRNA | -0.039% | -32.9% | 524 |
| JUNO@2014-12-19 |  | -0.039% | -32.8% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00246 | 134.8% | 0.3315% | 27.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00129 | 199.7% | 0.2573% | 21.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00242 | -86.4% | -0.2092% | -17.5% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00254 | 73.9% | 0.1874% | 15.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00272 | 67.9% | -0.1847% | -15.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00181 | 99.8% | -0.1807% | -15.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00161 | 108.0% | 0.1743% | 14.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00200 | 87.0% | -0.1740% | -14.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00261 | -64.1% | -0.1674% | -14.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00216 | -64.9% | -0.1401% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **67,251**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
