# r2_pr17_predicted_jump_premium__annual_exit

As __annual, 0 once the event looks done (recent event or a gap at t).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 19% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.83 |
| residual Sharpe after momentum and reversal | 0.76 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.80 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 0.79 | 0.87 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.40 |
| Sharpe, gross, best-net half-life | 0.17 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.76** | 0.02 | 0.09 | 0.04 |
| unsmoothed (h0) | 0.91 | 0.76 | 0.02 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.01 | -0.00 | -0.01 | 0.11 | -0.11 | -0.07 | -0.26 | 0.01 | 0.03 | 0.06 | 0.14 | 0.05 | -0.09 | 0.11 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.91 | -2.26% | 3.59% | 28.5% |
| 2 | -0.96 | 0.56 | -1.62% | 2.32% | 18.4% |
| 5 | -1.11 | 0.22 | -1.69% | 1.78% | 14.1% |
| 10 | -1.22 | -0.03 | -1.67% | 1.38% | 11.0% |
| 20 | -1.11 | -0.11 | -1.46% | 1.07% | 8.5% |
| 40 | -0.72 | 0.05 | -0.99% | 0.81% | 6.4% |
| 60 | -0.48 | 0.17 | -0.69% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.04 | -0.06 | -0.06 | -0.16 | -0.14 | -0.20 | -0.28 | -0.30 | -0.18 | -0.15 | -0.13 | -0.11 | -0.20 | -0.16 | -0.02 | -0.16 | -0.12 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.21 | -0.42 | 2.21 | -0.42 | 0.40 | -0.30 |
| 2013 | 0.20 | 0.21 | -3.12 | 0.21 | -3.12 | 1.05 | 0.19 |
| 2014 | 0.44 | 1.73 | -0.98 | 1.73 | -0.98 | -0.11 | -0.95 |
| 2015 | 0.56 | 0.77 | -1.84 | 0.77 | -1.84 | 0.25 | -0.35 |
| 2016 | 0.15 | 2.24 | -0.58 | 2.24 | -0.58 | 2.01 | 1.43 |
| 2017 | -0.17 | 1.49 | -0.94 | 1.49 | -0.94 | -0.91 | -1.70 |
| 2018 | -0.48 | -1.22 | -4.01 | -1.22 | -4.01 | -1.36 | -2.12 |
| 2019 | -0.37 | -0.65 | -3.20 | -0.65 | -3.20 | -1.34 | -2.03 |
| 2020 | 0.51 | 1.79 | 0.51 | 1.79 | 0.51 | -0.56 | -1.04 |
| 2021 | -0.05 | 0.10 | -1.90 | 0.10 | -1.90 | 2.04 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 131% of the gross P&L (19% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.41% against 1.59%).
- Against the market: long side 1.63% a year (Sharpe 0.85), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 9.45%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.61% | 0.49 | 0.31 |
| mid | 29% | 0.46% | 0.47 | 0.33 |
| high | 32% | 0.51% | 0.57 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVAC@2016-12-28 | PVAC | 0.114% | 7.2% | 257 |
| GES@2004-01-02 | GES | -0.098% | -6.2% | 2517 |
| GIII@2004-01-02 | GIII | 0.087% | 5.5% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.077% | -4.9% | 2517 |
| PLT@2004-01-02 | POLY | 0.076% | 4.8% | 2517 |
| MOV@2004-01-02 | MOV | 0.069% | 4.3% | 2517 |
| BWS@2004-01-02 | CAL | -0.063% | -3.9% | 2517 |
| IDIX@2004-07-22 |  | 0.062% | 3.9% | 314 |
| BBBY@2004-01-02 | BBBY | -0.061% | -3.8% | 2496 |
| CREE@2004-01-02 | WOLF | -0.057% | -3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | BWS@2004-01-02 | CAL | 0.03318 | -32.5% | -1.0769% | -6.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00636 | 146.0% | 0.9288% | 5.9% |  |
| 2020-03-17 | NUS@2004-01-02 | NUS | 0.03759 | -20.3% | -0.7628% | -4.8% |  |
| 2020-03-17 | ATU@2004-01-02 | EPAC | 0.03935 | 19.0% | 0.7473% | 4.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00294 | 229.0% | 0.6741% | 4.3% |  |
| 2020-03-17 | AGX@2007-08-22 | AGX | 0.03307 | 14.2% | 0.4693% | 3.0% |  |
| 2020-03-17 | FIVE@2012-07-19 | FIVE | 0.03693 | 12.3% | 0.4554% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00245 | 171.6% | 0.4203% | 2.7% |  |
| 2020-03-17 | PLT@2004-01-02 | PLT | 0.03781 | 10.6% | 0.4012% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00192 | 199.7% | 0.3840% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **3,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
