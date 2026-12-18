# r2_fl34_nt_late_filing_drift__small

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; the less liquid half only (63-session dollar-volume rank through t-1; others neutral); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -161% / 36% / -27% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -2.11 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 5.1% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 2.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.48 |
| residual Sharpe after momentum and reversal | 0.53 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.44 |
| rank IC x 100 | -0.31 | -0.20 |
| IC t-stat | -2.11 | -1.38 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.56 |
| Sharpe, gross, best-net half-life | 0.56 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.53** | 0.07 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.53 | 0.07 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.02 | -0.01 | 0.03 | -0.07 | 0.08 | 0.02 | -0.01 | 0.02 | -0.02 | -0.03 | -0.01 | -0.05 | -0.01 | 0.02 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.56 | 1.26% | 0.65% | 5.1% |
| 2 | 0.32 | 0.51 | 1.23% | 0.50% | 4.0% |
| 5 | 0.31 | 0.49 | 1.17% | 0.45% | 3.5% |
| 10 | 0.27 | 0.44 | 1.01% | 0.41% | 3.3% |
| 20 | 0.16 | 0.33 | 0.57% | 0.38% | 3.0% |
| 40 | 0.01 | 0.19 | 0.04% | 0.35% | 2.8% |
| 60 | -0.07 | 0.11 | -0.24% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.30 | -0.29 | -0.27 | -0.27 | -0.27 | -0.26 | -0.27 | -0.28 | -0.26 | -0.27 | -0.27 | -0.28 | -0.27 | -0.28 | -0.29 | -0.30 | -0.30 | -0.30 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | -2.42 | -2.63 | -2.42 | -2.63 | -2.42 | -2.63 |
| 2013 | -0.10 | 2.65 | 2.37 | 2.65 | 2.37 | 2.65 | 2.37 |
| 2014 | -0.99 | 0.78 | 0.50 | 0.78 | 0.50 | 0.78 | 0.50 |
| 2015 | -0.35 | 0.30 | 0.04 | 0.30 | 0.04 | 0.30 | 0.04 |
| 2016 | 0.38 | 0.15 | -0.11 | 0.15 | -0.11 | 0.15 | -0.11 |
| 2017 | -0.50 | 1.75 | 1.49 | 1.75 | 1.49 | 1.75 | 1.49 |
| 2018 | 0.39 | 2.22 | 2.00 | 2.22 | 2.00 | 2.22 | 2.00 |
| 2019 | -0.04 | -0.05 | -0.27 | -0.05 | -0.27 | -0.05 | -0.27 |
| 2020 | -0.45 | 0.77 | 0.57 | 0.77 | 0.57 | 0.77 | 0.57 |
| 2021 | -0.80 | 0.14 | -0.07 | 0.14 | -0.07 | 0.14 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -161% of the gross P&L (36% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.85% against 2.16%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 2.12% (Sharpe 0.50; positive = its names lagged the market); long share -0%. Raw: long 7.88%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 2.13% | 0.62 | 0.71 |
| mid | 2% | 0.03% | 0.01 | 0.29 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.348% | -16.1% | 176 |
| CWEI@2004-01-02 | CWEI | -0.294% | -13.6% | 1187 |
| PUMP@2017-03-17 | PUMP | 0.257% | 11.9% | 457 |
| AEGR@2010-10-22 | AEGR | 0.238% | 11.0% | 385 |
| ZAGG@2009-11-10 | ZAGG | -0.233% | -10.8% | 1085 |
| ESI@2004-01-02 | ESI | 0.223% | 10.3% | 497 |
| SUPN@2012-05-01 | SUPN | -0.218% | -10.1% | 1482 |
| CRS@2004-01-02 | CRS | -0.209% | -9.7% | 2142 |
| XON@2013-08-08 |  | 0.205% | 9.5% | 797 |
| UCTT@2004-03-25 | UCTT | -0.199% | -9.2% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02260 | 45.2% | -1.0220% | -4.7% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02314 | -42.6% | 0.9857% | 4.6% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.02404 | 40.2% | -0.9677% | -4.5% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.02475 | -36.5% | 0.9035% | 4.2% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | -0.01982 | -44.3% | 0.8783% | 4.1% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.02297 | -37.5% | 0.8609% | 4.0% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01697 | -49.9% | 0.8475% | 3.9% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01740 | 47.2% | -0.8217% | -3.8% |  |
| 2019-04-30 | PI@2016-07-21 | PI | -0.02308 | 34.9% | -0.8050% | -3.7% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01275 | -62.3% | 0.7949% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.11 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **39,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
