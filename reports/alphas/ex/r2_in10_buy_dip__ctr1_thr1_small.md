# r2_in10_buy_dip__ctr1_thr1_small

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 20 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 42% / 29% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -4.19 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 14.5% |
| cost-model cost a year | 18.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.22% / -0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.87 |
| residual Sharpe after momentum and reversal | 0.99 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.87 |
| rank IC x 100 | 0.23 | 0.05 |
| IC t-stat | 1.41 | 0.29 |
| P&L t-stat, gross, unsmoothed | 2.94 | 3.00 |
| Sharpe, gross, best-net half-life | 0.84 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.99** | -0.10 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.84 | 0.99 | -0.10 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.01 | 0.00 | -0.06 | 0.00 | -0.13 | 0.09 | -0.05 | 0.01 | 0.05 | 0.03 | -0.02 | 0.03 | -0.06 | 0.04 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.84 | 0.74% | 1.83% | 14.5% |
| 2 | -0.07 | 0.40 | -0.22% | 1.31% | 10.4% |
| 5 | 0.00 | 0.42 | 0.01% | 1.14% | 9.1% |
| 10 | 0.04 | 0.39 | 0.13% | 0.93% | 7.4% |
| 20 | -0.21 | 0.06 | -0.66% | 0.61% | 4.8% |
| 40 | -0.27 | -0.01 | -0.74% | 0.45% | 3.6% |
| 60 | -0.28 | -0.03 | -0.74% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.13 | 0.26 | 0.05 | 0.08 | 0.06 | 0.04 | 0.15 | 0.17 | 0.05 | 0.09 | 0.10 | 0.31 | 0.17 | 0.15 | 0.28 | 0.31 | 0.40 | 0.41 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.37 | 0.73 | 1.37 | 0.73 | 1.37 | 0.73 |
| 2013 | 0.02 | -0.39 | -0.99 | -0.39 | -0.99 | -0.39 | -0.99 |
| 2014 | 0.57 | 0.27 | -0.45 | 0.27 | -0.45 | 0.27 | -0.45 |
| 2015 | 0.65 | 0.46 | -0.14 | 0.46 | -0.14 | 0.46 | -0.14 |
| 2016 | -0.98 | 2.10 | 1.46 | 2.10 | 1.46 | 2.10 | 1.46 |
| 2017 | 0.54 | 0.91 | 0.22 | 0.91 | 0.22 | 0.91 | 0.22 |
| 2018 | 0.23 | -0.01 | -0.73 | -0.01 | -0.73 | -0.01 | -0.73 |
| 2019 | 0.17 | 1.41 | 0.73 | 1.41 | 0.73 | 1.41 | 0.73 |
| 2020 | -0.39 | 0.73 | 0.31 | 0.73 | 0.31 | 0.73 | 0.31 |
| 2021 | 1.23 | 1.61 | 1.03 | 1.61 | 1.03 | 1.61 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 139% of the gross P&L (42% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.74% against 2.71%).
- Against the market: long side 3.22% a year (Sharpe 0.87), short side -0.49% (Sharpe -0.16; positive = its names lagged the market); long share 118%. Raw: long 8.31%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.65% | 0.60 | 0.40 |
| mid | 39% | 1.06% | 0.51 | 0.20 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.405% | 14.9% | 1162 |
| HEES@2006-01-31 | HEES | -0.285% | -10.5% | 1473 |
| DXPE@2004-01-02 | DXPE | -0.228% | -8.4% | 1356 |
| MINI@2004-01-02 | MINI | -0.223% | -8.2% | 1344 |
| ESPR@2013-06-26 | ESPR | 0.204% | 7.5% | 675 |
| PTLA@2013-05-22 | PTLA | 0.193% | 7.1% | 471 |
| AXK@2004-01-02 | AXDX | 0.188% | 6.9% | 785 |
| SNTA@2007-02-06 | MDGL | 0.181% | 6.7% | 660 |
| MDCA@2004-01-02 | MDCA | 0.174% | 6.4% | 456 |
| VSTO@2015-02-10 | VSTO | 0.171% | 6.3% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.03751 | 46.6% | 1.7467% | 6.4% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.03748 | 44.1% | 1.6516% | 6.1% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.04411 | -26.7% | -1.1779% | -4.3% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.02312 | -41.0% | -0.9474% | -3.5% |  |
| 2021-03-25 | ICPT@2012-10-11 | ICPT | 0.04228 | 22.0% | 0.9286% | 3.4% |  |
| 2015-10-06 | UNT@2004-01-02 | UNT | 0.02844 | 31.4% | 0.8921% | 3.3% |  |
| 2020-12-07 | CVM@2004-01-02 | CVM | -0.04798 | 18.5% | -0.8862% | -3.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01204 | -61.3% | 0.7375% | 2.7% |  |
| 2013-06-21 | SNTA@2007-02-06 | SNTA | 0.05884 | 12.5% | 0.7336% | 2.7% |  |
| 2017-02-27 | ASPS@2009-08-10 | ASPS | 0.09753 | 7.3% | 0.7145% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.21 | -3.84 |

## Trials

Trials in this window, every evaluation counted: **41,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
