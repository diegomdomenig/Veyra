# r2_ps3_rev_open_to_open__k2

Minus the 2-day open-to-open residual move over sigma*sqrt(2) (plateau check).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.03 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 21.3% |
| cost-model cost a year | 6.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.00% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.82 | 0.31 |
| residual Sharpe after momentum and reversal | 0.94 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.76 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 1.06 | 0.84 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.05 |
| Sharpe, gross, best-net half-life | 0.62 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.00 | **0.94** | -0.05 | 0.95 | 0.89 |
| unsmoothed (h0) | 0.82 | 0.39 | -0.02 | 0.63 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.38 | 0.02 | -0.11 | 0.06 | 0.21 | -0.45 | -0.59 | -0.15 | -0.30 | 0.19 | 0.31 | 0.22 | 0.09 | -0.10 | 0.67 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 0.82 | -9.62% | 11.95% | 94.8% |
| 2 | -0.98 | 1.00 | -3.73% | 7.27% | 57.7% |
| 5 | -0.38 | 0.93 | -1.52% | 5.02% | 39.9% |
| 10 | -0.12 | 0.85 | -0.47% | 3.69% | 29.3% |
| 20 | -0.07 | 0.62 | -0.30% | 2.69% | 21.3% |
| 40 | -0.18 | 0.32 | -0.81% | 1.99% | 15.8% |
| 60 | -0.26 | 0.16 | -1.21% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.19 | 0.06 | -0.15 | -0.02 | -0.00 | -0.03 | -0.20 | -0.17 | 0.06 | 0.08 | 0.13 | 0.09 | -0.14 | -0.09 | -0.01 | 0.02 | 0.01 | -0.01 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.39 | -1.80 | 2.89 | -5.06 | 1.88 | 0.83 |
| 2013 | 0.08 | 1.95 | -2.99 | 1.14 | -7.82 | 0.42 | -0.94 |
| 2014 | 0.10 | 0.11 | -2.95 | -0.51 | -6.49 | -0.59 | -1.46 |
| 2015 | 0.42 | 0.78 | -2.07 | 0.63 | -4.86 | -0.72 | -1.46 |
| 2016 | -0.23 | 0.14 | -2.95 | 0.64 | -4.86 | 1.18 | 0.15 |
| 2017 | 0.21 | 1.16 | -2.47 | 1.14 | -5.88 | 0.72 | -0.40 |
| 2018 | 0.26 | 1.42 | -2.00 | 1.43 | -4.66 | 0.01 | -1.00 |
| 2019 | -0.46 | -0.13 | -3.13 | -0.70 | -6.41 | 1.72 | 0.73 |
| 2020 | 0.90 | 2.29 | 1.43 | 2.17 | 0.48 | 1.10 | 0.78 |
| 2021 | -0.35 | 0.47 | -1.09 | -0.28 | -3.32 | 0.90 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.00

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.81% against 3.79%).
- Against the market: long side 2.09% a year (Sharpe 1.01), short side 1.71% (Sharpe 0.92; positive = its names lagged the market); long share 55%. Raw: long 9.93%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.06% | 0.75 | 0.34 |
| mid | 39% | 1.47% | 0.98 | 0.34 |
| high | 33% | 1.26% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | -1.0% | 2285 |
| AVII@2004-01-02 | SRPT | -0.035% | -0.9% | 2328 |
| SPPI@2004-01-02 | SPPI | 0.029% | 0.8% | 1592 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| CVI@2007-10-23 | CVI | -0.029% | -0.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.028% | 0.7% | 2517 |
| CWEI@2004-01-02 |  | -0.028% | -0.7% | 1340 |
| BZH@2004-01-02 | BZH | 0.027% | 0.7% | 2307 |
| CHRS@2014-11-06 | CHRS | 0.027% | 0.7% | 1491 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.7% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00128 | 199.7% | -0.2547% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00078 | 295.4% | 0.2317% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00223 | 95.2% | -0.2120% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2099% | -0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00073 | 281.1% | -0.2062% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1757% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1721% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1663% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00126 | 119.6% | 0.1513% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1477% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.55% against 2.58%).
- Against the market: long side 1.22% a year (Sharpe 0.72), short side 1.36% (Sharpe 0.87; positive = its names lagged the market); long share 47%. Raw: long 9.08%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.08% | 0.89 | 0.34 |
| mid | 33% | 0.86% | 0.64 | 0.34 |
| high | 25% | 0.64% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.061% | -2.4% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.036% | 1.4% | 1972 |
| CHRS@2014-11-06 | CHRS | 0.031% | 1.2% | 1491 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.1% | 1742 |
| LCI@2004-01-02 | LCI | 0.026% | 1.0% | 1639 |
| CSTM@2013-05-23 | CSTM | 0.025% | 1.0% | 1702 |
| WATT@2014-03-28 | WATT | 0.023% | 0.9% | 669 |
| ZAGG@2009-11-10 | ZAGG | 0.022% | 0.9% | 1087 |
| BZH@2004-01-02 | BZH | 0.022% | 0.8% | 2307 |
| LOCO@2014-07-25 | LOCO | 0.021% | 0.8% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2529% | 1.0% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00069 | 281.1% | -0.1937% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1817% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1604% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1584% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1558% | -0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00147 | 103.9% | -0.1530% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1432% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00068 | 193.5% | 0.1324% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1174% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.12 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **1,136**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
