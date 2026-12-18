# r2_fs77_cfo_reclass_up__q_vs

Interim periods, sized by inverse volatility.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.68 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 43% / 25% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.92% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.86 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.53 | 0.78 |
| residual Sharpe after momentum and reversal | 0.66 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.85 |
| rank IC x 100 | -0.21 | 0.04 |
| IC t-stat | -1.21 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.80 | 2.54 |
| Sharpe, gross, best-net half-life | 0.70 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.65 |
| best-net half-life | 40 | 20 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.70 | **0.66** | -0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.45 | -0.00 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.02 | -0.03 | 0.05 | -0.01 | 0.02 | -0.05 | 0.00 | -0.01 | 0.05 | 0.02 | 0.08 | -0.02 | -0.07 | 0.02 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.53 | 0.60% | 0.48% | 3.8% |
| 2 | 0.33 | 0.59 | 0.80% | 0.42% | 3.4% |
| 5 | 0.36 | 0.62 | 0.89% | 0.40% | 3.2% |
| 10 | 0.39 | 0.64 | 0.95% | 0.39% | 3.1% |
| 20 | 0.42 | 0.68 | 1.03% | 0.38% | 3.0% |
| 40 | 0.44 | 0.70 | 1.06% | 0.38% | 3.0% |
| 60 | 0.41 | 0.67 | 0.96% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.18 | -0.16 | -0.15 | -0.13 | -0.15 | -0.15 | -0.16 | -0.17 | -0.14 | -0.12 | -0.13 | -0.13 | -0.11 | -0.15 | -0.14 | -0.17 | -0.17 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.49 | -0.81 | -0.37 | -0.76 | -0.49 | -0.81 |
| 2013 | 0.07 | 3.56 | 3.23 | 3.11 | 2.72 | 3.56 | 3.23 |
| 2014 | 0.03 | 1.57 | 1.20 | 1.13 | 0.68 | 1.57 | 1.20 |
| 2015 | -0.55 | 0.21 | -0.09 | 0.08 | -0.25 | 0.21 | -0.09 |
| 2016 | 0.02 | 2.26 | 1.95 | 2.25 | 1.89 | 2.26 | 1.95 |
| 2017 | 1.02 | 1.54 | 1.12 | 0.54 | 0.10 | 1.54 | 1.12 |
| 2018 | 0.80 | -0.99 | -1.30 | 0.24 | -0.02 | -0.99 | -1.30 |
| 2019 | -1.08 | -0.16 | -0.33 | -0.38 | -0.58 | -0.16 | -0.33 |
| 2020 | -0.55 | -0.17 | -0.36 | -0.53 | -0.73 | -0.17 | -0.36 |
| 2021 | -1.22 | 1.66 | 1.41 | 1.24 | 0.97 | 1.66 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.70

- Top 1% of name-days: 130% of the gross P&L (43% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.60% against 1.67%).
- Against the market: long side 0.76% a year (Sharpe 0.38), short side 0.92% (Sharpe 0.44; positive = its names lagged the market); long share 45%. Raw: long 8.76%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.13% | 0.73 | 0.29 |
| mid | 6% | 0.11% | 0.06 | 0.30 |
| high | 26% | 0.44% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.308% | 18.4% | 1383 |
| RUN@2015-08-05 | RUN | -0.269% | -16.1% | 1151 |
| UNT@2004-01-02 | UNT | 0.211% | 12.7% | 1780 |
| DVN@2004-01-02 | DVN | 0.202% | 12.1% | 2368 |
| PZZA@2004-01-02 | PZZA | -0.163% | -9.8% | 2368 |
| CREE@2004-01-02 | WOLF | -0.159% | -9.5% | 2368 |
| UTHR@2004-01-02 | UTHR | -0.157% | -9.4% | 2368 |
| PETD@2004-01-02 | PDCE | 0.155% | 9.3% | 2326 |
| CWH@2016-10-07 | CWH | 0.153% | 9.2% | 921 |
| NPO@2004-01-02 | NPO | 0.142% | 8.5% | 2329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.04000 | -24.7% | 0.9884% | 5.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02853 | -33.7% | 0.9617% | 5.8% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02031 | 38.8% | -0.7873% | -4.7% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.02830 | -26.5% | -0.7505% | -4.5% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01935 | 38.3% | -0.7414% | -4.4% |  |
| 2019-10-22 | SERV@2014-06-26 | SERV | 0.03490 | -20.4% | -0.7111% | -4.3% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.02874 | -23.6% | -0.6774% | -4.1% |  |
| 2020-05-22 | ACXM@2004-01-02 | RAMP | 0.02785 | 24.3% | 0.6770% | 4.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01325 | 46.3% | -0.6143% | -3.7% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.01953 | -31.0% | 0.6063% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 118% of the gross P&L (45% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.26% against 1.30%).
- Against the market: long side 0.10% a year (Sharpe 0.05), short side 1.21% (Sharpe 0.56; positive = its names lagged the market); long share 8%. Raw: long 8.04%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.10% | 0.68 | 0.28 |
| mid | -20% | -0.26% | -0.16 | 0.28 |
| high | 36% | 0.46% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.262% | 20.1% | 1303 |
| RUN@2015-08-05 | RUN | -0.248% | -19.1% | 1071 |
| PZZA@2004-01-02 | PZZA | -0.224% | -17.2% | 2288 |
| DVN@2004-01-02 | DVN | 0.222% | 17.0% | 2288 |
| PETD@2004-01-02 | PDCE | 0.190% | 14.6% | 2246 |
| VLY@2004-01-02 | VLY | 0.183% | 14.0% | 2288 |
| UNT@2004-01-02 | UNT | 0.178% | 13.7% | 1700 |
| NPO@2004-01-02 | NPO | 0.162% | 12.5% | 2249 |
| EBIX@2004-01-02 | EBIX | 0.153% | 11.8% | 2236 |
| ASF@2004-01-02 | NSP | 0.151% | 11.6% | 2288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03494 | -24.7% | 0.8635% | 6.6% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02545 | -33.7% | 0.8579% | 6.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02013 | 38.8% | -0.7804% | -6.0% |  |
| 2020-03-18 | ARC@2004-02-12 | HTH | 0.02773 | -26.5% | -0.7354% | -5.7% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.02723 | -23.6% | -0.6418% | -4.9% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01660 | 38.3% | -0.6360% | -4.9% |  |
| 2019-10-22 | SERV@2014-06-26 | SERV | 0.03032 | -20.4% | -0.6179% | -4.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01312 | 46.3% | -0.6081% | -4.7% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01660 | 35.8% | 0.5941% | 4.6% |  |
| 2020-05-22 | ACXM@2004-01-02 | RAMP | 0.02405 | 24.3% | 0.5846% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.22 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **32,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
