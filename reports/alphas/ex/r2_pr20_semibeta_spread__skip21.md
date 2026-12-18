# r2_pr20_semibeta_spread__skip21

As the main one with the semibetas through t-22 (latest 21 sessions out).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.16 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -198% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.78 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / -0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.16 | -0.20 |
| residual Sharpe after momentum and reversal | 0.05 | -0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.20 |
| rank IC x 100 | -0.42 | -0.51 |
| IC t-stat | -2.78 | -3.02 |
| P&L t-stat, gross, unsmoothed | -0.51 | -0.60 |
| Sharpe, gross, best-net half-life | -0.20 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.43 |
| best-net half-life | 40 | 20 |
| style R² | 0.58 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.16 | **0.05** | -0.46 | 0.08 | 0.55 |
| unsmoothed (h0) | -0.16 | 0.05 | -0.46 | 0.08 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.15 | -0.08 | 0.06 | -0.04 | 0.06 | -0.72 | -0.06 | -0.20 | -0.12 | 0.24 | 0.29 | 0.21 | 0.24 | -0.09 | 0.58 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.16 | -1.73% | 1.02% | 8.1% |
| 2 | -0.49 | -0.21 | -1.41% | 0.57% | 4.5% |
| 5 | -0.46 | -0.22 | -1.31% | 0.44% | 3.5% |
| 10 | -0.43 | -0.21 | -1.22% | 0.38% | 3.0% |
| 20 | -0.40 | -0.19 | -1.14% | 0.34% | 2.7% |
| 40 | -0.40 | -0.20 | -1.12% | 0.31% | 2.5% |
| 60 | -0.42 | -0.23 | -1.20% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.49 | -0.48 | -0.48 | -0.47 | -0.46 | -0.45 | -0.45 | -0.47 | -0.49 | -0.48 | -0.46 | -0.46 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -0.08 | -0.58 | -0.08 | -0.58 | -0.32 | -0.57 |
| 2013 | -0.02 | -0.03 | -0.70 | -0.03 | -0.70 | 0.15 | -0.15 |
| 2014 | -0.46 | -0.33 | -0.87 | -0.33 | -0.87 | -0.22 | -0.47 |
| 2015 | -1.82 | -1.48 | -1.81 | -1.48 | -1.81 | -1.41 | -1.55 |
| 2016 | 0.09 | 0.59 | 0.13 | 0.59 | 0.13 | 0.72 | 0.53 |
| 2017 | -0.03 | -0.04 | -0.60 | -0.04 | -0.60 | 0.09 | -0.17 |
| 2018 | -0.99 | -0.88 | -1.30 | -0.88 | -1.30 | -0.54 | -0.74 |
| 2019 | -0.07 | 0.74 | 0.37 | 0.74 | 0.37 | 0.62 | 0.45 |
| 2020 | -0.19 | 1.00 | 0.60 | 1.00 | 0.60 | 0.05 | -0.14 |
| 2021 | -0.42 | -0.91 | -1.41 | -0.91 | -1.41 | -0.77 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.16

- Top 1% of name-days: -198% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.45% against -0.46%).
- Against the market: long side -0.26% a year (Sharpe -0.16), short side -0.21% (Sharpe -0.13; positive = its names lagged the market); long share 55%. Raw: long 7.61%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.09% | -0.07 | 0.36 |
| mid | 64% | -0.29% | -0.24 | 0.34 |
| high | 17% | -0.08% | -0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.036% | -7.8% | 2517 |
| CCw@2015-06-19 | CC | -0.036% | 7.8% | 1385 |
| SAGE@2014-07-18 | SAGE | 0.036% | -7.7% | 1638 |
| PI@2016-07-21 | PI | 0.033% | -7.1% | 1113 |
| TDSC@2004-01-02 | DDD | -0.033% | 7.1% | 2434 |
| EHTH@2006-10-13 | EHTH | -0.033% | 7.0% | 1824 |
| FPRX@2013-09-18 | FPRX | -0.031% | 6.8% | 1155 |
| BOOT@2014-10-30 | BOOT | 0.031% | -6.7% | 1471 |
| MED@2004-01-02 | MED | -0.031% | 6.7% | 2517 |
| CDIS@2004-01-02 | HLX | 0.031% | -6.7% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00130 | 199.7% | -0.2589% | 5.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00150 | 140.1% | -0.2098% | 4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00112 | 172.2% | -0.1938% | 4.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1844% | 4.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00162 | 109.7% | -0.1775% | 3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1711% | -3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1651% | -3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00107 | 145.0% | -0.1553% | 3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1463% | -3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00138 | 98.0% | -0.1348% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.39 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **5,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
