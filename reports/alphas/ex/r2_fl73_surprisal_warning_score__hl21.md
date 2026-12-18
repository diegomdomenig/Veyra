# r2_fl73_surprisal_warning_score__hl21

FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; known by 15:30, member on the known day, same kind within 5 sessions counted once) of w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0; half-life 21 sessions (short-hold reading).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 38% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.34 |
| residual Sharpe after momentum and reversal | 0.42 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.27 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.76 | 1.99 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.04 |
| Sharpe, gross, best-net half-life | 0.51 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.42** | 0.08 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.51 | 0.42 | 0.08 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.18 | 0.06 | -0.07 | 0.00 | 0.34 | 0.00 | 0.20 | 0.03 | -0.13 | -0.20 | -0.19 | -0.26 | 0.12 | 0.18 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.51 | -0.06% | 0.35% | 2.8% |
| 2 | -0.08 | 0.45 | -0.08% | 0.31% | 2.5% |
| 5 | -0.09 | 0.43 | -0.09% | 0.29% | 2.3% |
| 10 | -0.09 | 0.41 | -0.09% | 0.28% | 2.2% |
| 20 | -0.11 | 0.38 | -0.12% | 0.27% | 2.1% |
| 40 | -0.17 | 0.30 | -0.19% | 0.26% | 2.1% |
| 60 | -0.21 | 0.25 | -0.23% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.74 | 0.09 | 0.74 | 0.09 | 0.74 | 0.09 |
| 2013 | -0.33 | -0.65 | -1.32 | -0.65 | -1.32 | -0.65 | -1.32 |
| 2014 | -0.06 | 0.84 | 0.23 | 0.84 | 0.23 | 0.84 | 0.23 |
| 2015 | 0.03 | 0.22 | -0.37 | 0.22 | -0.37 | 0.22 | -0.37 |
| 2016 | -0.11 | -0.05 | -0.70 | -0.05 | -0.70 | -0.05 | -0.70 |
| 2017 | 0.29 | 1.47 | 0.88 | 1.47 | 0.88 | 1.47 | 0.88 |
| 2018 | 0.34 | 1.21 | 0.58 | 1.21 | 0.58 | 1.21 | 0.58 |
| 2019 | 0.19 | 1.04 | 0.52 | 1.04 | 0.52 | 1.04 | 0.52 |
| 2020 | 0.34 | 0.62 | 0.12 | 0.62 | 0.12 | 0.62 | 0.12 |
| 2021 | 0.15 | -0.21 | -0.68 | -0.21 | -0.68 | -0.21 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 17% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.44% against 0.54%).
- Against the market: long side 0.21% a year (Sharpe 0.33), short side 0.26% (Sharpe 0.39; positive = its names lagged the market); long share 45%. Raw: long 8.09%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 0.79% | 1.16 | 0.34 |
| mid | -21% | -0.12% | -0.18 | 0.33 |
| high | -25% | -0.14% | -0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.035% | -6.4% | 2475 |
| SIG@2004-11-16 | SIG | 0.031% | 5.7% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.029% | 5.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.028% | 5.2% | 442 |
| PRTA@2012-12-21 | PRTA | 0.028% | 5.1% | 1911 |
| BCEI@2011-12-15 |  | -0.027% | -5.0% | 1590 |
| AMHC@2004-01-02 | TVTY | -0.027% | -5.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.026% | -4.8% | 2517 |
| STRP@2013-08-01 |  | 0.025% | 4.6% | 565 |
| LAD@2004-01-02 | LAD | 0.025% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2008% | 3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1931% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1907% | 3.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1658% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1382% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1283% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00086 | 140.1% | 0.1207% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00060 | 193.5% | 0.1163% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00079 | 145.0% | 0.1149% | 2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00109 | 103.9% | -0.1129% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | -0.09 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **63,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
