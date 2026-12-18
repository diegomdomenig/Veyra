# r2_ow23_forced_vs_chosen_selling__mf_cnt

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, number of forced minus chosen sellers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.59 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.56 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.29 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.13 |
| residual Sharpe after momentum and reversal | 0.59 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.25 |
| rank IC x 100 | 0.11 | -0.06 |
| IC t-stat | 1.98 | -0.90 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.42 |
| Sharpe, gross, best-net half-life | 0.50 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.56 | **0.59** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.46 | 0.49 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.18 | 0.08 | -0.08 | 0.07 | -0.09 | 0.04 | -0.11 | 0.05 | 0.10 | 0.02 | 0.10 | 0.08 | -0.08 | 0.07 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.46 | -0.69% | 0.98% | 7.8% |
| 2 | -0.22 | 0.55 | -0.26% | 0.66% | 5.2% |
| 5 | -0.10 | 0.56 | -0.12% | 0.54% | 4.3% |
| 10 | -0.08 | 0.52 | -0.10% | 0.47% | 3.7% |
| 20 | -0.09 | 0.46 | -0.10% | 0.40% | 3.2% |
| 40 | -0.05 | 0.45 | -0.06% | 0.34% | 2.7% |
| 60 | 0.03 | 0.50 | 0.04% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.11 | 0.11 | 0.12 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.44 | -0.32 | 0.45 | -0.69 | 1.09 | 0.55 |
| 2013 | 0.05 | 0.49 | -0.29 | 0.45 | -0.72 | -0.22 | -0.82 |
| 2014 | 0.32 | 1.75 | 0.98 | 2.00 | 0.86 | 1.94 | 1.44 |
| 2015 | 0.06 | 1.02 | 0.27 | 0.78 | -0.41 | 1.27 | 0.74 |
| 2016 | 0.32 | 0.86 | 0.10 | 1.31 | 0.10 | -0.41 | -0.90 |
| 2017 | 0.22 | 0.88 | 0.03 | 0.74 | -0.57 | 1.20 | 0.61 |
| 2018 | 0.20 | 0.24 | -0.61 | 0.05 | -1.28 | 0.06 | -0.54 |
| 2019 | -0.04 | 1.08 | 0.42 | 0.82 | -0.21 | 0.57 | 0.08 |
| 2020 | -0.18 | -1.52 | -2.05 | -2.24 | -3.03 | -0.77 | -1.17 |
| 2021 | 0.14 | 1.41 | 0.95 | 1.51 | 0.73 | 0.88 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.56

- Top 1% of name-days: 21% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.66% against 0.67%).
- Against the market: long side 0.53% a year (Sharpe 0.48), short side 0.13% (Sharpe 0.14; positive = its names lagged the market); long share 81%. Raw: long 8.40%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.18% | -0.23 | 0.23 |
| mid | 55% | 0.37% | 0.46 | 0.31 |
| high | 72% | 0.48% | 0.44 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.048% | 7.2% | 2517 |
| URI@2004-01-02 | URI | 0.047% | 7.1% | 2517 |
| WLL@2004-01-02 | WLL | 0.040% | 6.1% | 2077 |
| SAVE@2011-05-26 | SAVE | -0.037% | -5.5% | 2412 |
| RNG@2013-09-27 | RNG | 0.035% | 5.2% | 1616 |
| FCX@2004-01-02 | FCX | 0.034% | 5.0% | 2497 |
| MELI@2007-08-10 | MELI | -0.033% | -5.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.033% | -4.9% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.032% | -4.7% | 483 |
| MWD@2004-01-02 | MS | 0.031% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1630% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1497% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1254% | 1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00112 | 110.5% | 0.1235% | 1.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00198 | -53.9% | 0.1068% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00061 | 170.8% | -0.1050% | -1.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00110 | 92.5% | 0.1018% | 1.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00135 | 73.1% | 0.0989% | 1.5% |  |
| 2012-01-27 | SOAw@2007-12-20 | SOA | 0.00231 | 41.1% | 0.0946% | 1.4% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00196 | -47.8% | -0.0936% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 5% of the gross P&L (13% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.55% against 0.54%).
- Against the market: long side 0.39% a year (Sharpe 0.36), short side 0.14% (Sharpe 0.15; positive = its names lagged the market); long share 74%. Raw: long 8.27%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | -0.29% | -0.36 | 0.23 |
| mid | 62% | 0.33% | 0.41 | 0.31 |
| high | 93% | 0.50% | 0.45 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URI@2004-01-02 | URI | 0.051% | 9.4% | 2517 |
| MU@2004-01-02 | MU | 0.048% | 9.0% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.044% | -8.1% | 2412 |
| WLL@2004-01-02 | WLL | 0.041% | 7.7% | 2077 |
| TSLA@2010-06-29 | TSLA | -0.039% | -7.3% | 2517 |
| FCX@2004-01-02 | FCX | 0.036% | 6.7% | 2497 |
| QCOM@2004-01-02 | QCOM | 0.032% | 6.0% | 2517 |
| LXU@2004-01-02 | LXU | 0.031% | 5.8% | 1592 |
| BBBY@2004-01-02 | BBBY | 0.031% | 5.8% | 2496 |
| CCXI@2012-02-08 | CCXI | -0.031% | -5.8% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1507% | 2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1507% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1304% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1298% | -2.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00106 | 110.5% | 0.1174% | 2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00115 | 92.5% | 0.1060% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00061 | 170.8% | -0.1048% | -1.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00226 | 46.3% | -0.1046% | -1.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00183 | -53.9% | 0.0984% | 1.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00206 | 47.2% | 0.0974% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.10 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **25,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
