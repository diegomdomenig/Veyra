# r2_fs90_fourteen_week_quarter__ant

Anticipation leg alone (+1).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.73 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 60% / 42% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0129 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 6.08% |
| daily turnover | 7.7% |
| cost-model cost a year | 9.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 6.88% / 0.29% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.64 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.62 |
| residual Sharpe after momentum and reversal | 0.73 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.65 |
| rank IC x 100 | -0.16 | 0.04 |
| IC t-stat | -0.41 | 0.22 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.89 |
| Sharpe, gross, best-net half-life | 0.73 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.57 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.73 | **0.73** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.64 | 0.03 | 0.17 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.00 | -0.03 | 0.02 | 0.06 | -0.01 | 0.01 | 0.00 | -0.02 | 0.03 | -0.03 | 0.02 | -0.04 | -0.01 | 0.02 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.70 | 5.62% | 1.10% | 8.7% |
| 2 | 0.62 | 0.73 | 6.08% | 0.97% | 7.7% |
| 5 | 0.53 | 0.64 | 4.75% | 0.86% | 6.9% |
| 10 | 0.50 | 0.61 | 4.13% | 0.76% | 6.0% |
| 20 | 0.22 | 0.33 | 1.60% | 0.62% | 4.9% |
| 40 | -0.21 | -0.10 | -1.41% | 0.50% | 4.0% |
| 60 | -0.34 | -0.20 | -1.57% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.19 | -0.13 | -0.39 | -0.30 | -0.41 | -0.76 | -0.72 | -1.19 | -0.97 | -1.13 | -1.44 | -1.43 | -1.39 | -1.36 | -1.00 | -0.77 | -0.81 | -0.89 | -1.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.01 | 1.10 | 0.92 | 1.38 | 1.16 | 1.10 | 0.92 |
| 2013 | -0.91 | -0.24 | -0.46 | -0.63 | -0.93 | -0.24 | -0.46 |
| 2014 | -0.46 | 0.60 | 0.50 | 0.58 | 0.46 | 0.60 | 0.50 |
| 2015 | 0.17 | 0.55 | 0.38 | 0.85 | 0.65 | 0.55 | 0.38 |
| 2016 | 0.66 | 1.11 | 1.01 | 0.91 | 0.80 | 1.11 | 1.01 |
| 2017 | -0.35 | 2.12 | 1.94 | 0.95 | 0.68 | 2.12 | 1.94 |
| 2018 | 0.85 | -0.22 | -0.30 | -0.20 | -0.30 | -0.22 | -0.30 |
| 2019 | -1.18 | -0.20 | -0.27 | -0.32 | -0.38 | -0.20 | -0.27 |
| 2020 | 2.88 | 1.89 | 1.81 | 2.17 | 2.09 | 1.89 | 1.81 |
| 2021 | -2.50 | 0.87 | 0.76 | 0.51 | 0.38 | 0.87 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.73

- Top 1% of name-days: 114% of the gross P&L (60% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 7.21% against 7.15%).
- Against the market: long side 6.88% a year (Sharpe 0.67), short side 0.29% (Sharpe 0.10; positive = its names lagged the market); long share 96%. Raw: long 10.87%, short -3.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 4.54% | 0.66 | 0.14 |
| mid | 15% | 1.04% | 0.15 | 0.13 |
| high | 22% | 1.57% | 0.41 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKY@2004-01-02 | SKY | 1.146% | 16.0% | 284 |
| DBRN@2004-01-02 | ASNA | -0.955% | -13.3% | 615 |
| SVU@2004-01-02 |  | -0.879% | -12.3% | 502 |
| TFM@2010-11-05 | TFM | 0.823% | 11.5% | 509 |
| SONO@2018-08-02 | SONO | 0.788% | 11.0% | 253 |
| EAT@2004-01-02 | EAT | 0.776% | 10.8% | 1052 |
| GMCR@2004-01-02 |  | 0.721% | 10.1% | 509 |
| SCS@2004-01-02 | SCS | 0.684% | 9.6% | 1052 |
| DLTH@2015-11-20 | DLTH | -0.681% | -9.5% | 268 |
| KORS@2011-12-15 | CPRI | 0.610% | 8.5% | 911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35083 | -29.9% | -10.4990% | -14.7% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.28178 | 29.8% | 8.4090% | 11.8% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42953 | 18.9% | 8.1040% | 11.3% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.32895 | 23.5% | 7.7443% | 10.8% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29871 | -25.2% | -7.5374% | -10.5% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26501 | 25.7% | 6.8082% | 9.5% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.37780 | 15.2% | 5.7254% | 8.0% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30166 | -18.5% | -5.5663% | -7.8% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.22240 | -23.2% | -5.1519% | -7.2% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.26340 | 19.5% | 5.1386% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 113% of the gross P&L (62% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 6.86% against 6.80%).
- Against the market: long side 6.43% a year (Sharpe 0.62), short side 0.36% (Sharpe 0.12; positive = its names lagged the market); long share 95%. Raw: long 10.47%, short -3.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 3.37% | 0.46 | 0.11 |
| mid | 33% | 2.22% | 0.32 | 0.11 |
| high | 18% | 1.21% | 0.32 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONO@2018-08-02 | SONO | 1.137% | 16.7% | 209 |
| SKY@2004-01-02 | SKY | 1.061% | 15.6% | 232 |
| DBRN@2004-01-02 | ASNA | -0.969% | -14.2% | 502 |
| TFM@2010-11-05 | TFM | 0.812% | 11.9% | 417 |
| GMCR@2004-01-02 |  | 0.661% | 9.7% | 417 |
| WGO@2004-01-02 | WGO | 0.606% | 8.9% | 639 |
| DLTH@2015-11-20 | DLTH | -0.600% | -8.8% | 224 |
| SVU@2004-01-02 |  | -0.538% | -7.9% | 406 |
| SMTC@2004-01-02 | SMTC | 0.508% | 7.5% | 857 |
| TXRH@2004-10-05 | TXRH | 0.480% | 7.1% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -15.5% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33915 | 29.8% | 10.1210% | 14.9% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.42959 | -23.2% | -9.9517% | -14.6% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.35417 | 23.5% | 8.3380% | 12.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 11.9% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.41352 | 19.5% | 8.0673% | 11.9% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -11.1% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 10.0% |  |
| 2020-03-16 | SCS@2004-01-02 | SCS | 0.39986 | -16.0% | -6.4159% | -9.4% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.36 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **61,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
