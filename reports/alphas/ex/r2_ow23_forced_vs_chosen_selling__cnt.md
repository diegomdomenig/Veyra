# r2_ow23_forced_vs_chosen_selling__cnt

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); breadth: number of forced minus chosen sellers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.33 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / -13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.17 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.11 |
| residual Sharpe after momentum and reversal | 0.22 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.26 |
| rank IC x 100 | 0.06 | 0.36 |
| IC t-stat | 0.78 | 2.68 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.36 |
| Sharpe, gross, best-net half-life | 0.25 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.28 | **0.22** | -0.06 | 0.07 | 0.07 |
| unsmoothed (h0) | 0.27 | 0.13 | -0.05 | 0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.25 | 0.35 | -0.32 | 0.36 | -0.22 | -0.12 | -0.02 | -0.03 | -0.04 | 0.11 | 0.18 | 0.22 | -0.00 | 0.43 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.27 | -0.94% | 1.08% | 8.6% |
| 2 | -0.32 | 0.28 | -0.45% | 0.61% | 4.8% |
| 5 | -0.23 | 0.28 | -0.33% | 0.47% | 3.8% |
| 10 | -0.17 | 0.28 | -0.24% | 0.40% | 3.2% |
| 20 | -0.13 | 0.28 | -0.19% | 0.35% | 2.7% |
| 40 | -0.10 | 0.26 | -0.15% | 0.30% | 2.4% |
| 60 | -0.09 | 0.25 | -0.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.02 | 0.03 | 0.04 | 0.05 | 0.05 | 0.04 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.70 | 0.28 | 0.75 | -0.12 | 0.59 | 0.26 |
| 2013 | 0.15 | 1.33 | 0.76 | 1.62 | 0.40 | 1.14 | 0.72 |
| 2014 | 0.26 | 0.76 | 0.25 | 0.84 | -0.22 | 0.74 | 0.37 |
| 2015 | 0.19 | 0.90 | 0.30 | 0.77 | -0.48 | 0.33 | -0.09 |
| 2016 | 0.00 | -0.77 | -1.19 | -0.66 | -1.52 | -1.14 | -1.46 |
| 2017 | 0.29 | 1.10 | 0.54 | 0.98 | -0.22 | 1.08 | 0.66 |
| 2018 | -0.47 | -1.51 | -2.01 | -1.49 | -2.56 | -1.12 | -1.50 |
| 2019 | 0.07 | 0.26 | -0.18 | 0.27 | -0.66 | 0.32 | -0.02 |
| 2020 | -0.03 | 0.52 | 0.17 | 0.34 | -0.28 | 0.15 | -0.14 |
| 2021 | 0.06 | 0.08 | -0.32 | -0.04 | -0.84 | 0.86 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.28

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.48% against 0.41%).
- Against the market: long side 0.15% a year (Sharpe 0.12), short side 0.25% (Sharpe 0.26; positive = its names lagged the market); long share 37%. Raw: long 8.02%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -241% | -0.99% | -0.53 | 0.21 |
| mid | -18% | -0.07% | -0.09 | 0.28 |
| high | 359% | 1.48% | 0.64 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.054% | 13.1% | 2517 |
| ACN@2004-01-02 | ACN | -0.048% | -11.5% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.047% | 11.5% | 2517 |
| ADP@2004-01-02 | ADP | -0.045% | -11.0% | 2517 |
| URI@2004-01-02 | URI | 0.041% | 10.0% | 2517 |
| EXPE@2005-08-09 | EXPE | 0.041% | 9.8% | 2517 |
| MSFT@2004-01-02 | MSFT | -0.038% | -9.2% | 2517 |
| MNK@2013-07-01 | MNK | -0.036% | -8.7% | 1302 |
| TSLA@2010-06-29 | TSLA | -0.035% | -8.6% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.035% | -8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1537% | -3.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00076 | 172.2% | 0.1306% | 3.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00184 | 61.9% | -0.1136% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00055 | 199.7% | -0.1089% | -2.6% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.00230 | -45.8% | -0.1054% | -2.6% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00160 | 64.0% | 0.1022% | 2.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00192 | -50.5% | 0.0971% | 2.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00180 | -53.9% | 0.0968% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00086 | 103.9% | -0.0894% | -2.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00117 | 74.3% | -0.0868% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.40%).
- Against the market: long side 0.17% a year (Sharpe 0.14), short side 0.21% (Sharpe 0.22; positive = its names lagged the market); long share 44%. Raw: long 8.04%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -258% | -1.02% | -0.59 | 0.21 |
| mid | 9% | 0.04% | 0.04 | 0.28 |
| high | 349% | 1.39% | 0.63 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.049% | 12.2% | 2517 |
| ACN@2004-01-02 | ACN | -0.047% | -11.8% | 2517 |
| ADP@2004-01-02 | ADP | -0.046% | -11.5% | 2517 |
| URI@2004-01-02 | URI | 0.041% | 10.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.039% | -9.7% | 2517 |
| EXPE@2005-08-09 | EXPE | 0.038% | 9.5% | 2517 |
| MSFT@2004-01-02 | MSFT | -0.036% | -9.2% | 2517 |
| CSIQ@2006-11-09 | CSIQ | -0.035% | -8.8% | 2142 |
| LRCX@2004-01-02 | LRCX | 0.035% | 8.8% | 2517 |
| KEY@2004-01-02 | KEY | 0.034% | 8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1548% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1280% | 3.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00176 | 61.9% | -0.1087% | -2.7% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00160 | 64.0% | 0.1027% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00050 | 199.7% | -0.0994% | -2.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00192 | -50.5% | 0.0967% | 2.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00085 | 109.7% | -0.0933% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00081 | 114.4% | -0.0927% | -2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00031 | 295.4% | 0.0909% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00067 | 134.8% | -0.0908% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **24,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
