# r2_in10_buy_dip__ctr1_thr0

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= 0 (any fall), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 41% / 24% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.53 |
| residual Sharpe after momentum and reversal | 0.62 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.49 |
| rank IC x 100 | 0.23 | -0.12 |
| IC t-stat | 1.30 | -0.77 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.66 |
| Sharpe, gross, best-net half-life | 0.35 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.62** | 0.04 | -0.10 | 0.03 |
| unsmoothed (h0) | 0.52 | 0.62 | 0.04 | -0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.07 | 0.14 | -0.03 | -0.02 | -0.01 | 0.20 | 0.17 | 0.12 | 0.02 | -0.13 | -0.16 | -0.20 | -0.16 | 0.14 | 0.12 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.52 | -1.20% | 2.19% | 17.4% |
| 2 | -0.50 | 0.27 | -1.17% | 1.56% | 12.4% |
| 5 | -0.35 | 0.27 | -0.79% | 1.16% | 9.2% |
| 10 | -0.13 | 0.35 | -0.29% | 0.78% | 6.2% |
| 20 | -0.04 | 0.37 | -0.09% | 0.58% | 4.6% |
| 40 | -0.04 | 0.34 | -0.07% | 0.44% | 3.5% |
| 60 | -0.01 | 0.35 | -0.01% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.32 | 0.30 | 0.23 | 0.24 | 0.32 | 0.33 | 0.34 | 0.39 | 0.39 | 0.45 | 0.43 | 0.48 | 0.47 | 0.56 | 0.46 | 0.50 | 0.53 | 0.56 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.06 | 0.85 | 2.06 | 0.85 | 0.06 | -0.40 |
| 2013 | -0.30 | 0.07 | -1.08 | 0.07 | -1.08 | 0.40 | -0.04 |
| 2014 | 0.87 | -0.21 | -1.40 | -0.21 | -1.40 | 0.39 | -0.02 |
| 2015 | 0.68 | 0.77 | -0.19 | 0.77 | -0.19 | 1.42 | 1.05 |
| 2016 | -0.57 | 1.81 | 0.94 | 1.81 | 0.94 | -0.40 | -0.83 |
| 2017 | 0.49 | 0.11 | -1.10 | 0.11 | -1.10 | 0.71 | 0.32 |
| 2018 | -0.37 | -0.90 | -2.20 | -0.90 | -2.20 | 0.58 | 0.15 |
| 2019 | 0.79 | 1.83 | 0.57 | 1.83 | 0.57 | 0.64 | 0.28 |
| 2020 | -0.49 | 0.05 | -0.71 | 0.05 | -0.71 | 0.63 | 0.37 |
| 2021 | 1.01 | -0.44 | -1.32 | -0.44 | -1.32 | -1.00 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 142% of the gross P&L (41% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.19% against 1.21%).
- Against the market: long side 0.97% a year (Sharpe 0.39), short side 0.24% (Sharpe 0.09; positive = its names lagged the market); long share 80%. Raw: long 7.86%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 1.29% | 0.76 | 0.28 |
| mid | 10% | 0.12% | 0.06 | 0.26 |
| high | -17% | -0.21% | -0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.185% | 15.4% | 1110 |
| NVAX@2004-01-02 | NVAX | -0.141% | -11.7% | 852 |
| ASPS@2009-08-10 | ASPS | 0.123% | 10.2% | 1940 |
| MTDR@2012-02-02 | MTDR | 0.117% | 9.7% | 1701 |
| NNBR@2004-02-06 | NNBR | 0.112% | 9.3% | 1011 |
| VOG@2011-03-01 | EOX | -0.111% | -9.2% | 89 |
| EQT@2004-01-02 | EQT | 0.103% | 8.6% | 2164 |
| DBD@2004-01-02 | DBD | -0.098% | -8.2% | 1677 |
| SGMS@2004-01-02 | SGMS | 0.092% | 7.6% | 2164 |
| BAS@2005-12-09 | BAS | -0.092% | -7.6% | 1210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01453 | 67.6% | 0.9824% | 8.2% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01650 | 39.3% | -0.6484% | -5.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01628 | -34.4% | 0.5604% | 4.6% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.01102 | 44.1% | 0.4855% | 4.0% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00969 | 46.6% | 0.4511% | 3.7% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01682 | -26.7% | -0.4490% | -3.7% |  |
| 2017-01-09 | EXAS@2004-01-02 | EXAS | -0.02157 | 19.1% | -0.4113% | -3.4% |  |
| 2015-10-28 | SLCA@2012-02-01 | SLCA | 0.01827 | 22.3% | 0.4081% | 3.4% |  |
| 2020-07-07 | NVAX@2004-01-02 | NVAX | -0.01274 | 31.6% | -0.4027% | -3.3% |  |
| 2020-07-21 | TBK@2014-11-07 | TBK | 0.02419 | 15.6% | 0.3768% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.00 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **41,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
