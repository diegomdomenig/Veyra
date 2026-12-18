# r2_fs42_bb_price_anchor__leg

Leg: 1 where the close of t-1 is more than 5% below the anchor, 0 for other names with a valid anchor, no position elsewhere.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 15% / 92% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0078 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 8.5% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / -0.19% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.51 |
| residual Sharpe after momentum and reversal | 0.55 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.50 |
| rank IC x 100 | -0.11 | -0.25 |
| IC t-stat | -0.63 | -1.32 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.63 |
| Sharpe, gross, best-net half-life | 0.31 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.06 |
| best-net half-life | 5 | 2 |
| style R² | 0.33 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.55** | -0.35 | 0.24 | 0.25 |
| unsmoothed (h0) | 0.50 | 0.55 | -0.35 | 0.24 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.20 | -0.04 | -0.09 | 0.05 | 0.13 | -0.49 | -0.10 | -0.21 | -0.16 | 0.20 | 0.23 | 0.20 | 0.20 | -0.14 | 0.33 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.50 | -1.51% | 3.10% | 24.6% |
| 2 | -0.11 | 0.37 | -0.41% | 1.51% | 12.0% |
| 5 | -0.06 | 0.31 | -0.20% | 1.07% | 8.5% |
| 10 | -0.10 | 0.20 | -0.34% | 0.82% | 6.5% |
| 20 | -0.07 | 0.20 | -0.24% | 0.71% | 5.6% |
| 40 | -0.10 | 0.14 | -0.33% | 0.55% | 4.4% |
| 60 | -0.34 | -0.11 | -1.12% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.16 | -0.10 | -0.12 | -0.11 | -0.16 | -0.20 | -0.25 | -0.27 | -0.28 | -0.29 | -0.21 | -0.30 | -0.24 | -0.30 | -0.10 | -0.23 | -0.25 | -0.20 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.36 | 0.37 | 1.36 | 0.37 | 1.60 | 1.15 |
| 2013 | -0.15 | 1.37 | 0.09 | 1.37 | 0.09 | 1.42 | 0.92 |
| 2014 | 0.13 | -0.09 | -1.32 | -0.09 | -1.32 | -0.13 | -0.63 |
| 2015 | -0.60 | -1.48 | -2.40 | -1.48 | -2.40 | -1.66 | -2.02 |
| 2016 | -0.25 | -0.48 | -1.77 | -0.48 | -1.77 | -0.76 | -1.24 |
| 2017 | -0.11 | 0.06 | -0.94 | 0.06 | -0.94 | -0.12 | -0.51 |
| 2018 | -1.16 | -1.39 | -2.35 | -1.39 | -2.35 | -1.09 | -1.46 |
| 2019 | 0.45 | 1.33 | 0.26 | 1.33 | 0.26 | 0.56 | 0.15 |
| 2020 | -0.01 | 1.39 | 0.82 | 1.39 | 0.82 | 1.28 | 1.02 |
| 2021 | 0.27 | 1.56 | 0.64 | 1.56 | 0.64 | 0.97 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 122% of the gross P&L (15% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.82% against 1.84%).
- Against the market: long side 1.33% a year (Sharpe 0.36), short side 0.51% (Sharpe 0.15; positive = its names lagged the market); long share 72%. Raw: long 9.19%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.40% | -0.23 | 0.24 |
| mid | 59% | 1.09% | 0.55 | 0.31 |
| high | 62% | 1.15% | 0.49 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.352% | 19.2% | 104 |
| QLYS@2012-09-28 | QLYS | 0.303% | 16.5% | 461 |
| DDS@2004-01-02 | DDS | 0.234% | 12.7% | 1391 |
| ILMN@2004-01-02 | ILMN | 0.170% | 9.2% | 445 |
| MYGN@2004-01-02 | MYGN | 0.161% | 8.8% | 1018 |
| CPLA@2006-11-10 | CPLA | 0.161% | 8.7% | 693 |
| CBOE@2010-06-15 | CBOE | 0.151% | 8.2% | 838 |
| FLEX@2004-01-02 | FLEX | 0.149% | 8.1% | 1939 |
| QCOM@2004-01-02 | QCOM | 0.137% | 7.4% | 1493 |
| MVSN@2004-01-02 | ROVI | -0.125% | -6.8% | 318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | KMRT@2004-01-02 | SHLD | 0.09547 | 18.7% | 1.7819% | 9.7% |  |
| 2020-12-18 | QLYS@2012-09-28 | QLYS | 0.07379 | 18.7% | 1.3774% | 7.5% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.03607 | -24.2% | -0.8711% | -4.7% |  |
| 2021-01-25 | TR@2004-01-02 | TR | 0.05562 | 15.7% | 0.8710% | 4.7% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.03179 | 27.0% | 0.8589% | 4.7% |  |
| 2012-02-24 | KMRT@2004-01-02 | SHLD | 0.06819 | 10.5% | 0.7183% | 3.9% |  |
| 2012-02-23 | HPQ@2004-01-02 | HPQ | 0.10874 | -6.5% | -0.7102% | -3.9% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01330 | 51.9% | 0.6900% | 3.8% |  |
| 2020-03-16 | SWKS@2004-01-02 | SWKS | -0.03775 | -18.2% | 0.6867% | 3.7% |  |
| 2012-02-21 | KMRT@2004-01-02 | SHLD | 0.09961 | -6.6% | -0.6558% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.18 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **20,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
