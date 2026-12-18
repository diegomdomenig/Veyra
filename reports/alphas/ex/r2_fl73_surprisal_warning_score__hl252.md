# r2_fl73_surprisal_warning_score__hl252

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 252 sessions.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0038 / 5.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.21 |
| residual Sharpe after momentum and reversal | 0.25 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.12 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 2.27 | 1.72 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.62 |
| Sharpe, gross, best-net half-life | 0.38 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.19 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.25** | 0.12 | -0.00 | 0.19 |
| unsmoothed (h0) | 0.38 | 0.25 | 0.12 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.28 | 0.05 | -0.08 | 0.04 | 0.42 | 0.01 | 0.32 | -0.01 | -0.19 | -0.31 | -0.30 | -0.37 | 0.19 | 0.33 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.38 | -0.09% | 0.30% | 2.4% |
| 2 | -0.09 | 0.34 | -0.11% | 0.28% | 2.2% |
| 5 | -0.10 | 0.32 | -0.12% | 0.27% | 2.1% |
| 10 | -0.11 | 0.31 | -0.13% | 0.26% | 2.1% |
| 20 | -0.13 | 0.28 | -0.16% | 0.25% | 2.0% |
| 40 | -0.17 | 0.23 | -0.21% | 0.25% | 2.0% |
| 60 | -0.19 | 0.20 | -0.24% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.08 | -0.47 | 0.08 | -0.47 | 0.08 | -0.47 |
| 2013 | -0.18 | -0.39 | -0.92 | -0.39 | -0.92 | -0.39 | -0.92 |
| 2014 | -0.05 | 0.45 | -0.03 | 0.45 | -0.03 | 0.45 | -0.03 |
| 2015 | 0.11 | 0.36 | -0.08 | 0.36 | -0.08 | 0.36 | -0.08 |
| 2016 | -0.10 | -0.57 | -1.07 | -0.57 | -1.07 | -0.57 | -1.07 |
| 2017 | 0.44 | 1.81 | 1.32 | 1.81 | 1.32 | 1.81 | 1.32 |
| 2018 | 0.34 | 1.74 | 1.23 | 1.74 | 1.23 | 1.74 | 1.23 |
| 2019 | 0.20 | 0.90 | 0.46 | 0.90 | 0.46 | 0.90 | 0.46 |
| 2020 | 0.36 | 0.71 | 0.32 | 0.71 | 0.32 | 0.71 | 0.32 |
| 2021 | 0.12 | -0.95 | -1.32 | -0.95 | -1.32 | -0.95 | -1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.35% against 0.47%).
- Against the market: long side 0.15% a year (Sharpe 0.20), short side 0.27% (Sharpe 0.36; positive = its names lagged the market); long share 36%. Raw: long 8.03%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 0.74% | 0.96 | 0.35 |
| mid | -7% | -0.03% | -0.05 | 0.33 |
| high | -51% | -0.24% | -0.34 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.036% | -7.7% | 2475 |
| BOOT@2014-10-30 | BOOT | 0.034% | 7.2% | 1471 |
| STRP@2013-08-01 |  | 0.033% | 7.1% | 565 |
| TSLA@2010-06-29 | TSLA | -0.029% | -6.2% | 2517 |
| NTRA@2015-07-02 | NTRA | -0.028% | -5.9% | 838 |
| TERP@2014-07-18 |  | -0.028% | -5.9% | 1281 |
| ADPT@2014-06-25 | ADPT | 0.027% | 5.9% | 442 |
| HIBB@2004-01-02 | HIBB | -0.027% | -5.8% | 2517 |
| GME@2004-01-02 | GME | -0.027% | -5.8% | 2285 |
| ENTG@2004-01-02 | ENTG | 0.027% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2313% | 5.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2272% | 4.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00087 | 199.7% | 0.1740% | 3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1606% | 3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1539% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1534% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00078 | 171.6% | -0.1335% | -2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1305% | 2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00092 | 140.1% | 0.1283% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00075 | 170.8% | -0.1280% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.04 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **62,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
