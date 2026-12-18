# r2_in10_buy_dip__ctr1_thr1_large

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 20 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 45% / -18% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.88 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0039 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.76 |
| residual Sharpe after momentum and reversal | 0.72 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.75 |
| rank IC x 100 | -0.31 | -0.03 |
| IC t-stat | -1.88 | -0.16 |
| P&L t-stat, gross, unsmoothed | 1.81 | 2.20 |
| Sharpe, gross, best-net half-life | 0.47 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.26 |
| best-net half-life | 60 | 0 |
| style R² | 0.24 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.72** | 0.12 | -0.13 | 0.06 |
| unsmoothed (h0) | 0.64 | 0.72 | 0.12 | -0.13 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.22 | -0.02 | 0.00 | 0.08 | 0.32 | 0.12 | 0.24 | 0.01 | -0.21 | -0.30 | -0.25 | -0.30 | 0.19 | 0.24 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.64 | 0.01% | 1.78% | 14.1% |
| 2 | 0.07 | 0.53 | 0.21% | 1.27% | 10.1% |
| 5 | -0.22 | 0.17 | -0.72% | 1.09% | 8.7% |
| 10 | -0.16 | 0.17 | -0.55% | 0.89% | 7.1% |
| 20 | -0.08 | 0.17 | -0.26% | 0.56% | 4.4% |
| 40 | 0.16 | 0.41 | 0.44% | 0.40% | 3.2% |
| 60 | 0.23 | 0.47 | 0.57% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.23 | -0.20 | -0.13 | -0.12 | 0.05 | -0.04 | -0.03 | -0.00 | 0.21 | 0.24 | 0.32 | 0.23 | 0.27 | 0.36 | 0.29 | 0.34 | 0.21 | 0.18 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.20 | -0.97 | -0.20 | -0.97 | -0.22 | -0.51 |
| 2013 | -0.88 | 1.21 | 0.47 | 1.21 | 0.47 | -0.21 | -0.46 |
| 2014 | -0.31 | 0.08 | -0.57 | 0.08 | -0.57 | 0.12 | -0.18 |
| 2015 | -0.20 | 2.99 | 2.35 | 2.99 | 2.35 | 1.18 | 0.93 |
| 2016 | -0.86 | -1.85 | -2.53 | -1.85 | -2.53 | -1.20 | -1.45 |
| 2017 | -0.33 | 1.16 | 0.45 | 1.16 | 0.45 | 1.88 | 1.63 |
| 2018 | -0.69 | 0.35 | -0.56 | 0.35 | -0.56 | 1.57 | 1.28 |
| 2019 | 0.33 | 0.81 | 0.03 | 0.81 | 0.03 | -0.47 | -0.72 |
| 2020 | -0.24 | 1.37 | 0.94 | 1.37 | 0.94 | 1.59 | 1.40 |
| 2021 | -0.09 | 0.15 | -0.32 | 0.15 | -0.32 | -0.00 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 101% of the gross P&L (45% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.87% against 1.94%).
- Against the market: long side -0.67% a year (Sharpe -0.23), short side 2.62% (Sharpe 0.78; positive = its names lagged the market); long share -35%. Raw: long 4.40%, short -2.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 10% | 0.20% | 0.09 | 0.20 |
| high | 90% | 1.74% | 0.64 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | 0.255% | 13.2% | 1186 |
| NVAX@2004-01-02 | NVAX | -0.210% | -10.8% | 538 |
| AVZ@2004-01-02 | IVZ | -0.206% | -10.6% | 1515 |
| SM@2004-01-02 | SM | -0.190% | -9.8% | 1406 |
| MAXR@2017-10-10 | MAXR | -0.187% | -9.7% | 102 |
| MCP@2010-07-29 | MCP | 0.186% | 9.6% | 277 |
| AMC@2013-12-18 | AMC | 0.185% | 9.5% | 335 |
| BLNK@2018-02-14 | BLNK | 0.183% | 9.4% | 157 |
| CRK@2004-01-02 | CRK | -0.182% | -9.4% | 280 |
| UAUA@2006-02-02 | UAL | -0.174% | -9.0% | 1515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.03560 | 39.3% | -1.3989% | -7.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01130 | 95.2% | 1.0763% | 5.6% |  |
| 2020-04-27 | KSS@2004-01-02 | KSS | -0.05855 | 17.7% | -1.0375% | -5.4% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.03053 | 27.8% | 0.8490% | 4.4% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.02281 | -36.7% | -0.8360% | -4.3% |  |
| 2020-09-23 | BLNK@2018-02-14 | BLNK | 0.05486 | -14.3% | -0.7854% | -4.1% |  |
| 2014-10-03 | CLF@2004-01-02 | CLF | -0.04592 | -16.8% | 0.7714% | 4.0% |  |
| 2016-01-21 | DVN@2004-01-02 | DVN | -0.06251 | 12.0% | -0.7499% | -3.9% |  |
| 2021-06-02 | NVAX@2004-01-02 | NVAX | -0.04183 | 17.8% | -0.7451% | -3.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01153 | -64.1% | 0.7392% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.32 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **41,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
