# r2_fl34_nt_late_filing_drift__vol

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; risk-equalised sizing (scale vol); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -206% / 40% / -50% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 2.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.61 |
| residual Sharpe after momentum and reversal | 0.74 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.61 |
| rank IC x 100 | -0.41 | 0.20 |
| IC t-stat | -2.21 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.78 | 1.96 |
| Sharpe, gross, best-net half-life | 0.82 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.41 |
| best-net half-life | 0 | 5 |
| style R² | 0.06 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.74** | 0.12 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.82 | 0.74 | 0.12 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.06 | 0.01 | -0.01 | -0.10 | 0.17 | -0.02 | 0.03 | 0.09 | -0.06 | -0.10 | -0.06 | -0.09 | 0.01 | 0.06 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.82 | 1.38% | 0.54% | 4.3% |
| 2 | 0.52 | 0.79 | 1.36% | 0.47% | 3.8% |
| 5 | 0.51 | 0.78 | 1.34% | 0.45% | 3.6% |
| 10 | 0.48 | 0.74 | 1.24% | 0.43% | 3.4% |
| 20 | 0.37 | 0.63 | 0.91% | 0.41% | 3.2% |
| 40 | 0.20 | 0.48 | 0.48% | 0.39% | 3.1% |
| 60 | 0.12 | 0.39 | 0.26% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.43 | -0.41 | -0.39 | -0.38 | -0.38 | -0.37 | -0.38 | -0.37 | -0.36 | -0.35 | -0.35 | -0.35 | -0.34 | -0.33 | -0.34 | -0.36 | -0.37 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.97 | -1.38 | -1.66 | -1.38 | -1.66 | -1.38 | -1.66 |
| 2013 | -0.52 | 2.04 | 1.65 | 2.04 | 1.65 | 2.04 | 1.65 |
| 2014 | -1.14 | 1.83 | 1.49 | 1.83 | 1.49 | 1.83 | 1.49 |
| 2015 | -0.62 | 0.36 | 0.01 | 0.36 | 0.01 | 0.36 | 0.01 |
| 2016 | 0.44 | 0.77 | 0.48 | 0.77 | 0.48 | 0.77 | 0.48 |
| 2017 | -0.20 | 1.76 | 1.41 | 1.76 | 1.41 | 1.76 | 1.41 |
| 2018 | 0.57 | 2.75 | 2.45 | 2.75 | 2.45 | 2.75 | 2.45 |
| 2019 | 0.47 | 0.15 | -0.14 | 0.15 | -0.14 | 0.15 | -0.14 |
| 2020 | -0.13 | 1.36 | 1.10 | 1.36 | 1.10 | 1.36 | 1.10 |
| 2021 | -1.99 | -0.40 | -0.65 | -0.40 | -0.65 | -0.40 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -206% of the gross P&L (40% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.01% against 2.16%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 2.00% (Sharpe 0.74; positive = its names lagged the market); long share 7%. Raw: long 8.02%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.90% | 0.45 | 0.45 |
| mid | 26% | 0.56% | 0.32 | 0.31 |
| high | 32% | 0.70% | 0.59 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.214% | -9.9% | 547 |
| CSC@2004-01-02 |  | -0.204% | -9.4% | 1340 |
| IRTC@2016-10-20 | IRTC | -0.161% | -7.5% | 1048 |
| NVAX@2004-01-02 | NVAX | -0.161% | -7.5% | 985 |
| JDAS@2004-01-02 |  | -0.153% | -7.1% | 251 |
| TERP@2014-07-18 |  | -0.150% | -6.9% | 1281 |
| WCC@2004-01-02 | WCC | -0.142% | -6.6% | 2517 |
| GVA@2004-01-02 | GVA | -0.141% | -6.5% | 2517 |
| DXC@2017-04-03 | DXC | 0.128% | 5.9% | 946 |
| OCN@2004-01-02 | OCN | 0.125% | 5.8% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-06 | RAH@2004-01-02 | RAH | -0.06129 | -15.3% | 0.9405% | 4.4% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02056 | -42.6% | 0.8755% | 4.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01281 | 64.9% | -0.8307% | -3.8% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.01756 | 42.1% | -0.7388% | -3.4% |  |
| 2021-01-25 | TR@2004-01-02 | TR | -0.04412 | 15.7% | -0.6909% | -3.2% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01430 | 45.5% | -0.6499% | -3.0% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | -0.02429 | 26.4% | -0.6422% | -3.0% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.01811 | -35.0% | 0.6342% | 2.9% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.01597 | -32.6% | 0.5209% | 2.4% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01137 | 45.2% | -0.5139% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.35 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **40,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
