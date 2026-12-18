# r2_fs88_line_item_withdrawal__mfall

The main score only for event firms whose operating margin fell over the last 252 sessions (first-reported basis); other event names 0.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.12 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3317% / 47% / 47% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0071 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | -0.19 |
| residual Sharpe after momentum and reversal | 0.03 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.12 | -0.29 |
| rank IC x 100 | 0.40 | 0.11 |
| IC t-stat | 2.02 | 0.64 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.63 |
| Sharpe, gross, best-net half-life | -0.04 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **0.03** | 0.03 | -0.11 | 0.01 |
| unsmoothed (h0) | -0.04 | 0.03 | 0.03 | -0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.01 | 0.05 | -0.05 | -0.06 | 0.04 | 0.08 | 0.08 | 0.01 | -0.04 | -0.09 | -0.07 | -0.05 | 0.08 | 0.03 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | -0.04 | -0.96% | 0.62% | 5.0% |
| 2 | -0.31 | -0.13 | -1.12% | 0.47% | 3.7% |
| 5 | -0.36 | -0.18 | -1.26% | 0.41% | 3.3% |
| 10 | -0.42 | -0.26 | -1.47% | 0.37% | 2.9% |
| 20 | -0.44 | -0.27 | -1.39% | 0.33% | 2.7% |
| 40 | -0.47 | -0.29 | -1.32% | 0.30% | 2.4% |
| 60 | -0.41 | -0.22 | -1.08% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.40 | 0.34 | 0.30 | 0.34 | 0.39 | 0.41 | 0.42 | 0.38 | 0.36 | 0.36 | 0.43 | 0.38 | 0.35 | 0.32 | 0.29 | 0.27 | 0.24 | 0.26 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.14 | -0.16 | -0.41 | -0.16 | -0.41 | -0.16 | -0.41 |
| 2014 | 1.24 | 0.07 | -0.23 | 0.07 | -0.23 | 0.07 | -0.23 |
| 2015 | -0.07 | 1.18 | 1.01 | 1.18 | 1.01 | 1.18 | 1.01 |
| 2016 | 0.56 | -0.79 | -1.01 | -0.79 | -1.01 | -0.79 | -1.01 |
| 2017 | 0.02 | -0.59 | -0.83 | -0.59 | -0.83 | -0.59 | -0.83 |
| 2018 | 0.58 | -1.17 | -1.46 | -1.17 | -1.46 | -1.17 | -1.46 |
| 2019 | 0.11 | -0.89 | -1.18 | -0.89 | -1.18 | -0.89 | -1.18 |
| 2020 | 1.37 | -0.39 | -0.67 | -0.39 | -0.67 | -0.39 | -0.67 |
| 2021 | -0.65 | 1.77 | 1.47 | 1.77 | 1.47 | 1.77 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: 3317% of the gross P&L (47% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.39% against -0.13%).
- Against the market: long side 0.43% a year (Sharpe 0.32), short side -0.58% (Sharpe -0.15; positive = its names lagged the market); long share -290%. Raw: long 6.19%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 330% | -0.44% | -0.16 | 0.25 |
| mid | -416% | 0.55% | 0.27 | 0.26 |
| high | 187% | -0.25% | -0.15 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.386% | -289.7% | 526 |
| NTN@2004-01-02 | BTX | 0.316% | -237.5% | 127 |
| FXCM@2010-12-02 | FXCM | 0.275% | -206.6% | 277 |
| CREE@2004-01-02 | WOLF | -0.246% | 184.6% | 2024 |
| LXU@2004-01-02 | LXU | -0.216% | 162.1% | 1103 |
| CVI@2007-10-23 | CVI | -0.205% | 154.0% | 2024 |
| FMI@2013-09-25 |  | -0.193% | 144.7% | 851 |
| UIS@2004-01-02 | UIS | -0.185% | 138.6% | 2024 |
| XSPL@2018-05-03 | BBIG | 0.172% | -128.9% | 63 |
| CMTL@2004-01-02 | CMTL | -0.168% | 125.9% | 2024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.04154 | -87.3% | 3.6280% | -272.8% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.04151 | 45.6% | -1.8940% | 142.4% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.04344 | 41.7% | -1.8119% | 136.2% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.03958 | 33.0% | -1.3079% | 98.3% |  |
| 2015-01-23 | FXCM@2010-12-02 | FXCM | -0.03971 | -23.5% | 0.9351% | -70.3% |  |
| 2018-11-28 | CHS@2004-01-02 | CHS | -0.02403 | -34.6% | 0.8306% | -62.5% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.01747 | -46.0% | 0.8039% | -60.4% |  |
| 2016-11-09 | CVI@2007-10-23 | CVI | -0.03250 | 24.1% | -0.7827% | 58.8% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.01984 | -39.4% | 0.7815% | -58.8% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02067 | 37.3% | -0.7719% | 58.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.47 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **50,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
