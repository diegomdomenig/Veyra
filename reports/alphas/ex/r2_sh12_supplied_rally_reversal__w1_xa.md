# r2_sh12_supplied_rally_reversal__w1_xa

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 1, the pure interaction: raw residual on A_1, up_1, RR_5 / sigma and RR_21 / sigma (the day's rise against the same day's shorting).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.00** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9691% / 15% / -3022% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -15.06 |
| Sharpe, net, traded one session later | -1.76 |
| Sharpe, net of the cost model ($100M) | -3.73 |
| annual return, net of 5 bps | -2.81% |
| daily turnover | 12.4% |
| cost-model cost a year | 4.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.70% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.00 | 0.08 |
| residual Sharpe after momentum and reversal | 0.07 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.07 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.73 | -1.34 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.26 |
| Sharpe, gross, best-net half-life | -0.64 | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.79 | -1.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.00 | **0.07** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.00 | 0.07 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.11 | 0.13 | -0.07 | 0.05 | 0.20 | -0.40 | 0.00 | -0.39 | -0.10 | 0.19 | 0.24 | 0.06 | 0.21 | -0.09 | 0.35 | -1.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -15.06 | 0.00 | -18.56% | 18.32% | 145.4% |
| 2 | -7.98 | -0.27 | -9.36% | 8.80% | 69.8% |
| 5 | -5.20 | -0.50 | -6.36% | 5.50% | 43.7% |
| 10 | -3.72 | -0.56 | -4.78% | 3.82% | 30.3% |
| 20 | -2.73 | -0.62 | -3.76% | 2.66% | 21.1% |
| 40 | -2.04 | -0.61 | -3.05% | 1.88% | 14.9% |
| 60 | -1.79 | -0.64 | -2.81% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.05 | 0.02 | 0.06 | -0.05 | -0.00 | 0.05 | -0.01 | -0.10 | -0.08 | -0.02 | -0.04 | 0.05 | -0.03 | 0.00 | -0.03 | 0.09 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.14 | -17.78 | 0.14 | -17.78 | -0.88 | -2.37 |
| 2013 | -0.02 | 0.36 | -18.81 | 0.36 | -18.81 | 0.74 | -0.74 |
| 2014 | -0.21 | 0.05 | -18.04 | 0.05 | -18.04 | -1.17 | -2.53 |
| 2015 | -0.02 | 1.29 | -15.87 | 1.29 | -15.87 | -1.88 | -3.09 |
| 2016 | 0.22 | 0.82 | -15.07 | 0.82 | -15.07 | -0.20 | -1.51 |
| 2017 | -0.23 | -0.68 | -19.27 | -0.68 | -19.27 | -1.69 | -3.08 |
| 2018 | 0.10 | -0.26 | -17.20 | -0.26 | -17.20 | -0.28 | -1.58 |
| 2019 | -0.18 | -0.96 | -16.31 | -0.96 | -16.31 | -0.99 | -2.15 |
| 2020 | 0.11 | -0.08 | -10.04 | -0.08 | -10.04 | -0.15 | -0.98 |
| 2021 | 0.08 | -0.35 | -12.11 | -0.35 | -12.11 | -0.36 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.00

- Top 1% of name-days: 9691% of the gross P&L (15% of the absolute contributions); top 10 names: -3022%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.01%).
- Against the market: long side 0.34% a year (Sharpe 0.32), short side -0.35% (Sharpe -0.35; positive = its names lagged the market); long share -13991%. Raw: long 8.23%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7944% | 0.46% | 0.54 | 0.33 |
| mid | -1111% | -0.07% | -0.08 | 0.34 |
| high | -6732% | -0.39% | -0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.047% | -809.7% | 1721 |
| LE@2014-04-07 | LE | -0.047% | -808.9% | 1679 |
| CVM@2004-01-02 | CVM | -0.043% | -732.4% | 567 |
| RUBI@2014-04-02 | MGNI | -0.038% | -641.5% | 902 |
| SPWRA@2008-09-30 | SPWR | -0.036% | -620.0% | 2289 |
| PAAS@2004-01-02 | PAAS | 0.032% | 539.4% | 2517 |
| AGI@2013-02-13 | AGI | 0.032% | 538.5% | 1180 |
| GGC@2004-01-02 |  | 0.029% | 504.1% | 1175 |
| PETS@2004-01-23 | PETS | -0.029% | -498.4% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.029% | -493.4% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00171 | 230.9% | -0.3937% | -673.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00141 | 145.0% | 0.2041% | 349.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00147 | 134.8% | 0.1978% | 338.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00260 | -67.2% | -0.1744% | -298.5% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00237 | 72.4% | 0.1714% | 293.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00174 | 92.7% | 0.1617% | 276.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00173 | -92.8% | 0.1605% | 274.8% | yes |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00245 | 65.5% | -0.1603% | -274.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00189 | 83.4% | -0.1575% | -269.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00230 | 67.9% | -0.1562% | -267.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.06 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **34,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
