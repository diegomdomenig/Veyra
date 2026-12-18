# r2_ps6_rev_ex_jump__g0

PS6 with gamma = 0: reversal of the ordinary days only, jump days ignored.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 17.9% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 1.07% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.70 |
| residual Sharpe after momentum and reversal | 0.46 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.71 |
| rank IC x 100 | -0.01 | 0.10 |
| IC t-stat | -0.05 | 0.49 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.77 |
| Sharpe, gross, best-net half-life | 0.68 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.55 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.46** | 0.01 | 0.90 | 0.97 |
| unsmoothed (h0) | 0.86 | 0.46 | 0.01 | 0.90 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | 0.03 | -0.11 | 0.07 | 0.26 | -0.25 | -0.60 | -0.05 | -0.29 | 0.15 | 0.26 | 0.17 | 0.19 | -0.02 | 0.55 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.86 | -4.80% | 7.47% | 59.3% |
| 2 | -0.51 | 0.76 | -1.78% | 4.16% | 33.0% |
| 5 | -0.19 | 0.72 | -0.69% | 2.99% | 23.7% |
| 10 | -0.01 | 0.68 | -0.03% | 2.26% | 17.9% |
| 20 | -0.01 | 0.49 | -0.03% | 1.68% | 13.3% |
| 40 | -0.12 | 0.25 | -0.49% | 1.27% | 10.0% |
| 60 | -0.20 | 0.11 | -0.86% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | -0.02 | -0.08 | -0.11 | -0.11 | -0.09 | -0.02 | 0.03 | 0.10 | 0.08 | 0.05 | -0.01 | -0.06 | -0.03 | 0.02 | -0.08 | -0.11 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.37 | -2.59 | 2.37 | -2.59 | 1.54 | 0.37 |
| 2013 | 0.30 | 2.50 | -3.01 | 2.50 | -3.01 | 0.44 | -0.99 |
| 2014 | -0.30 | -0.60 | -4.10 | -0.60 | -4.10 | -0.63 | -1.49 |
| 2015 | -0.32 | 0.37 | -2.77 | 0.37 | -2.77 | -0.64 | -1.41 |
| 2016 | -0.66 | -0.80 | -4.04 | -0.80 | -4.04 | 1.02 | 0.07 |
| 2017 | 0.26 | 1.16 | -2.89 | 1.16 | -2.89 | 1.59 | 0.43 |
| 2018 | 0.22 | 1.15 | -2.59 | 1.15 | -2.59 | 0.22 | -0.84 |
| 2019 | -0.62 | -0.58 | -3.91 | -0.58 | -3.91 | 1.90 | 0.92 |
| 2020 | 0.67 | 2.20 | 1.20 | 2.20 | 1.20 | 0.95 | 0.64 |
| 2021 | 0.19 | 0.87 | -0.97 | 0.87 | -0.97 | 1.22 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.92% against 2.93%).
- Against the market: long side 1.58% a year (Sharpe 0.87), short side 1.35% (Sharpe 0.81; positive = its names lagged the market); long share 54%. Raw: long 9.46%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.56% | 0.44 | 0.34 |
| mid | 41% | 1.21% | 0.86 | 0.34 |
| high | 40% | 1.16% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -1.9% | 2285 |
| HOLI@2008-08-01 | HOLI | 0.032% | 1.1% | 2390 |
| BWS@2004-01-02 | CAL | 0.031% | 1.1% | 2517 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.9% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.9% | 2013 |
| BZH@2004-01-02 | BZH | 0.027% | 0.9% | 2307 |
| CWEI@2004-01-02 |  | -0.026% | -0.9% | 1338 |
| CHRS@2014-11-06 | CHRS | 0.026% | 0.9% | 1491 |
| SLCA@2012-02-01 | SLCA | 0.026% | 0.9% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2143% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1574% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00129 | 121.7% | -0.1564% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1486% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1398% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1362% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1250% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00082 | 145.0% | 0.1194% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1116% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1113% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.00 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **8,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
