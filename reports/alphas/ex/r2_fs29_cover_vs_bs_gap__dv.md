# r2_fs29_cover_vs_bs_gap__dv

-X x previous-close market cap / (63-session mean dollar volume x gap days): the shares bought or sold per day as a share of daily trading, held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 15% / -2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.89% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.30 |
| residual Sharpe after momentum and reversal | 0.43 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.46 |
| rank IC x 100 | -0.09 | -0.04 |
| IC t-stat | -1.31 | -0.50 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.88 |
| Sharpe, gross, best-net half-life | 0.03 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.47 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.43** | -0.20 | 0.04 | 0.17 |
| unsmoothed (h0) | 0.30 | 0.43 | -0.20 | 0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | -0.30 | 0.04 | 0.00 | -0.03 | -0.51 | -0.00 | -0.41 | 0.03 | 0.34 | 0.39 | 0.41 | 0.37 | -0.32 | 0.47 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.30 | -1.54% | 1.95% | 15.5% |
| 2 | -0.57 | 0.15 | -1.18% | 1.23% | 9.8% |
| 5 | -0.42 | 0.13 | -0.82% | 0.82% | 6.5% |
| 10 | -0.34 | 0.09 | -0.65% | 0.57% | 4.5% |
| 20 | -0.31 | 0.03 | -0.61% | 0.43% | 3.4% |
| 40 | -0.34 | -0.05 | -0.71% | 0.36% | 2.8% |
| 60 | -0.38 | -0.11 | -0.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.08 | -0.12 | -0.14 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 | -0.10 | -0.11 | -0.09 | -0.10 | -0.10 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.35 | -0.87 | 0.35 | -0.87 | 0.21 | -0.23 |
| 2013 | -0.09 | 0.08 | -1.06 | 0.08 | -1.06 | -0.16 | -0.66 |
| 2014 | -0.11 | -0.44 | -1.56 | -0.44 | -1.56 | -0.18 | -0.58 |
| 2015 | -0.38 | 0.33 | -0.52 | 0.33 | -0.52 | -0.80 | -1.12 |
| 2016 | 0.17 | 1.33 | 0.25 | 1.33 | 0.25 | 1.91 | 1.56 |
| 2017 | -0.23 | -0.50 | -1.79 | -0.50 | -1.79 | -1.19 | -1.60 |
| 2018 | 0.11 | 0.51 | -0.56 | 0.51 | -0.56 | -0.10 | -0.48 |
| 2019 | -0.16 | -0.05 | -1.04 | -0.05 | -1.04 | -0.21 | -0.53 |
| 2020 | -0.35 | -0.35 | -1.16 | -0.35 | -1.16 | -0.89 | -1.16 |
| 2021 | 0.28 | 1.47 | 0.66 | 1.47 | 0.66 | 1.80 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 128% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.88% against 0.66%).
- Against the market: long side 1.27% a year (Sharpe 0.81), short side -0.61% (Sharpe -0.31; positive = its names lagged the market); long share 193%. Raw: long 9.15%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.28% | 0.23 | 0.35 |
| mid | -12% | -0.08% | -0.06 | 0.33 |
| high | 70% | 0.46% | 0.40 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.132% | -20.0% | 1480 |
| LE@2014-04-07 | LE | 0.099% | 15.0% | 1055 |
| LAKE@2004-01-02 | LAKE | 0.088% | 13.4% | 235 |
| BLI@2004-01-02 | BIG | -0.085% | -12.8% | 1680 |
| FLEX@2004-01-02 | FLEX | 0.084% | 12.7% | 1677 |
| SMTC@2004-01-02 | SMTC | 0.082% | 12.4% | 1687 |
| CVM@2004-01-02 | CVM | -0.080% | -12.1% | 205 |
| AVAV@2007-01-23 | AVAV | 0.079% | 12.0% | 1664 |
| CPRT@2004-01-02 | CPRT | -0.075% | -11.3% | 1686 |
| TTC@2004-01-02 | TTC | -0.074% | -11.2% | 1683 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01194 | 72.5% | -0.8658% | -13.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00533 | 134.8% | -0.7184% | -10.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00217 | 281.1% | -0.6107% | -9.3% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01897 | -30.2% | 0.5728% | 8.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00282 | 199.7% | 0.5627% | 8.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00687 | 67.9% | -0.4660% | -7.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01003 | 45.4% | -0.4554% | -6.9% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.01783 | 23.6% | -0.4201% | -6.4% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00952 | 42.6% | -0.4056% | -6.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00675 | -60.0% | 0.4049% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.15 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **10,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
