# r2_fl73_surprisal_warning_score__eq

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; equal weights; half-life 126 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0035 / 5.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.27 |
| residual Sharpe after momentum and reversal | 0.33 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.17 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.08 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.82 |
| Sharpe, gross, best-net half-life | 0.44 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.33** | 0.11 | -0.01 | 0.18 |
| unsmoothed (h0) | 0.44 | 0.33 | 0.11 | -0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.26 | 0.06 | -0.09 | 0.02 | 0.41 | 0.01 | 0.28 | 0.02 | -0.17 | -0.27 | -0.26 | -0.33 | 0.18 | 0.29 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.44 | -0.04% | 0.33% | 2.6% |
| 2 | -0.05 | 0.41 | -0.06% | 0.29% | 2.3% |
| 5 | -0.05 | 0.39 | -0.07% | 0.28% | 2.2% |
| 10 | -0.05 | 0.38 | -0.06% | 0.27% | 2.2% |
| 20 | -0.07 | 0.35 | -0.09% | 0.26% | 2.1% |
| 40 | -0.11 | 0.29 | -0.14% | 0.26% | 2.0% |
| 60 | -0.14 | 0.26 | -0.18% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.50 | -0.06 | 0.50 | -0.06 | 0.50 | -0.06 |
| 2013 | -0.26 | -0.42 | -0.99 | -0.42 | -0.99 | -0.42 | -0.99 |
| 2014 | -0.08 | 0.35 | -0.17 | 0.35 | -0.17 | 0.35 | -0.17 |
| 2015 | 0.12 | 0.42 | -0.06 | 0.42 | -0.06 | 0.42 | -0.06 |
| 2016 | -0.14 | -0.51 | -1.05 | -0.51 | -1.05 | -0.51 | -1.05 |
| 2017 | 0.40 | 2.02 | 1.50 | 2.02 | 1.50 | 2.02 | 1.50 |
| 2018 | 0.32 | 1.14 | 0.60 | 1.14 | 0.60 | 1.14 | 0.60 |
| 2019 | 0.18 | 0.76 | 0.32 | 0.76 | 0.32 | 0.76 | 0.32 |
| 2020 | 0.38 | 0.78 | 0.37 | 0.78 | 0.37 | 0.78 | 0.37 |
| 2021 | 0.20 | -0.45 | -0.86 | -0.45 | -0.86 | -0.45 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -10% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.41% against 0.53%).
- Against the market: long side 0.19% a year (Sharpe 0.24), short side 0.29% (Sharpe 0.41; positive = its names lagged the market); long share 39%. Raw: long 8.07%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | 0.81% | 1.08 | 0.35 |
| mid | -13% | -0.07% | -0.10 | 0.33 |
| high | -38% | -0.20% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.039% | -7.3% | 2475 |
| STRP@2013-08-01 |  | 0.031% | 5.9% | 565 |
| BOOT@2014-10-30 | BOOT | 0.031% | 5.8% | 1471 |
| ADPT@2014-06-25 | ADPT | 0.029% | 5.5% | 442 |
| TERP@2014-07-18 |  | -0.028% | -5.3% | 1281 |
| HIBB@2004-01-02 | HIBB | -0.027% | -5.0% | 2517 |
| HEES@2006-01-31 | HEES | 0.027% | 5.0% | 2412 |
| ICPT@2012-10-11 | ICPT | 0.026% | 5.0% | 2014 |
| LAD@2004-01-02 | LAD | 0.026% | 4.9% | 2517 |
| TWP@2004-01-02 | TREX | 0.026% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00081 | 281.1% | 0.2284% | 4.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2262% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1994% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00092 | 199.7% | 0.1841% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1573% | 3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1548% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00075 | 193.5% | 0.1443% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1351% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1342% | 2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00118 | 95.2% | -0.1125% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | -0.05 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **61,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
