# r2_al62_tech_peer_momentum__ctrl_rnd

AL62 placebo: as the main (L = 21) with each company's peers drawn at random from E_pat (same number and weights), redrawn monthly.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -637% / 11% / 122% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.69 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -1.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.09 |
| residual Sharpe after momentum and reversal | -0.03 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.01 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -0.79 | -0.48 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.30 |
| Sharpe, gross, best-net half-life | -0.27 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **-0.03** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.01 | -0.03 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.02 | 0.01 | 0.05 | 0.04 | 0.02 | -0.03 | -0.00 | 0.01 | -0.00 | -0.00 | 0.05 | -0.03 | -0.00 | 0.01 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.01 | -4.44% | 4.21% | 33.4% |
| 2 | -1.49 | -0.03 | -2.51% | 2.22% | 17.6% |
| 5 | -1.18 | -0.12 | -2.06% | 1.60% | 12.7% |
| 10 | -0.98 | -0.15 | -1.77% | 1.24% | 9.9% |
| 20 | -0.81 | -0.17 | -1.54% | 0.97% | 7.7% |
| 40 | -0.74 | -0.25 | -1.53% | 0.77% | 6.1% |
| 60 | -0.70 | -0.27 | -1.51% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.02 | -0.05 | -0.02 | -0.00 | -0.01 | -0.05 | -0.00 | -0.00 | -0.04 | -0.04 | -0.05 | -0.04 | -0.06 | -0.00 | -0.02 | -0.05 | -0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.96 | -1.83 | 0.96 | -1.83 | 0.33 | -0.02 |
| 2013 | -0.40 | -1.07 | -4.32 | -1.07 | -4.32 | 1.36 | 0.86 |
| 2014 | -0.12 | -0.80 | -3.49 | -0.80 | -3.49 | -0.47 | -0.84 |
| 2015 | -0.07 | 0.00 | -2.86 | 0.00 | -2.86 | -0.78 | -1.25 |
| 2016 | -0.21 | -0.97 | -3.82 | -0.97 | -3.82 | -1.35 | -1.83 |
| 2017 | -0.16 | -0.31 | -3.15 | -0.31 | -3.15 | -0.64 | -1.13 |
| 2018 | 0.24 | 1.11 | -1.61 | 1.11 | -1.61 | -0.82 | -1.29 |
| 2019 | 0.02 | -0.24 | -2.81 | -0.24 | -2.81 | -0.87 | -1.32 |
| 2020 | 0.15 | 0.78 | -1.49 | 0.78 | -1.49 | 0.11 | -0.26 |
| 2021 | -0.13 | 0.24 | -2.27 | 0.24 | -2.27 | 0.21 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: -637% of the gross P&L (11% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.10% against 0.02%).
- Against the market: long side 1.46% a year (Sharpe 0.60), short side -1.45% (Sharpe -0.61; positive = its names lagged the market); long share 49920%. Raw: long 9.33%, short -9.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 219% | 0.04% | 0.04 | 0.25 |
| mid | 437% | 0.08% | 0.08 | 0.30 |
| high | -557% | -0.11% | -0.11 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPZM@2013-05-31 | EPZM | 0.088% | 457.8% | 1784 |
| EXAS@2004-01-02 | EXAS | -0.071% | -367.3% | 2496 |
| AERI@2013-10-25 | AERI | 0.062% | 322.8% | 1723 |
| MGNX@2013-10-10 | MGNX | 0.058% | 301.6% | 1742 |
| HAL@2004-01-02 | HAL | -0.058% | -299.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.056% | -289.1% | 2014 |
| FLDM@2011-02-10 | FLDM | 0.054% | 280.0% | 881 |
| ACAD@2004-05-27 | ACAD | -0.054% | -279.6% | 2245 |
| SGMO@2004-01-02 | SGMO | -0.054% | -278.4% | 1890 |
| ARIA@2004-01-02 |  | 0.053% | 272.8% | 1216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00323 | 199.7% | 0.6443% | 334.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00211 | 281.1% | -0.5920% | -307.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 230.9% | 0.3987% | 206.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00231 | 168.1% | 0.3891% | 201.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00304 | 120.1% | -0.3656% | -189.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00203 | 170.8% | -0.3466% | -179.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00193 | 172.2% | 0.3327% | 172.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00173 | 140.1% | -0.2427% | -125.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00246 | 97.6% | 0.2400% | 124.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00312 | 76.3% | 0.2379% | 123.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.16 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **54,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
