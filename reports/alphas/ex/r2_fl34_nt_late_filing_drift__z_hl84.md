# r2_fl34_nt_late_filing_drift__z_hl84

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; z transform; half-life 84 sessions, kernel cut at 420.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -218% / 37% / -53% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 1.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.49 |
| residual Sharpe after momentum and reversal | 0.52 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.46 |
| rank IC x 100 | -0.31 | 0.32 |
| IC t-stat | -1.77 | 2.51 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.57 |
| Sharpe, gross, best-net half-life | 0.58 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.52** | 0.14 | 0.00 | 0.05 |
| unsmoothed (h0) | 0.59 | 0.52 | 0.14 | 0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | -0.01 | 0.02 | 0.00 | -0.06 | 0.20 | 0.01 | 0.07 | 0.07 | -0.11 | -0.12 | -0.08 | -0.13 | 0.04 | 0.07 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.59 | 1.03% | 0.41% | 3.3% |
| 2 | 0.37 | 0.59 | 1.06% | 0.36% | 2.9% |
| 5 | 0.38 | 0.58 | 1.06% | 0.34% | 2.7% |
| 10 | 0.38 | 0.58 | 1.06% | 0.33% | 2.6% |
| 20 | 0.35 | 0.56 | 0.98% | 0.32% | 2.5% |
| 40 | 0.31 | 0.52 | 0.82% | 0.31% | 2.5% |
| 60 | 0.28 | 0.49 | 0.73% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.31 | -0.30 | -0.29 | -0.28 | -0.27 | -0.27 | -0.27 | -0.27 | -0.26 | -0.26 | -0.26 | -0.26 | -0.25 | -0.23 | -0.23 | -0.24 | -0.24 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -1.48 | -1.72 | -1.48 | -1.72 | -1.37 | -1.57 |
| 2013 | -0.37 | 1.44 | 1.15 | 1.44 | 1.15 | 1.36 | 1.11 |
| 2014 | -0.93 | 1.54 | 1.28 | 1.54 | 1.28 | 1.46 | 1.24 |
| 2015 | -0.40 | 0.45 | 0.22 | 0.45 | 0.22 | 0.57 | 0.37 |
| 2016 | 0.43 | 0.04 | -0.20 | 0.04 | -0.20 | 0.16 | -0.06 |
| 2017 | -0.01 | 1.90 | 1.66 | 1.90 | 1.66 | 1.82 | 1.60 |
| 2018 | 0.39 | 2.50 | 2.27 | 2.50 | 2.27 | 2.33 | 2.12 |
| 2019 | 0.31 | -0.58 | -0.83 | -0.58 | -0.83 | -0.72 | -0.93 |
| 2020 | 0.00 | 0.76 | 0.56 | 0.76 | 0.56 | 0.84 | 0.65 |
| 2021 | -1.62 | -0.00 | -0.20 | -0.00 | -0.20 | -0.03 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -218% of the gross P&L (37% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.41% against 1.70%).
- Against the market: long side 0.08% a year (Sharpe 0.05), short side 1.60% (Sharpe 0.50; positive = its names lagged the market); long share 5%. Raw: long 7.95%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.97% | 0.46 | 0.45 |
| mid | -9% | -0.16% | -0.09 | 0.32 |
| high | 52% | 0.89% | 0.64 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.272% | -16.1% | 547 |
| CWEI@2004-01-02 |  | -0.216% | -12.8% | 1340 |
| NVAX@2004-01-02 | NVAX | -0.203% | -12.0% | 985 |
| TSLA@2010-06-29 | TSLA | -0.187% | -11.0% | 2517 |
| OCN@2004-01-02 | OCN | 0.172% | 10.1% | 1125 |
| FLR@2004-01-02 | FLR | -0.170% | -10.0% | 2517 |
| CSC@2004-01-02 |  | -0.154% | -9.0% | 1340 |
| WCC@2004-01-02 | WCC | -0.152% | -9.0% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.147% | 8.7% | 817 |
| XON@2013-08-08 |  | 0.139% | 8.2% | 1343 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01613 | 64.9% | -1.0462% | -6.2% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01695 | -36.9% | 0.6257% | 3.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00812 | 76.2% | -0.6186% | -3.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00630 | -92.8% | 0.5847% | 3.4% | yes |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01255 | 45.2% | -0.5675% | -3.3% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00989 | -57.2% | 0.5660% | 3.3% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01132 | -49.9% | 0.5653% | 3.3% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01165 | 45.5% | -0.5295% | -3.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01100 | -48.0% | 0.5282% | 3.1% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01214 | -42.6% | 0.5169% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.31 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **40,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
