# r2_in61_gift_family_transfer__wide

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120.

Family IN, catalogue idea IN61; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.56 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.56 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 317% / 19% / 48% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.61 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.30 | 0.46 |
| residual Sharpe after momentum and reversal | 0.56 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.67 |
| rank IC x 100 | -0.09 | 0.62 |
| IC t-stat | -0.33 | 2.10 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.71 |
| Sharpe, gross, best-net half-life | 0.53 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.29 |
| best-net half-life | 10 | 10 |
| style R² | 0.10 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.53 | **0.56** | -0.04 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.30 | 0.32 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.13 | 0.12 | 0.06 | 0.02 | 0.07 | -0.12 | -0.04 | 0.04 | -0.16 | -0.01 | -0.17 | 0.01 | -0.19 | 0.12 | 0.10 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.30 | -0.31% | 0.48% | 3.8% |
| 2 | -0.07 | 0.38 | -0.10% | 0.40% | 3.2% |
| 5 | 0.05 | 0.49 | 0.08% | 0.37% | 3.0% |
| 10 | 0.11 | 0.53 | 0.15% | 0.35% | 2.8% |
| 20 | 0.09 | 0.50 | 0.12% | 0.33% | 2.6% |
| 40 | -0.01 | 0.41 | -0.01% | 0.31% | 2.5% |
| 60 | -0.11 | 0.30 | -0.15% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.10 | -0.13 | -0.11 | -0.10 | -0.12 | -0.09 | -0.11 | -0.13 | -0.16 | -0.18 | -0.19 | -0.15 | -0.15 | -0.19 | -0.17 | -0.20 | -0.18 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.16 | -0.48 | -0.92 | -0.66 | -1.18 | -0.48 | -0.92 |
| 2023 | -0.34 | 1.55 | 1.14 | 1.30 | 0.80 | 1.55 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.53

- Top 1% of name-days: 317% of the gross P&L (19% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.78% against 0.75%).
- Against the market: long side 0.44% a year (Sharpe 0.25), short side 0.28% (Sharpe 0.26; positive = its names lagged the market); long share 61%. Raw: long 1.38%, short -0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.07% | 0.09 | 0.21 |
| mid | 66% | 0.50% | 0.51 | 0.29 |
| high | 25% | 0.19% | 0.16 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APP@2021-04-15 | APP | 0.254% | 33.6% | 438 |
| CENX@2004-01-02 | CENX | 0.200% | 26.5% | 480 |
| DISH@2004-01-02 | DISH | -0.166% | -22.0% | 461 |
| BIGC@2020-08-05 | BIGC | -0.166% | -22.0% | 501 |
| SCSS@2004-01-02 | SNBR | -0.165% | -21.9% | 501 |
| BTAI@2018-03-08 | BTAI | -0.162% | -21.5% | 419 |
| QNST@2010-02-11 | QNST | 0.158% | 20.9% | 501 |
| AMKR@2004-01-02 | AMKR | 0.150% | 19.8% | 501 |
| ESTC@2018-10-05 | ESTC | 0.131% | 17.4% | 501 |
| ACGL@2004-01-02 | ACGL | 0.127% | 16.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00331 | 53.7% | 0.1777% | 11.8% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00278 | -63.8% | -0.1775% | -11.8% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00368 | -42.1% | -0.1549% | -10.3% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00222 | 68.4% | 0.1521% | 10.1% |  |
| 2022-11-01 | VRNS@2014-02-28 | VRNS | 0.00416 | -35.5% | -0.1476% | -9.8% |  |
| 2023-12-01 | ESTC@2018-10-05 | ESTC | 0.00389 | 37.1% | 0.1445% | 9.6% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | 0.00453 | -30.5% | -0.1380% | -9.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00147 | 87.8% | 0.1295% | 8.6% |  |
| 2022-11-04 | BIGC@2020-08-05 | BIGC | 0.00421 | -30.1% | -0.1268% | -8.4% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | 0.00217 | 55.7% | 0.1210% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 460% of the gross P&L (19% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.46% against 0.43%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.35% (Sharpe 0.32; positive = its names lagged the market); long share 9%. Raw: long 0.97%, short -0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.03% | -0.04 | 0.21 |
| mid | 101% | 0.43% | 0.44 | 0.29 |
| high | 7% | 0.03% | 0.02 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APP@2021-04-15 | APP | 0.219% | 51.6% | 438 |
| QNST@2010-02-11 | QNST | 0.171% | 40.3% | 501 |
| SCSS@2004-01-02 | SNBR | -0.170% | -39.9% | 501 |
| BIGC@2020-08-05 | BIGC | -0.161% | -37.9% | 501 |
| CENX@2004-01-02 | CENX | 0.156% | 36.6% | 480 |
| AMKR@2004-01-02 | AMKR | 0.152% | 35.9% | 501 |
| DISH@2004-01-02 | DISH | -0.143% | -33.6% | 461 |
| ESTC@2018-10-05 | ESTC | 0.133% | 31.3% | 501 |
| TRUP@2014-07-18 | TRUP | -0.131% | -30.8% | 501 |
| ANET@2014-06-06 | ANET | 0.126% | 29.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00277 | -63.8% | -0.1769% | -20.9% |  |
| 2022-11-01 | VRNS@2014-02-28 | VRNS | 0.00447 | -35.5% | -0.1588% | -18.8% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00294 | 53.7% | 0.1580% | 18.7% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00369 | -42.1% | -0.1555% | -18.4% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00225 | 68.4% | 0.1541% | 18.2% |  |
| 2023-12-01 | ESTC@2018-10-05 | ESTC | 0.00387 | 37.1% | 0.1436% | 17.0% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | 0.00457 | -30.5% | -0.1393% | -16.5% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | 0.00230 | 55.7% | 0.1283% | 15.2% |  |
| 2022-11-04 | BIGC@2020-08-05 | BIGC | 0.00424 | -30.1% | -0.1276% | -15.1% |  |
| 2023-02-10 | LYFT@2019-03-29 | LYFT | 0.00338 | -36.4% | -0.1233% | -14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.44 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **6,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
