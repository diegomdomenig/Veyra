# r2_an14_rc_valuation_vs_fundamental__muted

Main restricted to rating changes the tape has not confirmed by 15:30 of k (a * z1530[k] < 0.66, AN1's cut): x = sign(sF - sV), DECAY 21.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 13% / -40% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.42 |
| residual Sharpe after momentum and reversal | 0.41 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.50 |
| rank IC x 100 | 0.10 | 0.21 |
| IC t-stat | 2.24 | 4.29 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.42 |
| Sharpe, gross, best-net half-life | 0.27 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.41** | 0.33 | -0.12 | 0.06 |
| unsmoothed (h0) | 0.43 | 0.41 | 0.33 | -0.12 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.08 | 0.05 | -0.03 | 0.01 | 0.47 | -0.07 | 0.25 | 0.08 | -0.22 | -0.21 | -0.17 | -0.15 | 0.17 | 0.25 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.43 | -1.15% | 3.68% | 29.2% |
| 2 | -0.26 | 0.17 | -1.46% | 2.19% | 17.3% |
| 5 | -0.33 | 0.03 | -1.62% | 1.54% | 12.2% |
| 10 | -0.27 | 0.04 | -1.16% | 1.11% | 8.8% |
| 20 | -0.28 | -0.01 | -1.05% | 0.79% | 6.3% |
| 40 | -0.12 | 0.13 | -0.42% | 0.60% | 4.8% |
| 60 | 0.03 | 0.27 | 0.10% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.10 | 0.11 | 0.08 | 0.08 | 0.08 | 0.09 | 0.05 | 0.02 | 0.03 | 0.06 | 0.05 | 0.00 | -0.03 | 0.04 | 0.03 | 0.06 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.79 | 0.06 | 0.79 | 0.06 | 1.04 | 0.80 |
| 2013 | 0.25 | 1.72 | 0.92 | 1.72 | 0.92 | 0.55 | 0.19 |
| 2014 | 0.16 | 1.34 | 0.52 | 1.34 | 0.52 | 1.98 | 1.62 |
| 2015 | 0.33 | 2.10 | 1.47 | 2.10 | 1.47 | 1.29 | 1.02 |
| 2016 | -0.08 | -0.48 | -1.01 | -0.48 | -1.01 | -1.22 | -1.51 |
| 2017 | 0.14 | -0.47 | -0.85 | -0.47 | -0.85 | 1.22 | 0.96 |
| 2018 | -0.06 | -0.13 | -0.72 | -0.13 | -0.72 | -0.71 | -0.91 |
| 2019 | 0.10 | 0.51 | -0.13 | 0.51 | -0.13 | -0.44 | -0.67 |
| 2020 | 0.05 | -0.35 | -0.91 | -0.35 | -0.91 | 0.25 | 0.04 |
| 2021 | 0.14 | -0.21 | -0.81 | -0.21 | -0.81 | 0.24 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -34% of the gross P&L (13% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.98% against 2.75%).
- Against the market: long side 0.34% a year (Sharpe 0.07), short side 2.46% (Sharpe 0.44; positive = its names lagged the market); long share 12%. Raw: long 6.39%, short -3.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.79% | 0.67 | 0.08 |
| mid | -12% | -0.33% | -0.09 | 0.24 |
| high | 47% | 1.29% | 0.25 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | -0.311% | -11.3% | 384 |
| LPI@2011-12-15 | LPI | 0.309% | 11.2% | 124 |
| APA@2004-01-02 | APA | -0.306% | -11.2% | 295 |
| SPR@2006-11-21 | SPR | 0.303% | 11.0% | 133 |
| MGNX@2013-10-10 | MGNX | -0.302% | -11.0% | 87 |
| RIMM@2004-01-02 | BB | 0.289% | 10.5% | 286 |
| MRTX@2013-07-15 | MRTX | -0.277% | -10.1% | 105 |
| ROSE@2006-02-13 | ROSE | -0.274% | -10.0% | 84 |
| EDIT@2016-02-03 | EDIT | -0.273% | -9.9% | 40 |
| PETD@2004-01-02 | PDCE | -0.262% | -9.5% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02099 | 130.4% | -2.7376% | -10.0% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.06117 | -44.4% | -2.7170% | -9.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.04837 | -51.5% | 2.4891% | 9.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.02839 | -87.3% | 2.4796% | 9.0% | yes |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.06824 | 35.4% | -2.4136% | -8.8% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | -0.14471 | 15.6% | -2.2559% | -8.2% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.06958 | -28.2% | -1.9598% | -7.1% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | -0.06331 | -29.2% | 1.8505% | 6.7% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | -0.04782 | -36.7% | 1.7539% | 6.4% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.05256 | 33.2% | 1.7430% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **89,707**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
