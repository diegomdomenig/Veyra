# r2_fs42_bb_price_anchor__band15

Leg: 1 where the close of t-1 is within 15% of the anchor, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.46 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 8.5% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -0.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.33 | 0.15 |
| residual Sharpe after momentum and reversal | 0.76 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.27 |
| rank IC x 100 | 0.17 | 0.28 |
| IC t-stat | 1.12 | 1.75 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.48 |
| Sharpe, gross, best-net half-life | 0.46 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.10 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.46 | **0.76** | -0.14 | -0.16 | 0.10 |
| unsmoothed (h0) | 0.33 | 0.60 | -0.12 | -0.15 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.10 | -0.08 | 0.03 | 0.01 | -0.10 | -0.22 | 0.25 | -0.11 | -0.07 | 0.09 | 0.02 | 0.02 | 0.04 | -0.08 | 0.14 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.33 | -2.43% | 3.05% | 24.2% |
| 2 | -0.24 | 0.42 | -0.65% | 1.53% | 12.1% |
| 5 | -0.03 | 0.46 | -0.09% | 1.07% | 8.5% |
| 10 | -0.15 | 0.26 | -0.39% | 0.82% | 6.5% |
| 20 | -0.30 | 0.08 | -0.75% | 0.69% | 5.5% |
| 40 | -0.29 | 0.05 | -0.68% | 0.54% | 4.3% |
| 60 | -0.33 | 0.00 | -0.75% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.13 | 0.12 | 0.02 | 0.13 | 0.05 | 0.02 | 0.01 | 0.13 | 0.12 | 0.13 | 0.09 | 0.17 | 0.13 | -0.04 | -0.03 | 0.13 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.06 | 2.07 | 1.48 | 2.30 | 0.84 | 2.07 | 1.48 |
| 2013 | 0.15 | 0.50 | -0.10 | 0.98 | -0.47 | 0.50 | -0.10 |
| 2014 | -0.01 | 0.53 | -0.13 | 0.04 | -1.57 | 0.53 | -0.13 |
| 2015 | 0.07 | 0.61 | 0.09 | 0.44 | -0.93 | 0.61 | 0.09 |
| 2016 | -0.14 | 0.09 | -0.57 | -0.47 | -2.00 | 0.09 | -0.57 |
| 2017 | -0.59 | 1.07 | 0.49 | 0.26 | -1.06 | 1.07 | 0.49 |
| 2018 | 0.08 | -0.41 | -0.94 | -1.11 | -2.49 | -0.41 | -0.94 |
| 2019 | -0.07 | -0.18 | -0.75 | -0.03 | -1.50 | -0.18 | -0.75 |
| 2020 | 0.37 | 0.14 | -0.20 | 0.25 | -0.63 | 0.14 | -0.20 |
| 2021 | 0.78 | 0.69 | 0.32 | 0.79 | -0.23 | 0.69 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.46

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.22% against 1.23%).
- Against the market: long side 1.50% a year (Sharpe 0.55), short side -0.27% (Sharpe -0.11; positive = its names lagged the market); long share 122%. Raw: long 9.38%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.59% | 0.45 | 0.22 |
| mid | 36% | 0.44% | 0.27 | 0.31 |
| high | 16% | 0.20% | 0.10 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.167% | 13.5% | 720 |
| UEIC@2004-01-02 | UEIC | -0.134% | -10.9% | 2105 |
| NTAP@2004-01-02 | NTAP | -0.127% | -10.3% | 2283 |
| MYGN@2004-01-02 | MYGN | 0.120% | 9.7% | 1055 |
| ASIXw@2016-09-15 | ASIX | -0.119% | -9.7% | 501 |
| CAT@2004-01-02 | CAT | -0.109% | -8.8% | 1245 |
| NLNK@2011-11-11 | NLNK | 0.104% | 8.4% | 291 |
| FII@2004-01-02 | FHI | 0.100% | 8.1% | 1088 |
| AAWW@2006-05-31 | AAWW | 0.100% | 8.1% | 1754 |
| FLEX@2004-01-02 | FLEX | 0.098% | 8.0% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01137 | 50.4% | 0.5736% | 4.7% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01135 | 46.9% | -0.5319% | -4.3% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.01869 | 25.5% | 0.4771% | 3.9% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01285 | 29.2% | 0.3751% | 3.0% |  |
| 2020-11-09 | WAL@2005-06-30 | WAL | -0.01542 | 23.6% | -0.3645% | -3.0% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.00876 | 41.1% | 0.3602% | 2.9% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | -0.01499 | 23.2% | -0.3485% | -2.8% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | 0.01029 | 32.3% | 0.3326% | 2.7% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00425 | 76.6% | -0.3259% | -2.6% |  |
| 2020-03-17 | PBCT@2007-05-14 | PBCT | 0.01770 | 18.3% | 0.3233% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.84% against 0.87%).
- Against the market: long side 1.11% a year (Sharpe 0.38), short side -0.24% (Sharpe -0.09; positive = its names lagged the market); long share 127%. Raw: long 8.99%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.46% | 0.33 | 0.22 |
| mid | -20% | -0.17% | -0.11 | 0.31 |
| high | 67% | 0.59% | 0.30 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTAP@2004-01-02 | NTAP | -0.187% | -21.4% | 2164 |
| UEIC@2004-01-02 | UEIC | -0.166% | -19.0% | 2004 |
| WDR@2004-01-02 |  | 0.161% | 18.5% | 2227 |
| KLIC@2004-01-02 | KLIC | 0.127% | 14.6% | 1248 |
| MYGN@2004-01-02 | MYGN | 0.124% | 14.3% | 1018 |
| ORCL@2004-01-02 | ORCL | 0.121% | 13.9% | 2517 |
| QDEL@2004-01-02 | QDEL | 0.114% | 13.0% | 670 |
| ASIXw@2016-09-15 | ASIX | -0.112% | -12.9% | 451 |
| EBAY@2004-01-02 | EBAY | 0.112% | 12.8% | 1365 |
| CAT@2004-01-02 | CAT | -0.107% | -12.3% | 1183 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01559 | 50.4% | 0.7864% | 9.0% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.01241 | 51.9% | -0.6436% | -7.4% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02190 | -24.3% | -0.5331% | -6.1% |  |
| 2020-03-24 | SWKS@2004-01-02 | SWKS | 0.03008 | 16.5% | 0.4952% | 5.7% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.01896 | 25.5% | 0.4839% | 5.6% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01030 | 46.9% | -0.4829% | -5.5% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | -0.01347 | 35.8% | -0.4822% | -5.5% |  |
| 2017-02-09 | VSTO@2015-02-10 | VSTO | -0.02265 | -18.6% | 0.4214% | 4.8% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00758 | 54.8% | 0.4151% | 4.8% |  |
| 2014-02-19 | SIG@2004-11-16 | SIG | -0.02216 | 18.1% | -0.4021% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.01 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **56,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
