# r2_sh76_constraint_x_disagreement__in_dislo20

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); mirror: inside the fifth with the least disagreement only (DIS <= -0.3; gated): -xr(CI) (the thesis predicts little here).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 11% / 114% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.10 |
| residual Sharpe after momentum and reversal | 0.32 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.10 |
| rank IC x 100 | 0.01 | 0.06 |
| IC t-stat | 0.32 | 0.85 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.30 |
| Sharpe, gross, best-net half-life | 0.18 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.32** | -0.07 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.27 | 0.32 | -0.07 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | -0.30 | -0.12 | 0.25 | -0.49 | -0.20 | -0.03 | -0.09 | 0.06 | 0.13 | 0.17 | 0.26 | 0.15 | -0.22 | 0.38 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.27 | -1.40% | 1.67% | 13.2% |
| 2 | -0.50 | 0.23 | -0.92% | 1.10% | 8.7% |
| 5 | -0.45 | 0.15 | -0.81% | 0.83% | 6.6% |
| 10 | -0.42 | 0.10 | -0.71% | 0.63% | 5.0% |
| 20 | -0.34 | 0.09 | -0.56% | 0.47% | 3.7% |
| 40 | -0.24 | 0.14 | -0.39% | 0.36% | 2.8% |
| 60 | -0.18 | 0.18 | -0.28% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.01 | -0.01 | -0.01 | 0.00 | 0.00 | 0.04 | 0.01 | 0.03 | 0.04 | 0.05 | 0.05 | 0.04 | 0.03 | 0.02 | -0.01 | 0.00 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.97 | 0.84 | 1.97 | 0.84 | 1.28 | 0.84 |
| 2013 | -0.17 | -2.31 | -3.75 | -2.31 | -3.75 | -1.64 | -2.15 |
| 2014 | -0.12 | -0.74 | -2.07 | -0.74 | -2.07 | -0.77 | -1.31 |
| 2015 | 0.10 | 0.96 | -0.34 | 0.96 | -0.34 | -0.05 | -0.49 |
| 2016 | 0.17 | 3.04 | 1.92 | 3.04 | 1.92 | 3.20 | 2.79 |
| 2017 | -0.04 | -0.96 | -2.38 | -0.96 | -2.38 | -0.02 | -0.47 |
| 2018 | -0.04 | 0.56 | -0.40 | 0.56 | -0.40 | 1.02 | 0.66 |
| 2019 | -0.01 | 0.15 | -0.88 | 0.15 | -0.88 | -0.20 | -0.57 |
| 2020 | -0.21 | -1.00 | -1.62 | -1.00 | -1.62 | -1.65 | -1.89 |
| 2021 | 0.33 | 1.24 | 0.25 | 1.24 | 0.25 | 1.56 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: 114%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.44% against 0.51%).
- Against the market: long side 0.73% a year (Sharpe 0.28), short side -0.22% (Sharpe -0.10; positive = its names lagged the market); long share 143%. Raw: long 8.61%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 400% | 2.05% | 0.85 | 0.43 |
| mid | -161% | -0.83% | -0.64 | 0.20 |
| high | -139% | -0.71% | -0.57 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTEC@2004-01-02 | TTEC | 0.135% | 26.2% | 2265 |
| MORN@2005-05-03 | MORN | 0.075% | 14.5% | 2272 |
| MGRC@2004-01-02 | MGRC | 0.070% | 13.7% | 1459 |
| MSFT@2004-01-02 | MSFT | 0.069% | 13.4% | 2516 |
| NNI@2004-01-02 | NNI | 0.064% | 12.5% | 2190 |
| IGTE@2004-01-02 | IGTE | 0.059% | 11.5% | 415 |
| ADBE@2004-01-02 | ADBE | 0.059% | 11.5% | 1526 |
| CLR@2007-05-15 | CLR | -0.059% | -11.4% | 1432 |
| GOOGL@2014-04-03 | GOOGL | 0.057% | 11.2% | 1534 |
| MODI@2004-01-02 | MOD | 0.055% | 10.6% | 821 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00557 | 69.6% | 0.3881% | 7.6% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | 0.00923 | 32.7% | 0.3020% | 5.9% |  |
| 2019-10-29 | AMKR@2004-01-02 | AMKR | 0.00639 | 34.7% | 0.2213% | 4.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00453 | -48.4% | 0.2196% | 4.3% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00330 | 65.8% | 0.2171% | 4.2% |  |
| 2012-11-28 | SHS@2004-01-02 | SHS | 0.00640 | 33.9% | 0.2168% | 4.2% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00366 | 58.6% | -0.2147% | -4.2% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00407 | 52.1% | 0.2122% | 4.1% |  |
| 2012-02-10 | CIE@2009-12-16 | CIE | 0.00604 | 32.6% | 0.1965% | 3.8% |  |
| 2020-03-20 | IPAR@2004-01-02 | IPAR | 0.00696 | -28.2% | -0.1965% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **79,809**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
