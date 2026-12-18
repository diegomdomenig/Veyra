# r2_fs90_fourteen_week_quarter__ann_e2

Anniversary leg alone, entry 2 sessions before the expected release (the release reaction without the drift into it).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.46 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.49 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 56% / 34% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0141 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 3.01% |
| daily turnover | 10.4% |
| cost-model cost a year | 10.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 3.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.55 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.55 |
| residual Sharpe after momentum and reversal | 0.46 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.64 |
| rank IC x 100 | -0.08 | 0.11 |
| IC t-stat | -0.22 | 0.45 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.75 |
| Sharpe, gross, best-net half-life | 0.45 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.40 |
| best-net half-life | 5 | 0 |
| style R² | 0.01 | 0.00 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.45 | **0.46** | 0.02 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.47 | 0.00 | -0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.01 | 0.03 | -0.02 | -0.01 | 0.02 | 0.08 | 0.01 | 0.00 | 0.02 | 0.01 | -0.02 | 0.03 | -0.02 | 0.01 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.45 | 2.94% | 2.27% | 18.1% |
| 2 | 0.19 | 0.36 | 2.05% | 1.65% | 13.1% |
| 5 | 0.30 | 0.45 | 3.01% | 1.31% | 10.4% |
| 10 | 0.30 | 0.45 | 2.36% | 1.03% | 8.2% |
| 20 | 0.14 | 0.27 | 0.95% | 0.68% | 5.4% |
| 40 | -0.03 | 0.13 | -0.13% | 0.45% | 3.6% |
| 60 | -0.25 | -0.09 | -0.97% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.48 | 0.02 | 0.19 | -0.22 | 0.18 | -0.05 | 0.16 | 0.30 | 0.10 | -0.11 | -0.65 | -0.25 | -0.07 | -0.23 | -0.57 | -0.53 | -0.49 | -0.47 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | 0.64 | 0.46 | 1.76 | 1.53 | 0.82 | 0.65 |
| 2013 | 1.34 | 2.30 | 2.16 | 1.92 | 1.71 | 1.88 | 1.70 |
| 2014 | -2.10 | -1.17 | -1.28 | -0.77 | -0.89 | -1.07 | -1.14 |
| 2015 | 0.47 | 1.54 | 1.37 | 0.61 | 0.43 | 1.68 | 1.50 |
| 2016 | 1.84 | 0.58 | 0.33 | 0.35 | 0.13 | -0.02 | -0.21 |
| 2017 | -1.25 | 1.49 | 1.32 | 0.64 | 0.40 | 1.55 | 1.35 |
| 2018 | -0.20 | -0.50 | -0.62 | -0.02 | -0.27 | -0.39 | -0.54 |
| 2019 | 0.25 | -0.44 | -0.64 | -0.68 | -0.93 | -0.71 | -0.90 |
| 2020 | 2.35 | -0.27 | -0.37 | 1.36 | 1.21 | 1.19 | 1.08 |
| 2021 | -0.62 | 0.59 | 0.40 | 0.59 | 0.26 | 0.93 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.45

- Top 1% of name-days: 30% of the gross P&L (56% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 3.72% against 3.58%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side 3.48% (Sharpe 0.43; positive = its names lagged the market); long share 2%. Raw: long 5.63%, short -2.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.83% | -0.16 | 0.23 |
| mid | 45% | 1.62% | 0.32 | 0.24 |
| high | 78% | 2.80% | 0.56 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LIZ@2004-01-02 |  | 0.857% | 23.9% | 1107 |
| IRF@2004-01-02 |  | -0.833% | -23.3% | 572 |
| RI@2004-01-02 | RT | 0.756% | 21.1% | 839 |
| CPAA@2016-09-15 | SMPL | -0.695% | -19.4% | 591 |
| MNK@2013-07-01 | MNK | 0.648% | 18.1% | 962 |
| NCLH@2013-01-18 | NCLH | -0.600% | -16.8% | 1513 |
| CREE@2004-01-02 | WOLF | 0.595% | 16.6% | 1898 |
| MELI@2007-08-10 | MELI | 0.517% | 14.4% | 1898 |
| WSM@2004-01-02 | WSM | -0.510% | -14.2% | 1898 |
| FSLR@2006-11-17 | FSLR | 0.467% | 13.0% | 1898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.16797 | 47.2% | -7.9307% | -22.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.17258 | -35.5% | 6.1271% | 17.1% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.33000 | -13.7% | 4.5066% | 12.6% |  |
| 2012-01-18 | LLTC@2004-01-02 | LLTC | -0.32292 | 11.6% | -3.7297% | -10.4% |  |
| 2018-11-07 | WFII@2004-01-02 | KTOS | -0.25416 | 13.5% | -3.4299% | -9.6% |  |
| 2015-05-07 | LIZ@2004-01-02 | KATE | -0.31457 | -10.4% | 3.2848% | 9.2% |  |
| 2020-02-04 | CREE@2004-01-02 | CREE | -0.38426 | 7.9% | -3.0533% | -8.5% |  |
| 2020-09-29 | UNFI@2004-01-02 | UNFI | -0.21092 | -14.2% | 2.9911% | 8.4% |  |
| 2012-08-10 | ELX@2004-01-02 | ELX | -0.33197 | -8.9% | 2.9456% | 8.2% |  |
| 2020-01-30 | CREE@2004-01-02 | CREE | -0.38835 | -7.6% | 2.9343% | 8.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 97% of the gross P&L (67% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 5.93% against 5.28%).
- Against the market: long side 0.95% a year (Sharpe 0.39), short side 4.28% (Sharpe 0.35; positive = its names lagged the market); long share 18%. Raw: long 1.09%, short 4.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.27% | 0.03 | 0.09 |
| mid | 67% | 3.52% | 0.49 | 0.09 |
| high | 28% | 1.49% | 0.25 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 |  | -1.904% | -36.0% | 216 |
| NTAP@2004-01-02 | NTAP | -0.924% | -17.5% | 710 |
| VSI@2009-10-28 | VSI | 0.905% | 17.1% | 459 |
| LZB@2004-01-02 | LZB | -0.779% | -14.7% | 710 |
| DAKT@2004-01-02 | DAKT | 0.743% | 14.1% | 485 |
| WFII@2004-01-02 | KTOS | -0.648% | -12.3% | 345 |
| LRCX@2004-01-02 | LRCX | -0.606% | -11.5% | 710 |
| FRGIV@2012-04-26 | FRGI | 0.543% | 10.3% | 501 |
| RI@2004-01-02 | RT | 0.541% | 10.2% | 300 |
| MNK@2013-07-01 | MNK | 0.531% | 10.0% | 385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -33.7% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | -0.41235 | 22.1% | -9.1284% | -17.3% |  |
| 2013-02-26 | VSI@2009-10-28 | VSI | -0.46165 | -18.6% | 8.6021% | 16.3% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | -0.34446 | 24.8% | -8.5385% | -16.2% |  |
| 2016-08-18 | NTAP@2004-01-02 | NTAP | -0.40312 | 17.4% | -7.0284% | -13.3% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | -0.29371 | -20.3% | 5.9540% | 11.3% |  |
| 2016-03-02 | DAR@2004-01-02 | DAR | -0.20090 | 25.9% | -5.2093% | -9.9% |  |
| 2014-04-15 | PBY@2004-01-02 | PBY | -0.32935 | -14.7% | 4.8426% | 9.2% |  |
| 2018-11-07 | WFII@2004-01-02 | KTOS | -0.34109 | 13.5% | -4.6031% | -8.7% |  |
| 2013-07-25 | RI@2004-01-02 | RT | -0.33010 | -13.7% | 4.5080% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.04 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **62,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
