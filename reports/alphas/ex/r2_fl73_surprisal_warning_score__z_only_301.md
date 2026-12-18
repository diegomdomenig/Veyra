# r2_fl73_surprisal_warning_score__z_only_301

FL73 single component 301: minus the sum over the firm's 8-K item 3.01 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -142% / 33% / -40% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.36% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.98% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.74 |
| residual Sharpe after momentum and reversal | 0.96 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.71 |
| rank IC x 100 | 0.08 | 0.24 |
| IC t-stat | 0.52 | 1.77 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.18 |
| Sharpe, gross, best-net half-life | 0.91 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.47 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.96** | 0.03 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.96 | 0.03 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | 0.02 | 0.01 | 0.01 | -0.11 | 0.08 | 0.10 | 0.04 | -0.04 | -0.02 | -0.02 | -0.07 | 0.01 | -0.03 | 0.07 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.91 | 1.36% | 0.56% | 4.4% |
| 2 | 0.53 | 0.83 | 1.25% | 0.47% | 3.7% |
| 5 | 0.51 | 0.79 | 1.19% | 0.42% | 3.3% |
| 10 | 0.49 | 0.76 | 1.15% | 0.37% | 2.9% |
| 20 | 0.45 | 0.71 | 1.04% | 0.33% | 2.6% |
| 40 | 0.37 | 0.61 | 0.81% | 0.30% | 2.4% |
| 60 | 0.29 | 0.54 | 0.63% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.06 | 0.04 | 0.04 | 0.04 | 0.03 | 0.06 | 0.08 | 0.08 | 0.07 | 0.05 | 0.05 | 0.08 | 0.09 | 0.10 | 0.08 | 0.05 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.76 | 0.38 | 0.76 | 0.38 | 0.76 | 0.38 |
| 2013 | 0.03 | 0.38 | -0.04 | 0.38 | -0.04 | 0.38 | -0.04 |
| 2014 | -0.69 | 0.48 | 0.16 | 0.48 | 0.16 | 0.48 | 0.16 |
| 2015 | 0.64 | 0.65 | 0.28 | 0.65 | 0.28 | 0.65 | 0.28 |
| 2016 | 0.35 | 1.33 | 0.98 | 1.33 | 0.98 | 1.33 | 0.98 |
| 2017 | 0.01 | 2.41 | 2.05 | 2.41 | 2.05 | 2.41 | 2.05 |
| 2018 | 1.01 | 3.05 | 2.66 | 3.05 | 2.66 | 3.05 | 2.66 |
| 2019 | 0.12 | 0.78 | 0.42 | 0.78 | 0.42 | 0.78 | 0.42 |
| 2020 | 0.08 | 0.50 | 0.24 | 0.50 | 0.24 | 0.50 | 0.24 |
| 2021 | -0.46 | -0.50 | -0.79 | -0.50 | -0.79 | -0.50 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -142% of the gross P&L (33% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.96% against 2.16%).
- Against the market: long side 0.64% a year (Sharpe 0.57), short side 0.98% (Sharpe 0.42; positive = its names lagged the market); long share 40%. Raw: long 8.52%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.87% | 0.56 | 0.36 |
| mid | 28% | 0.59% | 0.42 | 0.32 |
| high | 32% | 0.69% | 0.56 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.169% | -7.8% | 944 |
| CIR@2004-01-02 | CIR | -0.165% | -7.6% | 2454 |
| ACMR@2017-11-03 | ACMR | -0.153% | -7.1% | 464 |
| FLR@2004-01-02 | FLR | -0.138% | -6.4% | 2517 |
| ESI@2004-01-02 | ESI | 0.135% | 6.3% | 691 |
| UBNT@2011-10-14 | UI | -0.132% | -6.1% | 2307 |
| BLDR@2005-06-22 | BLDR | -0.131% | -6.1% | 1595 |
| APA@2004-01-02 | APA | -0.122% | -5.6% | 2496 |
| AXON@2015-06-11 | AXON | 0.116% | 5.4% | 191 |
| GVA@2004-01-02 | GVA | -0.115% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00732 | 108.3% | -0.7923% | -3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00692 | 114.4% | -0.7908% | -3.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00880 | -73.9% | 0.6504% | 3.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01037 | -55.0% | 0.5704% | 2.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01078 | -49.9% | 0.5382% | 2.5% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.00901 | -57.0% | 0.5133% | 2.4% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.00889 | -49.3% | 0.4378% | 2.0% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | -0.00883 | -46.1% | 0.4069% | 1.9% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.00951 | -41.8% | 0.3971% | 1.8% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00847 | -46.3% | 0.3924% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **64,157**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
