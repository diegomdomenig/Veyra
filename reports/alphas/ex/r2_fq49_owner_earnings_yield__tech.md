# r2_fq49_owner_earnings_yield__tech

The main score within technology and drugs (2-digit SIC 28, 35, 36, 38, 73; names outside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3194% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -1.39% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | -0.03 |
| residual Sharpe after momentum and reversal | 0.17 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.09 |
| rank IC x 100 | 0.08 | 0.35 |
| IC t-stat | 0.47 | 1.98 |
| P&L t-stat, gross, unsmoothed | -0.03 | -0.09 |
| Sharpe, gross, best-net half-life | -0.01 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.13 |
| best-net half-life | 0 | 0 |
| style R² | 0.66 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **0.17** | -0.53 | 0.05 | 0.26 |
| unsmoothed (h0) | -0.01 | 0.17 | -0.53 | 0.05 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.41 | 0.01 | 0.05 | -0.16 | -0.46 | -0.03 | -0.44 | 0.09 | 0.41 | 0.42 | 0.63 | 0.42 | -0.38 | 0.66 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | -0.01 | -0.80% | 0.51% | 4.0% |
| 2 | -0.23 | -0.10 | -1.10% | 0.37% | 3.0% |
| 5 | -0.28 | -0.15 | -1.32% | 0.34% | 2.7% |
| 10 | -0.31 | -0.19 | -1.49% | 0.32% | 2.5% |
| 20 | -0.35 | -0.23 | -1.67% | 0.31% | 2.5% |
| 40 | -0.39 | -0.27 | -1.83% | 0.31% | 2.4% |
| 60 | -0.40 | -0.28 | -1.87% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.02 | 0.02 | -0.00 | 0.00 | -0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.04 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.42 | 0.07 | 0.42 | 0.07 | 0.42 | 0.07 |
| 2013 | 0.72 | 1.45 | 1.14 | 1.45 | 1.14 | 1.45 | 1.14 |
| 2014 | 0.47 | 0.55 | 0.30 | 0.55 | 0.30 | 0.55 | 0.30 |
| 2015 | -0.24 | -0.41 | -0.59 | -0.41 | -0.59 | -0.41 | -0.59 |
| 2016 | 0.97 | 2.03 | 1.85 | 2.03 | 1.85 | 2.03 | 1.85 |
| 2017 | -0.27 | -1.60 | -1.80 | -1.60 | -1.80 | -1.60 | -1.80 |
| 2018 | -0.43 | -0.70 | -0.89 | -0.70 | -0.89 | -0.70 | -0.89 |
| 2019 | -0.39 | -0.37 | -0.53 | -0.37 | -0.53 | -0.37 | -0.53 |
| 2020 | -1.23 | -1.40 | -1.49 | -1.40 | -1.49 | -1.40 | -1.49 |
| 2021 | 0.77 | 1.65 | 1.52 | 1.65 | 1.52 | 1.65 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: 3194% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.35% against -0.04%).
- Against the market: long side 1.35% a year (Sharpe 0.58), short side -1.39% (Sharpe -0.30; positive = its names lagged the market); long share -3396%. Raw: long 9.23%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2464% | 1.00% | 0.43 | 0.39 |
| mid | 2214% | -0.90% | -0.40 | 0.32 |
| high | 350% | -0.14% | -0.10 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HEES@2006-01-31 | HEES | 0.122% | -300.2% | 2412 |
| AVII@2004-01-02 | SRPT | -0.115% | 283.2% | 2327 |
| MNK@2013-07-01 | MNK | -0.103% | 252.5% | 1302 |
| MOV@2004-01-02 | MOV | 0.096% | -236.0% | 2454 |
| USNA@2004-01-02 | USNA | 0.094% | -229.9% | 2466 |
| ITCI@2014-01-31 | ITCI | -0.091% | 223.7% | 1595 |
| ALNY@2004-05-28 | ALNY | -0.089% | 218.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.088% | 215.0% | 1532 |
| SGMS@2004-01-02 | SGMS | 0.083% | -204.8% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.081% | -200.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00289 | 168.1% | -0.4852% | 119.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00544 | 87.7% | 0.4771% | -117.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00202 | 230.9% | -0.4661% | 114.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00241 | 171.6% | -0.4138% | 101.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00204 | 193.5% | -0.3942% | 97.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00131 | 281.1% | -0.3679% | 90.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00361 | 91.1% | 0.3288% | -80.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00142 | 199.7% | -0.2835% | 69.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00156 | 172.2% | -0.2692% | 66.2% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00425 | -60.4% | -0.2568% | 63.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.02 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **58,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
