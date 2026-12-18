# r2_sh1_svr_level_structural__w63

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 63 sessions (variant a).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.60% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.96 |
| residual Sharpe after momentum and reversal | 0.72 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.03 |
| rank IC x 100 | 0.15 | 0.21 |
| IC t-stat | 2.03 | 2.66 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.81 |
| Sharpe, gross, best-net half-life | 0.85 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.61 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.72** | 0.07 | 0.07 | 0.06 |
| unsmoothed (h0) | 0.89 | 0.72 | 0.07 | 0.07 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.10 | -0.02 | 0.10 | -0.13 | 0.19 | -0.36 | 0.17 | 0.08 | -0.14 | 0.03 | 0.06 | 0.03 | 0.09 | 0.26 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.89 | 0.44% | 0.72% | 5.7% |
| 2 | 0.40 | 0.86 | 0.65% | 0.48% | 3.8% |
| 5 | 0.43 | 0.84 | 0.70% | 0.41% | 3.2% |
| 10 | 0.47 | 0.84 | 0.76% | 0.36% | 2.9% |
| 20 | 0.52 | 0.86 | 0.86% | 0.32% | 2.5% |
| 40 | 0.53 | 0.85 | 0.89% | 0.29% | 2.3% |
| 60 | 0.50 | 0.81 | 0.84% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.68 | 1.73 | 2.68 | 1.73 | 2.68 | 2.19 |
| 2013 | 0.15 | 0.91 | -0.19 | 0.91 | -0.19 | 0.17 | -0.37 |
| 2014 | 0.44 | 3.20 | 2.29 | 3.20 | 2.29 | 2.28 | 1.83 |
| 2015 | 0.03 | 1.06 | 0.20 | 1.06 | 0.20 | 1.35 | 0.87 |
| 2016 | 0.41 | 1.66 | 1.02 | 1.66 | 1.02 | 1.30 | 0.95 |
| 2017 | 0.09 | 1.84 | 1.06 | 1.84 | 1.06 | 2.06 | 1.64 |
| 2018 | -0.41 | -0.30 | -0.96 | -0.30 | -0.96 | -0.28 | -0.64 |
| 2019 | 0.22 | 2.25 | 1.49 | 2.25 | 1.49 | 2.54 | 2.11 |
| 2020 | -0.21 | -1.23 | -1.58 | -1.23 | -1.58 | -0.83 | -1.03 |
| 2021 | 0.36 | 1.26 | 0.77 | 1.26 | 0.77 | 1.32 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -16% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.49% against 1.41%).
- Against the market: long side 0.94% a year (Sharpe 1.11), short side 0.47% (Sharpe 0.55; positive = its names lagged the market); long share 67%. Raw: long 8.82%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.08% | 0.82 | 0.34 |
| mid | -7% | -0.09% | -0.08 | 0.34 |
| high | 30% | 0.42% | 0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.040% | -2.9% | 2517 |
| CLR@2007-05-15 | CLR | -0.036% | -2.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -2.2% | 1531 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.2% | 2517 |
| HEES@2006-01-31 | HEES | 0.031% | 2.2% | 2411 |
| W@2014-10-02 | W | -0.030% | -2.2% | 1573 |
| WAL@2005-06-30 | WAL | 0.029% | 2.1% | 2517 |
| GME@2004-01-02 | GME | 0.029% | 2.0% | 2283 |
| NXPI@2010-08-06 | NXPI | 0.027% | 2.0% | 2517 |
| TWP@2004-01-02 | TREX | -0.027% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1929% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1609% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1341% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00071 | 171.6% | -0.1221% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00108 | 110.5% | -0.1194% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1107% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00071 | 134.8% | 0.0962% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00033 | 295.4% | 0.0961% | 0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00090 | 106.0% | 0.0953% | 0.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00097 | 92.4% | -0.0900% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.14 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **15,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
