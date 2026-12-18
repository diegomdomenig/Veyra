# r2_fs90_fourteen_week_quarter__ant_small

Anticipation leg alone, events only in names with market cap below the universe median at t-1.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.69 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 62% / 55% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 5.88% |
| daily turnover | 5.3% |
| cost-model cost a year | 9.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 6.34% / 0.29% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.56 | 0.55 |
| residual Sharpe after momentum and reversal | 0.69 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.67 |
| rank IC x 100 | 0.22 | 0.26 |
| IC t-stat | 0.48 | 1.00 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.77 |
| Sharpe, gross, best-net half-life | 0.69 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.62 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.69** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.56 | 0.50 | 0.05 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | -0.00 | -0.04 | 0.01 | 0.07 | 0.01 | 0.02 | 0.00 | -0.02 | 0.02 | -0.03 | 0.02 | -0.03 | 0.00 | 0.02 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.56 | 4.46% | 0.74% | 5.9% |
| 2 | 0.61 | 0.69 | 5.88% | 0.67% | 5.3% |
| 5 | 0.58 | 0.66 | 5.32% | 0.63% | 5.0% |
| 10 | 0.49 | 0.57 | 4.30% | 0.59% | 4.7% |
| 20 | 0.37 | 0.45 | 3.03% | 0.56% | 4.4% |
| 40 | -0.01 | 0.08 | -0.09% | 0.55% | 4.3% |
| 60 | -0.46 | -0.36 | -3.53% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.40 | 0.58 | 0.33 | 0.47 | 0.25 | -0.13 | -0.36 | -0.91 | -0.64 | -0.62 | -1.01 | -0.87 | -0.81 | -0.55 | -0.39 | -0.08 | -0.03 | -0.08 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.62 | 0.49 | 0.47 | 0.34 | 0.62 | 0.49 |
| 2013 | -1.06 | -0.04 | -0.23 | -0.71 | -0.95 | -0.04 | -0.23 |
| 2014 | 0.31 | 0.58 | 0.49 | 0.51 | 0.41 | 0.58 | 0.49 |
| 2015 | 0.45 | 0.00 | -0.13 | 0.39 | 0.23 | 0.00 | -0.13 |
| 2016 | 0.64 | 0.45 | 0.38 | 0.42 | 0.36 | 0.45 | 0.38 |
| 2017 | 1.28 | 1.74 | 1.60 | 0.88 | 0.65 | 1.74 | 1.60 |
| 2018 | 1.91 | 0.35 | 0.29 | 0.42 | 0.35 | 0.35 | 0.29 |
| 2019 | -2.12 | 0.32 | 0.28 | 0.13 | 0.10 | 0.32 | 0.28 |
| 2020 | 3.93 | 1.76 | 1.72 | 1.93 | 1.89 | 1.76 | 1.72 |
| 2021 | -2.82 | 1.21 | 1.13 | 0.51 | 0.41 | 1.21 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 112% of the gross P&L (62% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 6.69% against 6.62%).
- Against the market: long side 6.34% a year (Sharpe 0.64), short side 0.29% (Sharpe 0.12; positive = its names lagged the market); long share 96%. Raw: long 9.46%, short -2.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 4.47% | 0.63 | 0.12 |
| mid | 37% | 2.44% | 0.34 | 0.10 |
| high | -4% | -0.30% | -0.15 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKY@2004-01-02 | SKY | 1.145% | 17.3% | 169 |
| SONO@2018-08-02 | SONO | 1.046% | 15.8% | 147 |
| WGO@2004-01-02 | WGO | 1.019% | 15.4% | 548 |
| DBRN@2004-01-02 | ASNA | -0.952% | -14.4% | 452 |
| SVU@2004-01-02 | SVU | -0.879% | -13.3% | 375 |
| TFM@2010-11-05 | TFM | 0.820% | 12.4% | 392 |
| EAT@2004-01-02 | EAT | 0.755% | 11.4% | 732 |
| DENN@2005-05-10 | DENN | 0.694% | 10.5% | 468 |
| SCS@2004-01-02 | SCS | 0.683% | 10.3% | 732 |
| DLTH@2015-11-20 | DLTH | -0.680% | -10.3% | 194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35083 | -29.9% | -10.4990% | -15.9% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33908 | 29.8% | 10.1189% | 15.3% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42953 | 18.9% | 8.1040% | 12.3% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.32935 | 23.5% | 7.7536% | 11.7% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29871 | -25.2% | -7.5374% | -11.4% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26501 | 25.7% | 6.8082% | 10.3% |  |
| 2019-10-23 | WGO@2004-01-02 | WGO | 0.37893 | 15.2% | 5.7629% | 8.7% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.37780 | 15.2% | 5.7254% | 8.7% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30166 | -18.5% | -5.5663% | -8.4% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.22243 | -23.2% | -5.1527% | -7.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 110% of the gross P&L (64% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 5.33% against 5.27%).
- Against the market: long side 4.86% a year (Sharpe 0.49), short side 0.39% (Sharpe 0.16; positive = its names lagged the market); long share 92%. Raw: long 7.57%, short -2.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 2.93% | 0.39 | 0.10 |
| mid | 53% | 2.78% | 0.41 | 0.08 |
| high | -8% | -0.44% | -0.22 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONO@2018-08-02 | SONO | 1.173% | 22.3% | 109 |
| WGO@2004-01-02 | WGO | 1.094% | 20.8% | 430 |
| SKY@2004-01-02 | SKY | 1.061% | 20.1% | 127 |
| DBRN@2004-01-02 | ASNA | -0.968% | -18.4% | 364 |
| TFM@2010-11-05 | TFM | 0.809% | 15.4% | 317 |
| DLTH@2015-11-20 | DLTH | -0.599% | -11.4% | 158 |
| SVU@2004-01-02 | SVU | -0.538% | -10.2% | 296 |
| SMTC@2004-01-02 | SMTC | 0.509% | 9.7% | 582 |
| PPO@2007-06-28 | PPO | 0.468% | 8.9% | 262 |
| RECN@2004-01-02 | RGP | 0.455% | 8.6% | 563 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -20.0% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33915 | 29.8% | 10.1210% | 19.2% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.42959 | -23.2% | -9.9517% | -18.9% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.35417 | 23.5% | 8.3380% | 15.9% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 15.4% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.41352 | 19.5% | 8.0673% | 15.3% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -14.3% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 13.0% |  |
| 2020-03-16 | SCS@2004-01-02 | SCS | 0.39986 | -16.0% | -6.4159% | -12.2% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.21 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **62,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
