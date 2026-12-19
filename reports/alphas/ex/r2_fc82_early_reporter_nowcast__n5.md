# r2_fc82_early_reporter_nowcast__n5

The main with at least 5 reported peers (a more reliable nowcast); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 22% / 2% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.24 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | 0.09 | -0.03 |
| residual Sharpe after momentum and reversal | 0.35 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.30 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.29 | 1.59 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.09 |
| Sharpe, gross, best-net half-life | 0.51 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.33 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.51 | **0.35** | 0.23 | 0.04 | 0.15 |
| unsmoothed (h0) | 0.09 | 0.03 | 0.14 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.20 | 0.08 | -0.10 | 0.12 | 0.32 | -0.07 | 0.35 | -0.01 | -0.34 | -0.29 | -0.26 | -0.26 | 0.38 | 0.33 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.09 | -3.17% | 3.62% | 28.7% |
| 2 | -0.17 | 0.30 | -0.88% | 2.29% | 18.2% |
| 5 | -0.22 | 0.30 | -0.83% | 1.79% | 14.2% |
| 10 | -0.22 | 0.35 | -0.71% | 1.64% | 13.0% |
| 20 | 0.20 | 0.48 | 0.55% | 0.54% | 4.3% |
| 40 | 0.26 | 0.51 | 0.69% | 0.42% | 3.3% |
| 60 | 0.23 | 0.47 | 0.62% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.08 | 0.05 | 0.16 | 0.12 | 0.11 | 0.10 | 0.14 | 0.08 | 0.10 | 0.10 | 0.12 | 0.12 | 0.06 | 0.12 | 0.06 | 0.11 | 0.09 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.20 | 0.89 | 0.70 | -0.01 | 1.20 | 0.89 |
| 2013 | 0.26 | -0.53 | -0.87 | 0.95 | 0.10 | -0.53 | -0.87 |
| 2014 | 0.24 | 1.28 | 0.95 | 0.49 | -0.25 | 1.28 | 0.95 |
| 2015 | -0.11 | 0.17 | -0.05 | 0.20 | -0.47 | 0.17 | -0.05 |
| 2016 | -0.29 | -1.76 | -2.00 | -1.29 | -1.93 | -1.76 | -2.00 |
| 2017 | 0.11 | 2.10 | 1.83 | 1.01 | 0.43 | 2.10 | 1.83 |
| 2018 | 0.39 | 1.99 | 1.70 | 1.06 | 0.48 | 1.99 | 1.70 |
| 2019 | 0.29 | 0.88 | 0.61 | -0.27 | -0.72 | 0.88 | 0.61 |
| 2020 | 0.01 | 0.96 | 0.76 | -1.08 | -1.52 | 0.96 | 0.76 |
| 2021 | -0.06 | -0.39 | -0.59 | 0.28 | -0.48 | -0.39 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.51

- Top 1% of name-days: -5% of the gross P&L (22% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.63% against 1.36%).
- Against the market: long side 1.16% a year (Sharpe 0.52), short side 0.21% (Sharpe 0.11; positive = its names lagged the market); long share 84%. Raw: long 9.02%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.27% | 0.18 | 0.31 |
| mid | 54% | 0.74% | 0.48 | 0.35 |
| high | 26% | 0.35% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.203% | -14.9% | 2282 |
| HOME@2016-08-04 |  | -0.189% | -13.9% | 591 |
| KFY@2004-01-02 | KFY | -0.135% | -9.9% | 2517 |
| SAI@2006-10-13 | LDOS | -0.126% | -9.3% | 2517 |
| PANW@2012-07-20 | PANW | 0.126% | 9.3% | 1873 |
| KMRT@2004-01-02 | SHLD | 0.124% | 9.1% | 1490 |
| PSTG@2015-10-07 | PSTG | 0.120% | 8.8% | 1116 |
| BRCD@2004-01-02 |  | 0.105% | 7.7% | 1407 |
| NTAP@2004-01-02 | NTAP | 0.101% | 7.4% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.100% | 7.4% | 951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00695 | 134.8% | -0.9365% | -6.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01218 | -57.2% | -0.6963% | -5.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00694 | 92.7% | -0.6431% | -4.7% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.01211 | 46.3% | 0.5605% | 4.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00682 | 76.3% | -0.5210% | -3.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00448 | 114.4% | 0.5118% | 3.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00886 | -50.7% | -0.4494% | -3.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00660 | 67.9% | -0.4482% | -3.3% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.01576 | 26.8% | 0.4222% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00238 | 168.1% | -0.4002% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 40% of the gross P&L (25% of the absolute contributions); top 10 names: -255%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.84% against 0.58%).
- Against the market: long side 0.90% a year (Sharpe 0.17), short side -0.33% (Sharpe -0.07; positive = its names lagged the market); long share 158%. Raw: long 5.26%, short -4.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.35% | 0.09 | 0.17 |
| mid | -171% | -1.00% | -0.26 | 0.18 |
| high | 211% | 1.23% | 0.36 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -1.222% | -209.5% | 169 |
| DSW@2005-06-29 | DBI | -0.622% | -106.5% | 24 |
| CIEN@2004-01-02 | CIEN | 0.591% | 101.4% | 1019 |
| RH@2012-11-02 | RH | 0.445% | 76.2% | 526 |
| SIG@2004-11-16 | SIG | 0.437% | 74.9% | 736 |
| KFY@2004-01-02 | KFY | -0.396% | -67.8% | 962 |
| SFIX@2017-11-17 | SFIX | -0.357% | -61.1% | 218 |
| METH@2004-01-09 | MEI | -0.332% | -56.9% | 799 |
| ANF@2004-01-02 | ANF | -0.323% | -55.4% | 210 |
| NTAP@2004-01-02 | NTAP | 0.291% | 49.9% | 663 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.07866 | -57.2% | -4.4968% | -77.2% |  |
| 2020-03-16 | RH@2012-11-02 | RH | -0.13914 | -23.7% | 3.2908% | 56.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.04820 | 60.2% | -2.9023% | -49.8% |  |
| 2020-03-13 | CTRN@2005-05-18 | CTRN | 0.08667 | 29.3% | 2.5412% | 43.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.06224 | -39.9% | -2.4835% | -42.6% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.09233 | 26.8% | 2.4730% | 42.4% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.05080 | 44.8% | 2.2736% | 39.0% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.09487 | -23.4% | -2.2246% | -38.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03528 | 62.1% | 2.1909% | 37.6% |  |
| 2020-03-17 | HOME@2016-08-04 | HOME | 0.11227 | -18.9% | -2.1250% | -36.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **89,889**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
