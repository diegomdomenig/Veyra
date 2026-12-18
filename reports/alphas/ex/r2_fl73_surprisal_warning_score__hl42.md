# r2_fl73_surprisal_warning_score__hl42

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 42 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.30 |
| residual Sharpe after momentum and reversal | 0.33 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.20 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.75 | 1.53 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.90 |
| Sharpe, gross, best-net half-life | 0.45 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.25 | 0.29 |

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
| -0.01 | 0.02 | 0.24 | 0.05 | -0.08 | 0.03 | 0.39 | -0.01 | 0.24 | 0.02 | -0.16 | -0.24 | -0.24 | -0.30 | 0.16 | 0.25 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.45 | -0.07% | 0.34% | 2.7% |
| 2 | -0.07 | 0.40 | -0.09% | 0.31% | 2.4% |
| 5 | -0.08 | 0.38 | -0.10% | 0.29% | 2.3% |
| 10 | -0.08 | 0.37 | -0.10% | 0.28% | 2.2% |
| 20 | -0.10 | 0.34 | -0.12% | 0.27% | 2.1% |
| 40 | -0.16 | 0.27 | -0.19% | 0.26% | 2.1% |
| 60 | -0.18 | 0.23 | -0.23% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.70 | 0.10 | 0.70 | 0.10 | 0.70 | 0.10 |
| 2013 | -0.31 | -0.63 | -1.24 | -0.63 | -1.24 | -0.63 | -1.24 |
| 2014 | -0.08 | 0.72 | 0.17 | 0.72 | 0.17 | 0.72 | 0.17 |
| 2015 | 0.07 | 0.07 | -0.46 | 0.07 | -0.46 | 0.07 | -0.46 |
| 2016 | -0.11 | -0.36 | -0.94 | -0.36 | -0.94 | -0.36 | -0.94 |
| 2017 | 0.35 | 1.82 | 1.28 | 1.82 | 1.28 | 1.82 | 1.28 |
| 2018 | 0.29 | 0.99 | 0.42 | 0.99 | 0.42 | 0.99 | 0.42 |
| 2019 | 0.18 | 0.90 | 0.44 | 0.90 | 0.44 | 0.90 | 0.44 |
| 2020 | 0.38 | 0.93 | 0.50 | 0.93 | 0.50 | 0.93 | 0.50 |
| 2021 | 0.13 | -0.58 | -1.00 | -0.58 | -1.00 | -0.58 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.41% against 0.53%).
- Against the market: long side 0.18% a year (Sharpe 0.23), short side 0.29% (Sharpe 0.40; positive = its names lagged the market); long share 38%. Raw: long 8.06%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.85% | 1.14 | 0.35 |
| mid | -24% | -0.13% | -0.18 | 0.33 |
| high | -37% | -0.20% | -0.31 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.042% | -7.9% | 2475 |
| STRP@2013-08-01 |  | 0.031% | 5.8% | 565 |
| BOOT@2014-10-30 | BOOT | 0.030% | 5.6% | 1471 |
| ADPT@2014-06-25 | ADPT | 0.030% | 5.6% | 442 |
| TWP@2004-01-02 | TREX | 0.028% | 5.4% | 2517 |
| TERP@2014-07-18 |  | -0.027% | -5.1% | 1281 |
| HEES@2006-01-31 | HEES | 0.027% | 5.1% | 2412 |
| ICPT@2012-10-11 | ICPT | 0.027% | 5.1% | 2014 |
| FLGT@2016-09-29 | FLGT | 0.026% | 5.0% | 442 |
| AMHC@2004-01-02 | TVTY | -0.026% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2345% | 4.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00081 | 281.1% | 0.2273% | 4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1926% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1877% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1625% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00091 | 172.2% | 0.1573% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00074 | 193.5% | 0.1432% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1354% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1344% | 2.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00160 | -73.9% | 0.1181% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.08 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **63,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
