# r2_fq90_profit_threshold_cross__n2_up_small

Net-income up-events, streak 2, outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 612% / 30% / 109% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.32 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | 0.28 |
| residual Sharpe after momentum and reversal | 0.09 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.37 |
| rank IC x 100 | 0.36 | 0.47 |
| IC t-stat | 2.13 | 2.74 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.82 |
| Sharpe, gross, best-net half-life | 0.20 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.20 | **0.09** | 0.13 | 0.05 | 0.04 |
| unsmoothed (h0) | 0.17 | 0.09 | 0.15 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.08 | 0.05 | -0.01 | 0.07 | 0.16 | -0.04 | -0.01 | 0.09 | -0.06 | 0.02 | 0.13 | 0.09 | 0.10 | 0.11 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.17 | -0.61% | 1.00% | 7.9% |
| 2 | -0.10 | 0.13 | -0.38% | 0.63% | 5.0% |
| 5 | -0.12 | 0.10 | -0.43% | 0.54% | 4.3% |
| 10 | -0.08 | 0.12 | -0.29% | 0.47% | 3.7% |
| 20 | -0.03 | 0.17 | -0.09% | 0.43% | 3.4% |
| 40 | 0.00 | 0.20 | 0.00% | 0.39% | 3.1% |
| 60 | -0.04 | 0.17 | -0.11% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.38 | 0.39 | 0.40 | 0.40 | 0.41 | 0.42 | 0.48 | 0.48 | 0.48 | 0.45 | 0.53 | 0.49 | 0.43 | 0.43 | 0.44 | 0.41 | 0.47 | 0.52 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.78 | 0.59 | 1.21 | 0.89 | 0.78 | 0.59 |
| 2013 | 0.04 | -0.38 | -0.61 | -0.79 | -1.13 | -0.38 | -0.61 |
| 2014 | 1.29 | 1.14 | 0.92 | 0.47 | 0.12 | 1.14 | 0.92 |
| 2015 | 0.62 | 0.86 | 0.67 | 0.52 | 0.21 | 0.86 | 0.67 |
| 2016 | -0.33 | 0.06 | -0.15 | 1.05 | 0.58 | 0.06 | -0.15 |
| 2017 | 0.13 | -0.19 | -0.39 | 0.75 | 0.41 | -0.19 | -0.39 |
| 2018 | -0.24 | -0.07 | -0.29 | 0.57 | 0.28 | -0.07 | -0.29 |
| 2019 | 0.48 | -1.66 | -1.88 | -1.72 | -2.15 | -1.66 | -1.88 |
| 2020 | 0.29 | 0.14 | -0.04 | -1.14 | -1.44 | 0.14 | -0.04 |
| 2021 | 0.99 | 1.25 | 1.04 | 1.88 | 1.54 | 1.25 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.20

- Top 1% of name-days: 612% of the gross P&L (30% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.82% against 0.63%).
- Against the market: long side 0.94% a year (Sharpe 0.25), short side -0.28% (Sharpe -0.11; positive = its names lagged the market); long share 142%. Raw: long 8.40%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.10% | -0.04 | 0.59 |
| mid | 143% | 0.91% | 0.42 | 0.33 |
| high | -27% | -0.17% | -0.22 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.216% | 34.2% | 2056 |
| SIG@2004-11-16 | SIG | 0.212% | 33.4% | 973 |
| CENX@2004-01-02 | CENX | -0.195% | -30.8% | 1883 |
| WLL@2004-01-02 | WLL | -0.183% | -29.0% | 1083 |
| FLGT@2016-09-29 | FLGT | 0.170% | 26.9% | 442 |
| UCTT@2004-03-25 | UCTT | 0.169% | 26.7% | 1196 |
| OSTK@2004-01-02 | OSTK | 0.160% | 25.2% | 2092 |
| CRC@2014-12-01 | CRC | -0.156% | -24.7% | 943 |
| MAXR@2017-10-10 | MAXR | 0.152% | 24.1% | 756 |
| SPWRA@2008-09-30 | SPWR | 0.147% | 23.3% | 2242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01189 | 85.2% | 1.0128% | 16.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.01302 | 60.6% | 0.7892% | 12.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.01137 | 68.6% | 0.7799% | 12.3% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.01792 | -40.9% | -0.7331% | -11.6% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.02239 | -31.3% | -0.7014% | -11.1% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.01326 | 47.2% | 0.6259% | 9.9% |  |
| 2015-08-04 | TREE@2008-08-21 | TREE | 0.01465 | 42.3% | 0.6191% | 9.8% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01555 | 39.4% | 0.6129% | 9.7% |  |
| 2016-08-03 | RUBI@2014-04-02 | RUBI | 0.01808 | -32.7% | -0.5911% | -9.3% |  |
| 2020-03-20 | SGMS@2004-01-02 | SGMS | 0.01422 | 40.8% | 0.5799% | 9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 717% of the gross P&L (33% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.94% against 0.62%).
- Against the market: long side 1.54% a year (Sharpe 0.36), short side -0.92% (Sharpe -0.33; positive = its names lagged the market); long share 248%. Raw: long 7.91%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.28% | -0.10 | 0.56 |
| mid | 137% | 0.85% | 0.33 | 0.31 |
| high | 8% | 0.05% | 0.05 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.243% | 39.2% | 1961 |
| FLGT@2016-09-29 | FLGT | 0.219% | 35.3% | 437 |
| FBST@2004-01-02 | EFOI | -0.217% | -35.1% | 158 |
| SSP@2004-01-02 | SSP | 0.205% | 33.1% | 1964 |
| ACOR@2006-02-10 | ACOR | -0.187% | -30.3% | 1754 |
| CRC@2014-12-01 | CRC | -0.170% | -27.4% | 896 |
| LORL@2005-12-08 | LORL | 0.160% | 25.9% | 2020 |
| CENX@2004-01-02 | CENX | -0.158% | -25.5% | 1766 |
| WLL@2004-01-02 | WLL | -0.155% | -25.0% | 682 |
| MW@2004-01-02 | TLRD | -0.154% | -24.8% | 1610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.02403 | -40.9% | -0.9832% | -15.9% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.01859 | -43.4% | -0.8067% | -13.1% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | 0.01918 | 42.0% | 0.8055% | 13.0% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.01619 | 47.2% | 0.7643% | 12.4% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.02391 | -31.3% | -0.7491% | -12.1% |  |
| 2019-11-07 | LTRPA@2014-08-28 | LTRPA | 0.02577 | -28.7% | -0.7408% | -12.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.01529 | 46.8% | 0.7162% | 11.6% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | 0.01338 | -48.9% | -0.6545% | -10.6% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | 0.02045 | 31.8% | 0.6513% | 10.5% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | 0.01826 | -35.6% | -0.6502% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.36 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **91,653**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
