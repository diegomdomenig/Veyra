# r2_nw39_channel_reaction_drift__g_con

Single group CON (contracts): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 15% / 29% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 12.1% |
| cost-model cost a year | 6.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.87% / -1.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.33 |
| residual Sharpe after momentum and reversal | 0.33 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.41 |
| rank IC x 100 | 0.08 | 0.04 |
| IC t-stat | 1.78 | 0.87 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.16 |
| Sharpe, gross, best-net half-life | 0.14 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.17 |
| best-net half-life | 10 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.33** | 0.07 | -0.23 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.33 | 0.07 | -0.23 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.03 | 0.02 | 0.01 | -0.10 | 0.03 | 0.01 | 0.05 | 0.04 | -0.02 | -0.03 | -0.06 | -0.03 | -0.04 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.26 | -4.43% | 6.53% | 51.8% |
| 2 | -0.43 | 0.06 | -3.50% | 3.71% | 29.5% |
| 5 | -0.31 | 0.05 | -2.21% | 2.33% | 18.5% |
| 10 | -0.18 | 0.14 | -0.99% | 1.52% | 12.1% |
| 20 | -0.19 | 0.09 | -0.84% | 0.99% | 7.9% |
| 40 | -0.31 | -0.07 | -1.20% | 0.69% | 5.4% |
| 60 | -0.43 | -0.20 | -1.53% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.05 | 0.02 | -0.01 | 0.06 | 0.06 | 0.04 | -0.00 | 0.04 | 0.01 | 0.02 | 0.02 | 0.03 | 0.04 | 0.04 | 0.06 | 0.06 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.01 | -0.65 | -0.01 | -0.65 | 0.16 | -0.23 |
| 2013 | -0.03 | -0.75 | -1.78 | -0.75 | -1.78 | 0.22 | -0.24 |
| 2014 | 0.10 | 0.04 | -0.83 | 0.04 | -0.83 | 0.90 | 0.46 |
| 2015 | 0.22 | 2.04 | 1.12 | 2.04 | 1.12 | -0.12 | -0.50 |
| 2016 | 0.11 | -0.18 | -0.95 | -0.18 | -0.95 | -1.53 | -1.95 |
| 2017 | 0.04 | -1.79 | -2.90 | -1.79 | -2.90 | 1.20 | 0.75 |
| 2018 | 0.11 | 1.34 | 0.51 | 1.34 | 0.51 | 1.26 | 0.92 |
| 2019 | 0.08 | 0.52 | -0.09 | 0.52 | -0.09 | -0.54 | -0.78 |
| 2020 | 0.10 | 0.17 | -0.32 | 0.17 | -0.32 | -0.16 | -0.35 |
| 2021 | 0.04 | 0.89 | 0.18 | 0.89 | 0.18 | 0.48 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -13% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.80% against 2.31%).
- Against the market: long side 1.87% a year (Sharpe 0.29), short side 0.31% (Sharpe 0.04; positive = its names lagged the market); long share 86%. Raw: long 7.51%, short -5.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 2.45% | 0.46 | 0.20 |
| mid | -21% | -0.49% | -0.08 | 0.26 |
| high | 15% | 0.35% | 0.07 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MMR@2004-01-02 | MMR | -0.789% | -34.2% | 15 |
| SABR@2014-04-17 | SABR | 0.572% | 24.8% | 123 |
| GVA@2004-01-02 | GVA | 0.513% | 22.2% | 221 |
| SAIC@2013-09-30 | SAIC | -0.510% | -22.1% | 440 |
| DSX@2005-03-18 | DSX | 0.501% | 21.7% | 186 |
| TGI@2004-01-02 | TGI | 0.493% | 21.3% | 141 |
| TWST@2018-10-31 | TWST | -0.491% | -21.3% | 48 |
| SGMS@2004-01-02 | SGMS | -0.473% | -20.5% | 334 |
| WFII@2004-01-02 | KTOS | 0.421% | 18.2% | 385 |
| ZUO@2018-04-12 | ZUO | 0.421% | 18.2% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.10275 | 87.0% | -8.9394% | -38.8% |  |
| 2016-08-03 | RUBI@2014-04-02 | RUBI | -0.10058 | -32.7% | 3.2889% | 14.3% |  |
| 2021-08-04 | ARCT@2017-11-16 | ARCT | 0.13051 | -23.2% | -3.0224% | -13.1% |  |
| 2019-10-24 | FTI@2004-01-02 | FTI | -0.24197 | -11.8% | 2.8491% | 12.4% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | -0.05403 | -52.3% | 2.8251% | 12.2% |  |
| 2018-03-08 | CMTL@2004-01-02 | CMTL | 0.11895 | 23.7% | 2.8231% | 12.2% |  |
| 2020-03-12 | NVEE@2013-09-30 | NVEE | -0.12402 | -22.4% | 2.7835% | 12.1% |  |
| 2014-06-06 | CMTL@2004-01-02 | CMTL | -0.15375 | 17.5% | -2.6890% | -11.7% |  |
| 2020-03-16 | SAIC@2013-09-30 | SAIC | 0.16062 | -16.6% | -2.6611% | -11.5% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.12672 | 19.3% | -2.4468% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.08 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **76,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
