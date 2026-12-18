# r2_nw19_news_day_momentum__large

Main, large half only (market-cap rank <= 1,000), gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.03 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.25 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -332% / 20% / -84% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -1.47 |
| IC t-stat (Newey-West, 10 lags) | -4.66 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0057 / -5.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.45% / -0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.31 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.35 | -0.45 |
| residual Sharpe after momentum and reversal | -0.03 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.35 |
| rank IC x 100 | -0.27 | -0.33 |
| IC t-stat | -4.66 | -4.53 |
| P&L t-stat, gross, unsmoothed | -1.08 | -1.41 |
| Sharpe, gross, best-net half-life | -0.22 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.49 |
| best-net half-life | 40 | 60 |
| style R² | 0.30 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.21 | **-0.03** | -0.28 | 0.01 | 0.29 |
| unsmoothed (h0) | -0.35 | -0.17 | -0.30 | -0.00 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.05 | 0.03 | -0.04 | 0.07 | 0.14 | -0.49 | -0.02 | -0.25 | -0.11 | 0.19 | 0.20 | 0.11 | 0.10 | -0.13 | 0.30 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.35 | -2.46% | 1.33% | 10.6% |
| 2 | -0.70 | -0.32 | -1.72% | 0.67% | 5.3% |
| 5 | -0.59 | -0.29 | -1.46% | 0.50% | 3.9% |
| 10 | -0.52 | -0.24 | -1.26% | 0.41% | 3.3% |
| 20 | -0.46 | -0.21 | -1.11% | 0.35% | 2.8% |
| 40 | -0.46 | -0.22 | -1.08% | 0.32% | 2.5% |
| 60 | -0.46 | -0.23 | -1.08% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.26 | -0.27 | -0.29 | -0.25 | -0.24 | -0.25 | -0.25 | -0.25 | -0.24 | -0.24 | -0.21 | -0.23 | -0.24 | -0.27 | -0.25 | -0.26 | -0.27 | -0.24 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.91 | -1.27 | -0.72 | -1.62 | -0.91 | -1.26 |
| 2013 | -0.25 | -0.64 | -0.98 | -1.01 | -1.88 | -0.65 | -0.99 |
| 2014 | -0.18 | 1.32 | 1.00 | 0.72 | -0.21 | 1.28 | 0.99 |
| 2015 | -0.39 | -2.13 | -2.35 | -2.36 | -2.98 | -2.27 | -2.48 |
| 2016 | -0.28 | -0.02 | -0.26 | -0.78 | -1.38 | 0.12 | -0.12 |
| 2017 | -0.31 | -0.07 | -0.39 | -0.43 | -1.22 | -0.05 | -0.36 |
| 2018 | -0.22 | -0.26 | -0.53 | -0.39 | -1.04 | -0.10 | -0.36 |
| 2019 | -0.28 | -0.37 | -0.56 | -0.71 | -1.20 | -0.20 | -0.38 |
| 2020 | -0.23 | 0.35 | 0.14 | 0.95 | 0.48 | 0.03 | -0.17 |
| 2021 | -0.32 | 0.49 | 0.26 | 0.42 | -0.11 | 0.46 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.21

- Top 1% of name-days: -332% of the gross P&L (20% of the absolute contributions); top 10 names: -84%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.59% against -0.50%).
- Against the market: long side -0.48% a year (Sharpe -0.19), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 109%. Raw: long 7.33%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | -0.04% | -0.09 | 0.03 |
| mid | -60% | 0.30% | 0.27 | 0.25 |
| high | 152% | -0.77% | -0.40 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | -0.161% | 32.0% | 1362 |
| MRNA@2018-12-07 | MRNA | 0.152% | -30.1% | 525 |
| VRX@2004-01-02 | BHC | 0.128% | -25.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.123% | -24.4% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.113% | 22.4% | 1870 |
| MU@2004-01-02 | MU | 0.112% | -22.2% | 2517 |
| W@2014-10-02 | W | -0.108% | 21.4% | 1574 |
| NTNX@2016-09-30 | NTNX | 0.107% | -21.3% | 1070 |
| NKTR@2004-01-02 | NKTR | 0.094% | -18.6% | 1903 |
| IMMU@2004-01-02 |  | 0.088% | -17.5% | 616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00535 | 98.0% | 0.5242% | -10.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00641 | 68.6% | -0.4400% | 8.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00334 | 112.2% | -0.3743% | 7.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00518 | 66.3% | 0.3435% | -6.8% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00656 | 51.9% | -0.3400% | 6.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00646 | -51.5% | 0.3322% | -6.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00680 | 47.2% | 0.3204% | -6.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00589 | 51.7% | -0.3048% | 6.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00426 | 64.9% | 0.2765% | -5.5% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00449 | 57.2% | 0.2569% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: -183% of the gross P&L (16% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -1.03% against -0.88%).
- Against the market: long side -0.86% a year (Sharpe -0.34), short side 0.08% (Sharpe 0.03; positive = its names lagged the market); long share 111%. Raw: long 6.90%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.14% | -0.29 | 0.03 |
| mid | -6% | 0.05% | 0.04 | 0.24 |
| high | 90% | -0.80% | -0.40 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | 0.149% | -16.9% | 525 |
| SHOP@2015-05-21 | SHOP | -0.145% | 16.5% | 1362 |
| DXCM@2005-04-14 | DXCM | -0.117% | 13.3% | 1780 |
| NTNX@2016-09-30 | NTNX | 0.116% | -13.2% | 1070 |
| MU@2004-01-02 | MU | 0.113% | -12.8% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.112% | -12.7% | 2517 |
| VRX@2004-01-02 | BHC | 0.108% | -12.3% | 2515 |
| GME@2004-01-02 | GME | 0.099% | -11.3% | 1431 |
| NFLX@2004-01-02 | NFLX | 0.096% | -10.9% | 2517 |
| RIMM@2004-01-02 | BB | -0.090% | 10.3% | 2288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00428 | 134.8% | 0.5772% | -6.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00517 | 98.0% | 0.5067% | -5.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00388 | 103.9% | 0.4037% | -4.6% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00755 | 51.9% | -0.3918% | 4.5% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00542 | 66.3% | 0.3598% | -4.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00324 | 109.7% | -0.3556% | 4.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00569 | 57.2% | 0.3258% | -3.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00621 | -51.5% | 0.3197% | -3.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00672 | 47.2% | 0.3168% | -3.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00600 | 51.7% | -0.3105% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.17 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **70,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
