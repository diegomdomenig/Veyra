# r2_ps55_rev_gate_illiq_shock__gate_top

The gate term alone within the more liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.78 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.55 |
| residual Sharpe after momentum and reversal | 0.83 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.55 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.07 | 0.88 |
| P&L t-stat, gross, unsmoothed | 2.14 | 1.68 |
| Sharpe, gross, best-net half-life | 0.60 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.83** | 0.00 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.83 | 0.00 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.13 | -0.04 | -0.04 | 0.06 | 0.23 | 0.18 | -0.05 | 0.18 | -0.06 | -0.08 | -0.09 | -0.07 | 0.03 | 0.16 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.78 | 0.68 | -10.52% | 11.19% | 88.8% |
| 2 | -4.11 | 0.55 | -6.00% | 6.56% | 52.0% |
| 5 | -2.71 | 0.46 | -4.05% | 4.48% | 35.6% |
| 10 | -1.81 | 0.48 | -2.78% | 3.26% | 25.9% |
| 20 | -1.05 | 0.57 | -1.69% | 2.35% | 18.6% |
| 40 | -0.52 | 0.61 | -0.90% | 1.70% | 13.5% |
| 60 | -0.31 | 0.60 | -0.56% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | -0.00 | -0.03 | -0.05 | -0.01 | -0.04 | 0.02 | -0.09 | 0.01 | -0.02 | 0.06 | -0.01 | -0.02 | 0.05 | 0.03 | 0.02 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.31 | -8.19 | 1.31 | -8.19 | 0.29 | -0.33 |
| 2013 | 0.10 | 1.01 | -9.48 | 1.01 | -9.48 | -0.45 | -1.85 |
| 2014 | 0.15 | 0.10 | -9.46 | 0.10 | -9.46 | -0.18 | -1.45 |
| 2015 | -0.31 | -2.11 | -10.75 | -2.11 | -10.75 | 0.04 | -1.12 |
| 2016 | 0.22 | 0.97 | -7.46 | 0.97 | -7.46 | 2.24 | 1.17 |
| 2017 | 0.11 | 1.62 | -9.45 | 1.62 | -9.45 | 1.38 | 0.08 |
| 2018 | 0.06 | 2.12 | -8.33 | 2.12 | -8.33 | 1.22 | 0.06 |
| 2019 | -0.04 | 0.97 | -9.33 | 0.97 | -9.33 | 0.36 | -0.89 |
| 2020 | 0.05 | 0.84 | -4.80 | 0.84 | -4.80 | 0.20 | -0.53 |
| 2021 | -0.04 | 0.66 | -6.02 | 0.66 | -6.02 | 1.14 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.92% against 0.92%).
- Against the market: long side 0.40% a year (Sharpe 0.21), short side 0.53% (Sharpe 0.28; positive = its names lagged the market); long share 43%. Raw: long 8.28%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 24% | 0.22% | 0.25 | 0.34 |
| high | 76% | 0.70% | 0.64 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.074% | 8.0% | 2220 |
| SIG@2004-11-16 | SIG | -0.051% | -5.5% | 2376 |
| WLL@2004-01-02 | WLL | 0.046% | 5.0% | 1968 |
| CVEw@2009-11-17 | CVE | 0.042% | 4.5% | 2108 |
| RIMM@2004-01-02 | BB | 0.041% | 4.4% | 2242 |
| TWOU@2014-03-28 | TWOU | 0.039% | 4.3% | 859 |
| HZNP@2011-07-28 | HZNP | -0.038% | -4.1% | 1588 |
| MARA@2014-07-28 | MARA | 0.036% | 3.9% | 250 |
| CIT@2009-12-10 | CIT | -0.036% | -3.8% | 2306 |
| ARIA@2004-01-02 |  | 0.035% | 3.8% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00162 | 295.4% | -0.4786% | -5.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00210 | 199.7% | 0.4203% | 4.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00179 | 140.1% | -0.2506% | -2.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00218 | 99.8% | -0.2172% | -2.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00186 | 98.0% | -0.1822% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00179 | -84.5% | -0.1510% | -1.6% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00157 | -86.4% | -0.1354% | -1.5% | yes |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00204 | 63.2% | -0.1290% | -1.4% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00196 | 65.5% | -0.1285% | -1.4% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | -0.00242 | -52.5% | 0.1267% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.05 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **57,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
