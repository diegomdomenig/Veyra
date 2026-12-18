# r2_fl73_surprisal_warning_score__only_402

FL73 single component 402: minus the sum over the firm's 8-K item 4.02 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -374% / 36% / -161% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.83 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0038 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.98% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.36 |
| residual Sharpe after momentum and reversal | 0.29 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.35 |
| rank IC x 100 | -0.45 | 0.07 |
| IC t-stat | -2.83 | 0.61 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.11 |
| Sharpe, gross, best-net half-life | 0.37 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.29** | 0.13 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.37 | 0.29 | 0.13 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.07 | 0.07 | -0.01 | -0.14 | 0.18 | -0.01 | 0.10 | 0.08 | -0.09 | -0.12 | -0.12 | -0.12 | 0.03 | 0.09 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.37 | 0.48% | 0.34% | 2.7% |
| 2 | 0.16 | 0.35 | 0.45% | 0.31% | 2.5% |
| 5 | 0.15 | 0.34 | 0.42% | 0.30% | 2.4% |
| 10 | 0.12 | 0.32 | 0.35% | 0.30% | 2.4% |
| 20 | 0.10 | 0.30 | 0.29% | 0.29% | 2.3% |
| 40 | 0.09 | 0.29 | 0.24% | 0.29% | 2.3% |
| 60 | 0.07 | 0.27 | 0.19% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.44 | -0.44 | -0.43 | -0.43 | -0.43 | -0.43 | -0.44 | -0.44 | -0.45 | -0.45 | -0.45 | -0.46 | -0.46 | -0.46 | -0.45 | -0.46 | -0.47 | -0.49 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | -1.96 | -2.24 | -1.96 | -2.24 | -1.96 | -2.24 |
| 2013 | -0.33 | 0.40 | 0.08 | 0.40 | 0.08 | 0.40 | 0.08 |
| 2014 | -0.97 | -0.49 | -0.74 | -0.49 | -0.74 | -0.49 | -0.74 |
| 2015 | -0.71 | 0.27 | 0.01 | 0.27 | 0.01 | 0.27 | 0.01 |
| 2016 | 0.20 | 1.09 | 0.85 | 1.09 | 0.85 | 1.09 | 0.85 |
| 2017 | -0.41 | 0.31 | 0.09 | 0.31 | 0.09 | 0.31 | 0.09 |
| 2018 | -0.09 | 1.33 | 1.11 | 1.33 | 1.11 | 1.33 | 1.11 |
| 2019 | 0.05 | 1.37 | 1.16 | 1.37 | 1.16 | 1.37 | 1.16 |
| 2020 | 0.32 | 0.89 | 0.73 | 0.89 | 0.73 | 0.89 | 0.73 |
| 2021 | -1.69 | -0.11 | -0.25 | -0.11 | -0.25 | -0.11 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -374% of the gross P&L (36% of the absolute contributions); top 10 names: -161%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.90% against 1.07%).
- Against the market: long side 0.05% a year (Sharpe 0.05), short side 0.98% (Sharpe 0.32; positive = its names lagged the market); long share 5%. Raw: long 7.92%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 1.14% | 0.58 | 0.38 |
| mid | -76% | -0.81% | -0.42 | 0.36 |
| high | 69% | 0.74% | 0.52 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.296% | -27.6% | 547 |
| CUBI@2013-05-16 | CUBI | -0.240% | -22.4% | 1471 |
| DY@2004-01-02 | DY | -0.233% | -21.8% | 2517 |
| CWH@2016-10-07 | CWH | -0.232% | -21.7% | 1070 |
| UNT@2004-01-02 | UNT | 0.230% | 21.4% | 1929 |
| KLIC@2004-01-02 | KLIC | -0.214% | -20.0% | 2517 |
| CVM@2004-01-02 | CVM | -0.196% | -18.3% | 588 |
| ZBRA@2004-01-02 | ZBRA | -0.189% | -17.7% | 2517 |
| ITMN@2004-01-02 |  | -0.183% | -17.0% | 691 |
| WMS@2014-07-25 | WMS | -0.176% | -16.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01835 | 72.5% | -1.3312% | -12.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00639 | 170.8% | -1.0912% | -10.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.01486 | 65.8% | -0.9776% | -9.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.01283 | 66.2% | -0.8489% | -7.9% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00998 | -64.1% | 0.6394% | 6.0% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01043 | -58.7% | 0.6124% | 5.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00709 | -86.4% | 0.6122% | 5.7% | yes |
| 2020-03-24 | BE@2018-07-25 | BE | -0.01320 | 44.5% | -0.5869% | -5.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.01313 | -44.4% | 0.5836% | 5.5% |  |
| 2020-03-19 | BE@2018-07-25 | BE | -0.01327 | 42.3% | -0.5620% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.45 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **62,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
