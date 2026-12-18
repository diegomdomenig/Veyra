# r2_pr17_predicted_jump_premium__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 166% / 29% / 41% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.68 |
| residual Sharpe after momentum and reversal | 0.76 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.60 |
| rank IC x 100 | 0.31 | 0.30 |
| IC t-stat | 2.54 | 2.14 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.16 |
| Sharpe, gross, best-net half-life | 0.14 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.76** | -0.01 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.71 | 0.76 | -0.01 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.07 | 0.06 | 0.00 | -0.02 | 0.04 | -0.00 | -0.05 | 0.05 | 0.02 | 0.01 | 0.16 | 0.03 | -0.03 | 0.06 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.71 | -3.42% | 5.75% | 45.6% |
| 2 | -0.67 | 0.42 | -2.12% | 3.19% | 25.3% |
| 5 | -0.71 | 0.20 | -1.82% | 2.07% | 16.4% |
| 10 | -0.78 | 0.03 | -1.60% | 1.41% | 11.2% |
| 20 | -0.63 | 0.05 | -1.10% | 0.95% | 7.5% |
| 40 | -0.43 | 0.13 | -0.70% | 0.65% | 5.2% |
| 60 | -0.36 | 0.14 | -0.57% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.13 | 0.15 | 0.08 | 0.11 | 0.02 | -0.04 | -0.04 | -0.00 | 0.07 | 0.10 | -0.01 | 0.07 | 0.16 | 0.15 | 0.16 | 0.19 | 0.20 | 0.18 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.40 | -0.67 | 1.40 | -0.67 | 0.14 | -0.37 |
| 2013 | -0.29 | 1.17 | -0.97 | 1.17 | -0.97 | 0.97 | 0.40 |
| 2014 | 0.65 | 1.17 | -0.97 | 1.17 | -0.97 | 0.17 | -0.42 |
| 2015 | 0.82 | 2.04 | 0.23 | 2.04 | 0.23 | 1.13 | 0.63 |
| 2016 | -0.29 | 1.71 | 0.21 | 1.71 | 0.21 | 1.87 | 1.37 |
| 2017 | 0.65 | -0.11 | -2.25 | -0.11 | -2.25 | -0.36 | -0.89 |
| 2018 | 0.09 | 1.34 | -0.42 | 1.34 | -0.42 | -0.38 | -0.86 |
| 2019 | 0.38 | 0.69 | -0.98 | 0.69 | -0.98 | -0.38 | -0.94 |
| 2020 | 0.27 | 1.30 | 0.13 | 1.30 | 0.13 | -1.26 | -1.66 |
| 2021 | 0.35 | -2.61 | -4.11 | -2.61 | -4.11 | 0.16 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 166% of the gross P&L (29% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.26% against 2.58%).
- Against the market: long side 1.23% a year (Sharpe 0.33), short side 1.36% (Sharpe 0.56; positive = its names lagged the market); long share 48%. Raw: long 9.08%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.68% | 0.22 | 0.58 |
| mid | 77% | 1.99% | 0.76 | 0.41 |
| high | -3% | -0.08% | -0.46 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.250% | 9.7% | 2406 |
| WVE@2015-11-11 | WVE | 0.183% | 7.1% | 449 |
| STGS@2004-01-02 | SSI | -0.177% | -6.9% | 1132 |
| SGMO@2004-01-02 | SGMO | 0.170% | 6.6% | 1690 |
| IMMU@2004-01-02 | IMMU | 0.165% | 6.4% | 54 |
| SGH@2017-05-24 | SGH | 0.164% | 6.4% | 720 |
| FLXN@2014-02-12 |  | 0.163% | 6.3% | 999 |
| ATU@2004-01-02 | EPAC | -0.159% | -6.2% | 2491 |
| KRYS@2017-09-20 | KRYS | 0.150% | 5.8% | 405 |
| BWS@2004-01-02 | CAL | 0.146% | 5.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01540 | 121.7% | 1.8740% | 7.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.02995 | 58.7% | 1.7566% | 6.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01480 | 99.8% | 1.4772% | 5.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.01031 | 124.5% | 1.2829% | 5.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01517 | 84.4% | 1.2793% | 5.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01696 | -69.2% | -1.1730% | -4.5% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01436 | -58.3% | -0.8369% | -3.2% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01506 | 52.8% | 0.7948% | 3.1% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01784 | 40.7% | 0.7252% | 2.8% |  |
| 2016-03-07 | SCOR@2007-06-27 | SCOR | -0.02004 | -33.6% | 0.6729% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.15 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **7,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
