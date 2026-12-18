# r2_fl73_surprisal_warning_score__z_only_402

FL73 single component 402: minus the sum over the firm's 8-K item 4.02 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 43% / -66% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -2.77 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0060 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 1.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.49 |
| residual Sharpe after momentum and reversal | 0.40 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.48 |
| rank IC x 100 | -0.50 | 0.09 |
| IC t-stat | -2.77 | 0.66 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.52 |
| Sharpe, gross, best-net half-life | 0.51 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.37 |
| best-net half-life | 0 | 0 |
| style R² | 0.11 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.40** | 0.17 | 0.06 | 0.04 |
| unsmoothed (h0) | 0.51 | 0.40 | 0.17 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.10 | 0.06 | 0.02 | -0.15 | 0.17 | -0.07 | 0.06 | 0.08 | -0.10 | -0.11 | -0.08 | -0.10 | 0.01 | 0.11 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.51 | 1.31% | 0.39% | 3.1% |
| 2 | 0.34 | 0.49 | 1.28% | 0.35% | 2.8% |
| 5 | 0.34 | 0.49 | 1.27% | 0.33% | 2.7% |
| 10 | 0.33 | 0.48 | 1.23% | 0.33% | 2.6% |
| 20 | 0.33 | 0.48 | 1.20% | 0.32% | 2.6% |
| 40 | 0.32 | 0.48 | 1.14% | 0.32% | 2.5% |
| 60 | 0.30 | 0.46 | 1.04% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.49 | -0.49 | -0.49 | -0.49 | -0.49 | -0.46 | -0.46 | -0.47 | -0.46 | -0.46 | -0.47 | -0.47 | -0.47 | -0.46 | -0.45 | -0.46 | -0.47 | -0.47 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.04 | -1.95 | -2.20 | -1.95 | -2.20 | -1.95 | -2.20 |
| 2013 | -0.36 | 1.63 | 1.34 | 1.63 | 1.34 | 1.63 | 1.34 |
| 2014 | -1.17 | -0.25 | -0.45 | -0.25 | -0.45 | -0.25 | -0.45 |
| 2015 | -0.48 | 0.05 | -0.18 | 0.05 | -0.18 | 0.05 | -0.18 |
| 2016 | 0.06 | 1.29 | 1.09 | 1.29 | 1.09 | 1.29 | 1.09 |
| 2017 | -0.27 | 0.92 | 0.75 | 0.92 | 0.75 | 0.92 | 0.75 |
| 2018 | 0.05 | 1.31 | 1.14 | 1.31 | 1.14 | 1.31 | 1.14 |
| 2019 | -0.05 | 1.52 | 1.35 | 1.52 | 1.35 | 1.52 | 1.35 |
| 2020 | 0.51 | 0.69 | 0.56 | 0.69 | 0.56 | 0.69 | 0.56 |
| 2021 | -2.27 | -0.16 | -0.29 | -0.16 | -0.29 | -0.16 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -140% of the gross P&L (43% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.70% against 1.95%).
- Against the market: long side -0.04% a year (Sharpe -0.03), short side 1.96% (Sharpe 0.48; positive = its names lagged the market); long share -2%. Raw: long 7.83%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.49% | 0.57 | 0.39 |
| mid | -39% | -0.76% | -0.28 | 0.35 |
| high | 62% | 1.21% | 0.65 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.492% | -25.3% | 547 |
| UNT@2004-01-02 | UNT | 0.440% | 22.6% | 1929 |
| DY@2004-01-02 | DY | -0.406% | -20.9% | 2517 |
| CVM@2004-01-02 | CVM | -0.357% | -18.3% | 588 |
| SAVE@2011-05-26 | SAVE | -0.302% | -15.5% | 2412 |
| XON@2013-08-08 |  | 0.265% | 13.6% | 1343 |
| ITMN@2004-01-02 |  | -0.259% | -13.3% | 691 |
| MFS@2016-03-04 | WBT | 0.216% | 11.1% | 925 |
| FLR@2004-01-02 | FLR | -0.204% | -10.5% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.187% | -9.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.03028 | 72.5% | -2.1964% | -11.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00989 | 170.8% | -1.6882% | -8.7% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01754 | -64.1% | 1.1234% | 5.8% |  |
| 2020-03-24 | BE@2018-07-25 | BE | -0.02524 | 44.5% | -1.1225% | -5.8% |  |
| 2020-03-19 | BE@2018-07-25 | BE | -0.02541 | 42.3% | -1.0759% | -5.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01472 | -62.3% | 0.9176% | 4.7% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.02605 | 34.8% | -0.9076% | -4.7% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | -0.02669 | -33.8% | 0.9011% | 4.6% |  |
| 2019-08-01 | PS@2018-05-17 | PS | -0.02243 | -39.5% | 0.8864% | 4.6% |  |
| 2020-03-16 | MFS@2016-03-04 | WBT | -0.02600 | -33.3% | 0.8653% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.47 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **64,129**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
