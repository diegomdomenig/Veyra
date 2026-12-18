# r2_fl73_surprisal_warning_score__hl63

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 63 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0033 / 4.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.29 |
| residual Sharpe after momentum and reversal | 0.33 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.20 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 1.85 | 1.63 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.89 |
| Sharpe, gross, best-net half-life | 0.45 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.33** | 0.11 | -0.00 | 0.17 |
| unsmoothed (h0) | 0.45 | 0.33 | 0.11 | -0.00 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.24 | 0.05 | -0.08 | 0.03 | 0.39 | -0.00 | 0.25 | 0.02 | -0.16 | -0.25 | -0.25 | -0.31 | 0.16 | 0.26 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.45 | -0.06% | 0.34% | 2.7% |
| 2 | -0.07 | 0.40 | -0.08% | 0.30% | 2.4% |
| 5 | -0.08 | 0.38 | -0.09% | 0.29% | 2.3% |
| 10 | -0.08 | 0.37 | -0.09% | 0.28% | 2.2% |
| 20 | -0.10 | 0.34 | -0.12% | 0.27% | 2.1% |
| 40 | -0.15 | 0.27 | -0.19% | 0.26% | 2.1% |
| 60 | -0.18 | 0.23 | -0.22% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.62 | 0.03 | 0.62 | 0.03 | 0.62 | 0.03 |
| 2013 | -0.30 | -0.55 | -1.15 | -0.55 | -1.15 | -0.55 | -1.15 |
| 2014 | -0.08 | 0.67 | 0.13 | 0.67 | 0.13 | 0.67 | 0.13 |
| 2015 | 0.07 | 0.10 | -0.42 | 0.10 | -0.42 | 0.10 | -0.42 |
| 2016 | -0.10 | -0.39 | -0.96 | -0.39 | -0.96 | -0.39 | -0.96 |
| 2017 | 0.36 | 1.80 | 1.27 | 1.80 | 1.27 | 1.80 | 1.27 |
| 2018 | 0.30 | 1.08 | 0.52 | 1.08 | 0.52 | 1.08 | 0.52 |
| 2019 | 0.17 | 0.89 | 0.42 | 0.89 | 0.42 | 0.89 | 0.42 |
| 2020 | 0.38 | 0.93 | 0.51 | 0.93 | 0.51 | 0.93 | 0.51 |
| 2021 | 0.14 | -0.56 | -0.98 | -0.56 | -0.98 | -0.56 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.41% against 0.53%).
- Against the market: long side 0.17% a year (Sharpe 0.22), short side 0.30% (Sharpe 0.41; positive = its names lagged the market); long share 37%. Raw: long 8.05%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.85% | 1.13 | 0.35 |
| mid | -24% | -0.13% | -0.18 | 0.33 |
| high | -36% | -0.19% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.041% | -7.7% | 2475 |
| STRP@2013-08-01 |  | 0.031% | 5.8% | 565 |
| BOOT@2014-10-30 | BOOT | 0.030% | 5.7% | 1471 |
| ADPT@2014-06-25 | ADPT | 0.030% | 5.7% | 442 |
| TWP@2004-01-02 | TREX | 0.028% | 5.2% | 2517 |
| TERP@2014-07-18 |  | -0.028% | -5.2% | 1281 |
| ICPT@2012-10-11 | ICPT | 0.027% | 5.1% | 2014 |
| HEES@2006-01-31 | HEES | 0.027% | 5.1% | 2412 |
| RUBI@2014-04-02 | MGNI | -0.026% | -4.9% | 944 |
| TSLA@2010-06-29 | TSLA | -0.026% | -4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2352% | 4.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00081 | 281.1% | 0.2284% | 4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1879% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1822% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1631% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00091 | 172.2% | 0.1576% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00075 | 193.5% | 0.1447% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1355% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1340% | 2.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00159 | -73.9% | 0.1175% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.08 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **61,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
