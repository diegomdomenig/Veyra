# r2_fl34_nt_late_filing_drift

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 41% / -30% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 2.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.65 |
| residual Sharpe after momentum and reversal | 0.72 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.63 |
| rank IC x 100 | -0.41 | 0.20 |
| IC t-stat | -2.21 | 1.44 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.07 |
| Sharpe, gross, best-net half-life | 0.78 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.50 |
| best-net half-life | 0 | 5 |
| style R² | 0.06 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.72** | 0.15 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.78 | 0.72 | 0.15 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | 0.02 | -0.01 | -0.08 | 0.18 | 0.02 | 0.04 | 0.09 | -0.08 | -0.10 | -0.08 | -0.10 | 0.02 | 0.06 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.78 | 1.81% | 0.49% | 3.9% |
| 2 | 0.55 | 0.75 | 1.80% | 0.41% | 3.3% |
| 5 | 0.55 | 0.74 | 1.79% | 0.38% | 3.0% |
| 10 | 0.53 | 0.72 | 1.71% | 0.36% | 2.9% |
| 20 | 0.46 | 0.65 | 1.43% | 0.34% | 2.7% |
| 40 | 0.37 | 0.57 | 1.08% | 0.33% | 2.6% |
| 60 | 0.33 | 0.53 | 0.91% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.43 | -0.43 | -0.41 | -0.39 | -0.38 | -0.38 | -0.37 | -0.38 | -0.37 | -0.36 | -0.35 | -0.35 | -0.35 | -0.34 | -0.33 | -0.34 | -0.36 | -0.37 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.97 | -1.36 | -1.60 | -1.36 | -1.60 | -1.36 | -1.60 |
| 2013 | -0.52 | 1.35 | 1.06 | 1.35 | 1.06 | 1.35 | 1.06 |
| 2014 | -1.14 | 1.77 | 1.52 | 1.77 | 1.52 | 1.77 | 1.52 |
| 2015 | -0.62 | 0.56 | 0.32 | 0.56 | 0.32 | 0.56 | 0.32 |
| 2016 | 0.44 | 0.26 | 0.03 | 0.26 | 0.03 | 0.26 | 0.03 |
| 2017 | -0.20 | 1.93 | 1.68 | 1.93 | 1.68 | 1.93 | 1.68 |
| 2018 | 0.57 | 2.95 | 2.73 | 2.95 | 2.73 | 2.95 | 2.73 |
| 2019 | 0.47 | 0.16 | -0.08 | 0.16 | -0.08 | 0.16 | -0.08 |
| 2020 | -0.13 | 1.21 | 1.00 | 1.21 | 1.00 | 1.21 | 1.00 |
| 2021 | -1.99 | -0.33 | -0.52 | -0.33 | -0.52 | -0.33 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: -111% of the gross P&L (41% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.23% against 2.56%).
- Against the market: long side -0.16% a year (Sharpe -0.10), short side 2.69% (Sharpe 0.75; positive = its names lagged the market); long share -6%. Raw: long 7.71%, short -5.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.39% | 0.59 | 0.45 |
| mid | 12% | 0.31% | 0.15 | 0.32 |
| high | 33% | 0.86% | 0.51 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.428% | -16.7% | 547 |
| NVAX@2004-01-02 | NVAX | -0.303% | -11.9% | 985 |
| CWEI@2004-01-02 |  | -0.239% | -9.3% | 1340 |
| SOLR@2008-07-24 |  | 0.202% | 7.9% | 506 |
| OCN@2004-01-02 | OCN | 0.193% | 7.5% | 1125 |
| IRTC@2016-10-20 | IRTC | -0.181% | -7.1% | 1048 |
| TSLA@2010-06-29 | TSLA | -0.179% | -7.0% | 2517 |
| CSC@2004-01-02 |  | -0.173% | -6.8% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.173% | 6.8% | 525 |
| AEGR@2010-10-22 | AEGR | 0.160% | 6.3% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02615 | 64.9% | -1.6965% | -6.6% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02737 | -36.9% | 1.0101% | 4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01011 | -92.8% | 0.9375% | 3.7% | yes |
| 2019-03-01 | XON@2013-08-08 | XON | -0.02144 | -36.5% | 0.7828% | 3.1% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01532 | 45.2% | -0.6928% | -2.7% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01504 | 45.5% | -0.6838% | -2.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01415 | -48.0% | 0.6791% | 2.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00877 | 76.2% | -0.6679% | -2.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01309 | -49.9% | 0.6535% | 2.6% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01529 | -42.6% | 0.6511% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.35 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **39,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
