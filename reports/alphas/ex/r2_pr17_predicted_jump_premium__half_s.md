# r2_pr17_predicted_jump_premium__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 160% / 29% / 40% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.70 |
| residual Sharpe after momentum and reversal | 0.78 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.64 |
| rank IC x 100 | 0.34 | 0.40 |
| IC t-stat | 2.87 | 2.90 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.24 |
| Sharpe, gross, best-net half-life | 0.28 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.78** | 0.00 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.78 | 0.00 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.17 | -0.08 | 0.06 | 0.00 | -0.03 | 0.07 | -0.00 | -0.04 | 0.06 | 0.00 | -0.01 | 0.17 | 0.02 | -0.01 | 0.08 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.71 | -3.47% | 5.80% | 46.0% |
| 2 | -0.61 | 0.48 | -1.94% | 3.21% | 25.4% |
| 5 | -0.65 | 0.26 | -1.67% | 2.08% | 16.5% |
| 10 | -0.72 | 0.08 | -1.51% | 1.42% | 11.2% |
| 20 | -0.56 | 0.12 | -1.00% | 0.95% | 7.6% |
| 40 | -0.30 | 0.24 | -0.50% | 0.66% | 5.2% |
| 60 | -0.19 | 0.28 | -0.32% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.20 | 0.20 | 0.12 | 0.13 | 0.07 | 0.04 | -0.01 | -0.04 | 0.00 | 0.07 | -0.06 | 0.03 | 0.08 | 0.09 | 0.15 | 0.22 | 0.17 | 0.20 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 1.44 | -0.68 | 1.44 | -0.68 | 0.61 | 0.12 |
| 2013 | -0.16 | 1.20 | -0.94 | 1.20 | -0.94 | 0.77 | 0.19 |
| 2014 | 0.74 | 0.96 | -1.12 | 0.96 | -1.12 | 0.01 | -0.49 |
| 2015 | 0.71 | 1.99 | 0.24 | 1.99 | 0.24 | 1.04 | 0.55 |
| 2016 | -0.38 | 1.59 | 0.07 | 1.59 | 0.07 | 1.90 | 1.42 |
| 2017 | 0.66 | 0.12 | -2.02 | 0.12 | -2.02 | 0.34 | -0.17 |
| 2018 | 0.19 | 1.08 | -0.71 | 1.08 | -0.71 | -0.43 | -0.90 |
| 2019 | 0.50 | 1.23 | -0.58 | 1.23 | -0.58 | -0.48 | -1.01 |
| 2020 | 0.38 | 0.73 | -0.42 | 0.73 | -0.42 | -0.85 | -1.23 |
| 2021 | 0.15 | -2.06 | -3.52 | -2.06 | -3.52 | 0.52 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 160% of the gross P&L (29% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.36% against 2.58%).
- Against the market: long side 1.38% a year (Sharpe 0.37), short side 1.21% (Sharpe 0.50; positive = its names lagged the market); long share 53%. Raw: long 9.20%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.14% | 0.37 | 0.58 |
| mid | 55% | 1.43% | 0.55 | 0.42 |
| high | 1% | 0.02% | 0.10 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.251% | 9.7% | 2408 |
| STGS@2004-01-02 | SSI | -0.214% | -8.3% | 1132 |
| SGMO@2004-01-02 | SGMO | 0.187% | 7.2% | 1601 |
| WVE@2015-11-11 | WVE | 0.185% | 7.2% | 449 |
| SGH@2017-05-24 | SGH | 0.166% | 6.4% | 720 |
| ATU@2004-01-02 | EPAC | -0.165% | -6.4% | 2503 |
| DERM@2014-10-03 | DERM | 0.163% | 6.3% | 650 |
| BWS@2004-01-02 | CAL | 0.159% | 6.1% | 2517 |
| KRYS@2017-09-20 | KRYS | 0.159% | 6.1% | 405 |
| FLXN@2014-02-12 |  | 0.154% | 6.0% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01614 | 121.7% | 1.9639% | 7.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.02880 | 58.7% | 1.6893% | 6.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01727 | 84.4% | 1.4567% | 5.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.01026 | 124.5% | 1.2769% | 4.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01800 | -69.2% | -1.2449% | -4.8% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01568 | 52.8% | 0.8278% | 3.2% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | 0.01348 | -58.3% | -0.7859% | -3.0% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01779 | 40.7% | 0.7231% | 2.8% |  |
| 2018-03-12 | LVNTA@2012-08-10 | QRTEA | -0.01367 | -48.7% | 0.6663% | 2.6% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | 0.01752 | 37.7% | 0.6615% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.14 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **3,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
