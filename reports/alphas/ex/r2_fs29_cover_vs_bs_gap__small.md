# r2_fs29_cover_vs_bs_gap__small

The main score in the less liquid half (63-session dollar volume) only.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 323% / 17% / 100% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.01 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.03 |
| residual Sharpe after momentum and reversal | 0.14 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.02 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.79 | -0.49 |
| P&L t-stat, gross, unsmoothed | 0.27 | -0.09 |
| Sharpe, gross, best-net half-life | 0.03 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.14** | -0.16 | 0.04 | 0.05 |
| unsmoothed (h0) | 0.09 | 0.14 | -0.16 | 0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | -0.29 | 0.03 | -0.03 | -0.13 | -0.39 | 0.03 | -0.33 | 0.08 | 0.30 | 0.32 | 0.38 | 0.35 | -0.31 | 0.35 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.09 | -2.24% | 2.30% | 18.2% |
| 2 | -0.57 | -0.02 | -1.68% | 1.37% | 10.9% |
| 5 | -0.42 | 0.03 | -1.06% | 0.88% | 7.0% |
| 10 | -0.35 | 0.01 | -0.85% | 0.61% | 4.9% |
| 20 | -0.28 | 0.01 | -0.69% | 0.48% | 3.8% |
| 40 | -0.21 | 0.04 | -0.55% | 0.40% | 3.2% |
| 60 | -0.20 | 0.03 | -0.54% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.07 | -0.08 | -0.09 | -0.06 | -0.06 | -0.05 | -0.04 | -0.04 | -0.04 | -0.03 | -0.02 | -0.03 | -0.01 | -0.03 | -0.01 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.00 | -1.87 | -1.00 | -1.87 | 1.01 | 0.70 |
| 2013 | -0.07 | 0.35 | -0.66 | 0.35 | -0.66 | -0.65 | -0.99 |
| 2014 | -0.12 | -0.54 | -1.43 | -0.54 | -1.43 | -0.43 | -0.69 |
| 2015 | -0.09 | 0.34 | -0.44 | 0.34 | -0.44 | 0.09 | -0.15 |
| 2016 | 0.15 | 1.51 | 0.74 | 1.51 | 0.74 | 1.96 | 1.71 |
| 2017 | -0.14 | 0.10 | -0.89 | 0.10 | -0.89 | -1.70 | -1.97 |
| 2018 | 0.09 | 0.76 | -0.03 | 0.76 | -0.03 | -0.46 | -0.70 |
| 2019 | -0.02 | -0.73 | -1.51 | -0.73 | -1.51 | 0.05 | -0.18 |
| 2020 | -0.30 | -0.67 | -1.28 | -0.67 | -1.28 | -0.78 | -0.95 |
| 2021 | 0.27 | 0.66 | 0.09 | 0.66 | 0.09 | 1.56 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 323% of the gross P&L (17% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.62% against 0.31%).
- Against the market: long side 0.90% a year (Sharpe 0.31), short side -0.62% (Sharpe -0.19; positive = its names lagged the market); long share 315%. Raw: long 8.77%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 247% | 0.76% | 0.28 | 0.66 |
| mid | -147% | -0.45% | -0.23 | 0.34 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | 0.238% | 77.4% | 1584 |
| CVM@2004-01-02 | CVM | -0.218% | -71.1% | 205 |
| COHR@2004-01-02 | COHR | -0.213% | -69.5% | 887 |
| YEXT@2017-04-13 | YEXT | -0.184% | -60.0% | 585 |
| LE@2014-04-07 | LE | 0.181% | 58.9% | 1053 |
| AVAV@2007-01-23 | AVAV | 0.176% | 57.3% | 1593 |
| NTCT@2004-01-02 | NTCT | 0.166% | 54.0% | 1558 |
| WDFC@2004-01-02 | WDFC | 0.163% | 53.0% | 1622 |
| ENTA@2013-03-21 | ENTA | 0.142% | 46.4% | 1285 |
| BOOT@2014-10-30 | BOOT | -0.141% | -46.0% | 739 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.03630 | 72.5% | -2.6328% | -85.9% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.04440 | 23.6% | -1.0457% | -34.1% |  |
| 2016-07-28 | TGI@2004-01-02 | TGI | -0.04302 | -23.9% | 1.0265% | 33.5% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01495 | 57.2% | 0.8553% | 27.9% |  |
| 2018-07-25 | YEXT@2017-04-13 | YEXT | -0.04203 | 19.6% | -0.8256% | -26.9% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.02854 | 28.6% | -0.8165% | -26.6% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.02153 | 37.6% | -0.8103% | -26.4% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.03615 | -22.4% | 0.8098% | 26.4% |  |
| 2019-07-25 | QSII@2004-01-02 | NXGN | 0.03654 | -21.7% | -0.7938% | -25.9% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.02917 | -26.4% | -0.7691% | -25.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.08 | nan |

## Trials

Trials in this window, every evaluation counted: **10,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
