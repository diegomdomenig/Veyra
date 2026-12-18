# r2_in10_buy_dip__large

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, decayed over 20 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.36 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.27 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 40% / 108% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0061 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.72% / 0.79% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.08 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.28 | -0.17 |
| residual Sharpe after momentum and reversal | -0.36 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.08 |
| rank IC x 100 | 0.25 | 0.10 |
| IC t-stat | 1.01 | 0.31 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.58 |
| Sharpe, gross, best-net half-life | -0.38 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.27 |
| best-net half-life | 2 | 2 |
| style R² | 0.11 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.28 | **-0.36** | -0.09 | 0.10 | 0.06 |
| unsmoothed (h0) | -0.28 | -0.36 | -0.09 | 0.10 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | -0.07 | -0.02 | 0.01 | 0.02 | -0.19 | -0.21 | -0.10 | -0.01 | 0.11 | 0.15 | 0.17 | 0.15 | -0.06 | 0.11 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.28 | -1.56% | 0.86% | 6.8% |
| 2 | -0.68 | -0.38 | -1.65% | 0.65% | 5.1% |
| 5 | -0.95 | -0.68 | -2.44% | 0.59% | 4.7% |
| 10 | -0.92 | -0.68 | -2.71% | 0.59% | 4.7% |
| 20 | -0.85 | -0.65 | -2.95% | 0.51% | 4.1% |
| 40 | -0.88 | -0.70 | -2.98% | 0.38% | 3.0% |
| 60 | -0.78 | -0.61 | -2.48% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.37 | 0.28 | 0.16 | 0.10 | 0.04 | 0.08 | 0.13 | 0.24 | 0.30 | 0.23 | 0.29 | 0.33 | 0.30 | 0.35 | 0.25 | 0.40 | 0.28 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | -0.90 | -1.41 | -0.90 | -1.41 | -1.56 | -1.93 |
| 2013 | 2.54 | -1.53 | -1.90 | -1.53 | -1.90 | -1.39 | -1.67 |
| 2014 | 0.44 | 0.00 | -0.40 | 0.00 | -0.40 | -0.29 | -0.60 |
| 2015 | 0.59 | -2.43 | -2.93 | -2.43 | -2.93 | -2.44 | -2.79 |
| 2016 | -0.30 | 0.45 | -0.14 | 0.45 | -0.14 | 0.77 | 0.31 |
| 2017 | 0.67 | 0.60 | 0.25 | 0.60 | 0.25 | 0.08 | -0.18 |
| 2018 | -0.17 | -0.38 | -0.95 | -0.38 | -0.95 | -0.77 | -1.19 |
| 2019 | 0.14 | 1.29 | 0.69 | 1.29 | 0.69 | 0.87 | 0.51 |
| 2020 | -1.11 | -0.84 | -1.04 | -0.84 | -1.04 | -0.36 | -0.49 |
| 2021 | -0.30 | 0.09 | -0.18 | 0.09 | -0.18 | 0.76 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.28

- Top 1% of name-days: 61% of the gross P&L (40% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.58% against -0.63%).
- Against the market: long side -1.44% a year (Sharpe -0.49), short side 0.81% (Sharpe 0.47; positive = its names lagged the market); long share 227%. Raw: long -0.11%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 20% | -0.13% | -0.08 | 0.10 |
| high | 80% | -0.50% | -0.29 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.274% | 43.5% | 499 |
| OAS@2010-06-17 | OAS | -0.232% | 36.9% | 599 |
| CRC@2014-12-01 | CRC | 0.170% | -27.0% | 238 |
| SM@2004-01-02 | SM | 0.143% | -22.7% | 701 |
| APC@2004-01-02 |  | -0.134% | 21.3% | 617 |
| EAT@2004-01-02 | EAT | -0.132% | 20.9% | 732 |
| CRK@2004-01-02 | CRK | -0.112% | 17.9% | 129 |
| SIX@2010-06-21 | SIX | -0.106% | 16.8% | 657 |
| ATW@2004-01-02 | ATW | -0.102% | 16.3% | 405 |
| SCTY@2012-12-13 |  | 0.099% | -15.8% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.01950 | -64.1% | -1.2505% | 19.9% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.03270 | 38.0% | 1.2420% | -19.8% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01985 | -52.5% | -1.0425% | 16.6% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.03398 | -27.2% | -0.9236% | 14.7% |  |
| 2012-12-10 | MCP@2010-07-29 | MCP | 0.03163 | 19.7% | 0.6228% | -9.9% |  |
| 2014-12-17 | BCEI@2011-12-15 | BCEI | 0.03563 | 17.5% | 0.6227% | -9.9% |  |
| 2020-03-06 | MTDR@2012-02-02 | MTDR | 0.02189 | -27.9% | -0.6117% | 9.7% |  |
| 2014-12-08 | OAS@2010-06-17 | OAS | 0.03566 | -15.5% | -0.5535% | 8.8% |  |
| 2019-06-21 | PBF@2012-12-13 | PBF | 0.04747 | 11.3% | 0.5357% | -8.5% |  |
| 2014-11-28 | WPXw@2011-12-12 | WPX | 0.03432 | -15.0% | -0.5157% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.21 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **40,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
