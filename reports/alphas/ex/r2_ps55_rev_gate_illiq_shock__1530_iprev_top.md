# r2_ps55_rev_gate_illiq_shock__1530_iprev_top

__1530_gate_iprev within the more liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.60 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 11.5% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.87 |
| residual Sharpe after momentum and reversal | 1.13 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.88 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 2.90 | 2.88 |
| P&L t-stat, gross, unsmoothed | 3.14 | 2.69 |
| Sharpe, gross, best-net half-life | 0.87 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **1.13** | -0.01 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.01 | 1.13 | -0.01 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | 0.12 | -0.05 | -0.03 | 0.05 | 0.13 | 0.15 | -0.05 | 0.13 | -0.04 | -0.04 | -0.05 | -0.05 | 0.01 | 0.09 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.60 | 1.01 | -10.27% | 11.38% | 90.3% |
| 2 | -3.77 | 1.00 | -5.48% | 6.68% | 53.0% |
| 5 | -2.37 | 0.90 | -3.48% | 4.56% | 36.2% |
| 10 | -1.52 | 0.88 | -2.26% | 3.31% | 26.3% |
| 20 | -0.81 | 0.91 | -1.24% | 2.38% | 18.9% |
| 40 | -0.34 | 0.89 | -0.54% | 1.73% | 13.7% |
| 60 | -0.13 | 0.87 | -0.22% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.05 | 0.04 | -0.03 | -0.03 | 0.03 | 0.02 | 0.01 | -0.01 | -0.01 | -0.00 | 0.02 | 0.02 | 0.03 | 0.01 | 0.06 | -0.00 | 0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.34 | -10.63 | -0.34 | -10.63 | 0.25 | -0.58 |
| 2013 | 0.06 | 1.87 | -8.53 | 1.87 | -8.53 | -0.57 | -2.06 |
| 2014 | 0.38 | 2.71 | -8.66 | 2.71 | -8.66 | 1.00 | -0.31 |
| 2015 | -0.17 | -1.13 | -9.69 | -1.13 | -9.69 | 0.06 | -1.12 |
| 2016 | 0.16 | 1.11 | -7.09 | 1.11 | -7.09 | 2.93 | 1.80 |
| 2017 | 0.18 | 1.13 | -10.17 | 1.13 | -10.17 | 1.83 | 0.44 |
| 2018 | 0.19 | 2.79 | -7.89 | 2.79 | -7.89 | 1.36 | 0.12 |
| 2019 | 0.09 | 1.22 | -8.93 | 1.22 | -8.93 | 0.55 | -0.76 |
| 2020 | 0.25 | 0.73 | -5.17 | 0.73 | -5.17 | 0.18 | -0.63 |
| 2021 | 0.13 | 1.11 | -5.21 | 1.11 | -5.21 | 1.46 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.36% against 1.36%).
- Against the market: long side 0.38% a year (Sharpe 0.20), short side 0.98% (Sharpe 0.54; positive = its names lagged the market); long share 28%. Raw: long 8.26%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 32% | 0.43% | 0.50 | 0.33 |
| high | 68% | 0.93% | 0.84 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.056% | -4.1% | 901 |
| WLL@2004-01-02 | WLL | 0.053% | 3.9% | 1968 |
| BLUE@2013-06-19 | BLUE | 0.051% | 3.7% | 1628 |
| WPXw@2011-12-12 |  | 0.047% | 3.5% | 1949 |
| IMMU@2004-01-02 |  | -0.046% | -3.4% | 730 |
| PTEN@2004-01-02 | PTEN | -0.044% | -3.2% | 2062 |
| CSIQ@2006-11-09 | CSIQ | -0.043% | -3.2% | 1125 |
| KSS@2004-01-02 | KSS | 0.042% | 3.1% | 2517 |
| RF@2004-01-02 | RF | -0.041% | -3.0% | 2495 |
| CVEw@2009-11-17 | CVE | 0.040% | 3.0% | 2108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00213 | 98.0% | -0.2085% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00102 | 199.7% | 0.2034% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00197 | 99.8% | -0.1965% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1718% | -1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00188 | 85.8% | 0.1610% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00110 | 140.1% | -0.1536% | -1.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00220 | 66.3% | 0.1457% | 1.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00167 | -86.4% | 0.1445% | 1.1% | yes |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00272 | -52.9% | -0.1441% | -1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00165 | 87.0% | -0.1431% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.14 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **60,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
