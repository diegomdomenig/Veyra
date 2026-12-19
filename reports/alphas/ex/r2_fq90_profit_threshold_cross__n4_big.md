# r2_fq90_profit_threshold_cross__n4_big

Streak 4, events in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.15 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 37% / 316% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.10 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.05 | 0.03 |
| residual Sharpe after momentum and reversal | -0.01 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.12 |
| rank IC x 100 | -0.10 | -0.12 |
| IC t-stat | -0.82 | -0.93 |
| P&L t-stat, gross, unsmoothed | 0.15 | 0.10 |
| Sharpe, gross, best-net half-life | 0.12 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.09 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.12 | **-0.01** | 0.24 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.05 | -0.08 | 0.26 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.01 | -0.03 | 0.02 | -0.02 | 0.32 | 0.00 | 0.11 | 0.05 | -0.11 | -0.15 | -0.08 | -0.11 | 0.14 | 0.13 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.05 | -1.08% | 0.98% | 7.8% |
| 2 | -0.18 | 0.10 | -0.54% | 0.60% | 4.8% |
| 5 | -0.13 | 0.12 | -0.39% | 0.50% | 3.9% |
| 10 | -0.14 | 0.09 | -0.42% | 0.44% | 3.5% |
| 20 | -0.16 | 0.06 | -0.47% | 0.39% | 3.1% |
| 40 | -0.17 | 0.05 | -0.46% | 0.35% | 2.8% |
| 60 | -0.16 | 0.07 | -0.41% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.12 | -0.12 | -0.14 | -0.12 | -0.10 | -0.07 | -0.05 | -0.06 | -0.04 | -0.06 | -0.04 | -0.01 | -0.00 | -0.04 | -0.05 | -0.04 | -0.07 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 1.69 | 1.46 | 1.65 | 1.28 | 1.69 | 1.46 |
| 2013 | 0.34 | -0.59 | -0.86 | -0.85 | -1.32 | -0.59 | -0.86 |
| 2014 | -0.69 | -0.77 | -1.07 | -1.04 | -1.58 | -0.77 | -1.07 |
| 2015 | 0.05 | 0.60 | 0.37 | 0.74 | 0.36 | 0.60 | 0.37 |
| 2016 | 0.13 | -2.62 | -2.81 | -2.83 | -3.14 | -2.62 | -2.81 |
| 2017 | -0.37 | 0.06 | -0.24 | -0.04 | -0.51 | 0.06 | -0.24 |
| 2018 | 0.20 | -0.33 | -0.62 | -0.10 | -0.59 | -0.33 | -0.62 |
| 2019 | -0.14 | 0.47 | 0.23 | 0.48 | 0.07 | 0.47 | 0.23 |
| 2020 | -0.55 | 1.49 | 1.27 | 1.18 | 0.85 | 1.49 | 1.27 |
| 2021 | 0.56 | 0.89 | 0.64 | 0.87 | 0.48 | 0.89 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.12

- Top 1% of name-days: 46% of the gross P&L (37% of the absolute contributions); top 10 names: 316%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.46% against 0.36%).
- Against the market: long side -0.49% a year (Sharpe -0.18), short side 0.84% (Sharpe 0.25; positive = its names lagged the market); long share -144%. Raw: long 7.39%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | -0.18% | -0.25 | 0.03 |
| mid | 231% | 0.83% | 0.47 | 0.33 |
| high | -82% | -0.29% | -0.11 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.255% | 71.4% | 1532 |
| VRX@2004-01-02 | BHC | 0.188% | 52.6% | 2517 |
| DVN@2004-01-02 | DVN | 0.186% | 52.1% | 2517 |
| WFR@2004-01-02 | SUNE | 0.181% | 50.8% | 595 |
| ANR@2005-02-15 | ANR | 0.157% | 44.0% | 564 |
| FSL@2011-05-26 |  | 0.153% | 42.8% | 902 |
| HTZ@2006-11-16 | HTZ | 0.137% | 38.4% | 1902 |
| BG@2004-01-02 | BG | 0.130% | 36.5% | 2517 |
| NKTR@2004-01-02 | NKTR | -0.130% | -36.5% | 1364 |
| SM@2004-01-02 | SM | -0.130% | -36.3% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01720 | 55.4% | 0.9524% | 26.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01643 | 55.9% | -0.9190% | -25.8% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01947 | 43.1% | 0.8386% | 23.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.01263 | 61.9% | -0.7817% | -21.9% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.01455 | 51.3% | -0.7462% | -20.9% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02087 | 35.5% | -0.7409% | -20.8% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01593 | -43.3% | 0.6896% | 19.3% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01543 | 40.2% | -0.6205% | -17.4% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01539 | 33.9% | -0.5224% | -14.7% |  |
| 2020-03-24 | LTD@2004-01-02 | LB | -0.01323 | 39.0% | -0.5166% | -14.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -347% of the gross P&L (35% of the absolute contributions); top 10 names: 912%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.24% against 0.16%).
- Against the market: long side -1.14% a year (Sharpe -0.41), short side 1.28% (Sharpe 0.39; positive = its names lagged the market); long share -776%. Raw: long 6.74%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | -0.13% | -0.17 | 0.03 |
| mid | 415% | 0.65% | 0.36 | 0.33 |
| high | -230% | -0.36% | -0.14 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.253% | 162.3% | 1532 |
| DVN@2004-01-02 | DVN | 0.194% | 124.3% | 2516 |
| WFR@2004-01-02 | SUNE | 0.190% | 122.1% | 493 |
| VRX@2004-01-02 | BHC | 0.184% | 118.1% | 2516 |
| ANR@2005-02-15 | ANR | 0.167% | 107.4% | 198 |
| FSL@2011-05-26 |  | 0.151% | 96.6% | 885 |
| NFX@2004-01-02 |  | 0.144% | 92.3% | 1791 |
| MVSN@2004-01-02 | ROVI | 0.140% | 89.8% | 239 |
| VSAT@2004-01-02 | VSAT | -0.132% | -84.6% | 1896 |
| HTZ@2006-11-16 | HTZ | 0.131% | 83.8% | 964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01687 | 55.4% | 0.9340% | 60.0% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01655 | 55.9% | -0.9253% | -59.5% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01980 | 43.1% | 0.8528% | 54.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.01263 | 61.9% | -0.7821% | -50.2% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.01439 | 51.3% | -0.7379% | -47.4% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02075 | 35.5% | -0.7368% | -47.3% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.01618 | -43.3% | 0.7006% | 45.0% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01536 | 40.2% | -0.6178% | -39.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01200 | -50.5% | 0.6058% | 38.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00548 | 108.3% | 0.5930% | 38.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.06 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **91,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
