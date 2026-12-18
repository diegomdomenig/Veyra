# r2_ow67_13d_first_fast__d126_ctrl

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; control: the old dx_activist_13d_drift shape, ACTFLAG events, DECAY 126.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.22 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -508% / 48% / -202% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0057 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.72 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.92% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / -0.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.23 | -0.11 |
| residual Sharpe after momentum and reversal | -0.22 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.19 |
| rank IC x 100 | 0.25 | -0.20 |
| IC t-stat | 1.49 | -1.37 |
| P&L t-stat, gross, unsmoothed | -0.72 | -0.33 |
| Sharpe, gross, best-net half-life | -0.25 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.23 | **-0.22** | -0.13 | 0.06 | 0.02 |
| unsmoothed (h0) | -0.23 | -0.22 | -0.13 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.00 | -0.02 | -0.02 | 0.13 | -0.13 | -0.04 | -0.10 | 0.01 | 0.05 | 0.06 | 0.00 | 0.06 | -0.03 | 0.05 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.23 | -1.96% | 0.71% | 5.6% |
| 2 | -0.44 | -0.25 | -1.92% | 0.55% | 4.4% |
| 5 | -0.45 | -0.28 | -1.97% | 0.50% | 4.0% |
| 10 | -0.49 | -0.32 | -2.11% | 0.47% | 3.7% |
| 20 | -0.54 | -0.38 | -2.28% | 0.44% | 3.5% |
| 40 | -0.62 | -0.46 | -2.48% | 0.41% | 3.2% |
| 60 | -0.66 | -0.49 | -2.51% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.19 | 0.16 | 0.13 | 0.12 | 0.12 | 0.15 | 0.15 | 0.17 | 0.19 | 0.19 | 0.20 | 0.18 | 0.21 | 0.21 | 0.22 | 0.24 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.70 | 0.46 | 0.70 | 0.46 | 0.79 | 0.59 |
| 2013 | 0.41 | -0.38 | -0.66 | -0.38 | -0.66 | -0.55 | -0.79 |
| 2014 | 0.11 | -0.74 | -1.06 | -0.74 | -1.06 | -0.67 | -0.94 |
| 2015 | -0.94 | -0.97 | -1.26 | -0.97 | -1.26 | -1.19 | -1.44 |
| 2016 | -0.47 | 0.92 | 0.71 | 0.92 | 0.71 | 0.93 | 0.75 |
| 2017 | 0.59 | 0.33 | 0.15 | 0.33 | 0.15 | 0.19 | 0.04 |
| 2018 | -0.07 | -0.33 | -0.57 | -0.33 | -0.57 | -0.13 | -0.34 |
| 2019 | 0.67 | -1.06 | -1.28 | -1.06 | -1.28 | -0.99 | -1.18 |
| 2020 | 0.25 | -1.03 | -1.19 | -1.03 | -1.19 | -1.03 | -1.17 |
| 2021 | 1.43 | 0.05 | -0.15 | 0.05 | -0.15 | -0.14 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.23

- Top 1% of name-days: -508% of the gross P&L (48% of the absolute contributions); top 10 names: -202%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.17% against -1.00%).
- Against the market: long side -0.12% a year (Sharpe -0.03), short side -0.81% (Sharpe -0.43; positive = its names lagged the market); long share 13%. Raw: long 7.68%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | -0.40% | -0.13 | 0.34 |
| mid | 59% | -0.59% | -0.20 | 0.36 |
| high | 2% | -0.02% | -0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.334% | -33.4% | 1592 |
| FLGT@2016-09-29 | FLGT | 0.272% | -27.2% | 442 |
| BLI@2004-01-02 | BIG | 0.269% | -26.9% | 2517 |
| HTWR@2009-02-25 |  | 0.264% | -26.4% | 1175 |
| AXON@2015-06-11 | AXON | -0.257% | 25.7% | 191 |
| AVZ@2004-01-02 | IVZ | 0.252% | -25.2% | 2517 |
| IPOA@2017-09-29 | SPCE | 0.243% | -24.2% | 545 |
| WATT@2014-03-28 | WATT | 0.216% | -21.5% | 669 |
| IMMU@2004-01-02 |  | 0.215% | -21.4% | 926 |
| VRTU@2007-08-03 |  | 0.214% | -21.4% | 1361 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.01690 | 168.1% | 2.8405% | -28.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02799 | 92.8% | 2.5960% | -26.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.02147 | 76.6% | 1.6441% | -16.4% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.02191 | 65.4% | 1.4329% | -14.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.01896 | -73.9% | -1.4009% | 14.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.01766 | -72.3% | -1.2771% | 12.8% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.02331 | -54.4% | -1.2680% | 12.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.01667 | 71.6% | 1.1928% | -11.9% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.02078 | 57.1% | 1.1870% | -11.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.02017 | 51.7% | 1.0422% | -10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **54,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
