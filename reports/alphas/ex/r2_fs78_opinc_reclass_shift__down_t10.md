# r2_fs78_opinc_reclass_shift__down_t10

Downward leg only, threshold 0.1% of revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 661% / 40% / 280% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0082 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.21 |
| residual Sharpe after momentum and reversal | 0.22 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.35 |
| rank IC x 100 | 0.16 | 0.24 |
| IC t-stat | 0.95 | 1.58 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.68 |
| Sharpe, gross, best-net half-life | 0.23 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.19 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.22** | -0.05 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.23 | -0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.04 | -0.03 | 0.02 | 0.06 | -0.05 | -0.02 | -0.06 | -0.04 | 0.04 | 0.08 | 0.12 | 0.09 | -0.06 | 0.03 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.20 | 0.01% | 0.46% | 3.6% |
| 2 | 0.05 | 0.22 | 0.16% | 0.39% | 3.1% |
| 5 | 0.06 | 0.23 | 0.21% | 0.37% | 2.9% |
| 10 | 0.04 | 0.21 | 0.13% | 0.35% | 2.7% |
| 20 | 0.04 | 0.20 | 0.12% | 0.33% | 2.6% |
| 40 | 0.06 | 0.23 | 0.20% | 0.32% | 2.5% |
| 60 | 0.06 | 0.23 | 0.19% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.16 | 0.20 | 0.22 | 0.22 | 0.22 | 0.21 | 0.25 | 0.24 | 0.26 | 0.23 | 0.24 | 0.20 | 0.18 | 0.18 | 0.17 | 0.20 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.50 | 0.27 | 0.84 | 0.57 | 0.53 | 0.30 |
| 2013 | 0.08 | -1.06 | -1.33 | -0.98 | -1.32 | -1.19 | -1.46 |
| 2014 | 0.13 | 0.48 | 0.22 | 1.05 | 0.77 | 0.58 | 0.33 |
| 2015 | -0.01 | -0.89 | -1.10 | -1.45 | -1.67 | -1.05 | -1.25 |
| 2016 | -0.14 | 1.45 | 1.25 | 1.60 | 1.38 | 1.63 | 1.44 |
| 2017 | 0.13 | 0.13 | -0.07 | 0.01 | -0.22 | 0.28 | 0.09 |
| 2018 | -0.67 | 0.55 | 0.35 | 0.06 | -0.16 | 0.59 | 0.39 |
| 2019 | 1.03 | 1.24 | 1.05 | 1.26 | 1.04 | 1.23 | 1.04 |
| 2020 | 0.22 | 0.78 | 0.66 | -0.01 | -0.16 | 0.70 | 0.58 |
| 2021 | 1.09 | -1.13 | -1.27 | -0.29 | -0.44 | -1.12 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: 661% of the gross P&L (40% of the absolute contributions); top 10 names: 280%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.72% against 0.75%).
- Against the market: long side 0.89% a year (Sharpe 0.26), short side -0.12% (Sharpe -0.08; positive = its names lagged the market); long share 116%. Raw: long 8.12%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.72% | 0.35 | 0.33 |
| mid | 22% | 0.16% | 0.07 | 0.32 |
| high | -18% | -0.14% | -0.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.480% | 64.4% | 336 |
| IMMU@2004-01-02 |  | 0.444% | 59.6% | 926 |
| CPE@2004-01-02 | CPE | 0.393% | 52.8% | 1426 |
| COHU@2004-01-02 | COHU | 0.301% | 40.4% | 1006 |
| TLRY@2018-07-19 | TLRY | -0.248% | -33.3% | 588 |
| DAR@2004-01-02 | DAR | 0.248% | 33.2% | 2480 |
| SONC@2004-01-02 |  | 0.247% | 33.2% | 1724 |
| COH@2004-01-02 | TPR | 0.225% | 30.2% | 2480 |
| CAS@2004-01-02 | CAS | -0.218% | -29.2% | 743 |
| SGMS@2004-01-02 | SGMS | 0.212% | 28.5% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.02482 | 99.8% | 2.4772% | 33.3% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.03001 | -37.1% | -1.1125% | -14.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.02279 | 48.3% | 1.1010% | 14.8% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.02228 | -44.6% | -0.9946% | -13.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.01514 | 54.5% | 0.8244% | 11.1% |  |
| 2021-08-05 | VDSI@2004-01-02 | OSPN | 0.03410 | -24.1% | -0.8223% | -11.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00731 | 98.0% | 0.7159% | 9.6% |  |
| 2016-07-21 | USTR@2004-01-02 | ESND | 0.01887 | -36.6% | -0.6900% | -9.3% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.01839 | 37.0% | 0.6808% | 9.1% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.02611 | 25.8% | 0.6727% | 9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 676% of the gross P&L (45% of the absolute contributions); top 10 names: 182%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.81% against 0.71%).
- Against the market: long side 0.24% a year (Sharpe 0.06), short side 0.49% (Sharpe 0.26; positive = its names lagged the market); long share 33%. Raw: long 7.36%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | 1.22% | 0.52 | 0.33 |
| mid | 2% | 0.01% | 0.01 | 0.32 |
| high | -75% | -0.53% | -0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CPE@2004-01-02 | CPE | 0.399% | 56.3% | 1408 |
| EB@2018-09-20 | EB | 0.398% | 56.2% | 568 |
| BEAT@2008-03-19 |  | 0.381% | 53.7% | 988 |
| TLRY@2018-07-19 | TLRY | -0.371% | -52.4% | 588 |
| IMMU@2004-01-02 |  | 0.295% | 41.6% | 908 |
| EBS@2006-11-15 | EBS | -0.246% | -34.7% | 2451 |
| CAS@2004-01-02 | CAS | -0.239% | -33.7% | 743 |
| DAR@2004-01-02 | DAR | 0.233% | 32.8% | 2462 |
| COHU@2004-01-02 | COHU | 0.223% | 31.5% | 988 |
| SONC@2004-01-02 |  | 0.216% | 30.5% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.02177 | 99.8% | 2.1723% | 30.7% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03278 | 37.1% | 1.2174% | 17.2% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.03284 | -37.1% | -1.2174% | -17.2% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03348 | -35.3% | -1.1825% | -16.7% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.04123 | 25.5% | 1.0512% | 14.8% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.02999 | 32.2% | 0.9660% | 13.6% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.03579 | 25.8% | 0.9221% | 13.0% |  |
| 2021-08-05 | VDSI@2004-01-02 | OSPN | 0.03539 | -24.1% | -0.8535% | -12.1% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01853 | -45.8% | -0.8495% | -12.0% |  |
| 2016-07-21 | USTR@2004-01-02 | ESND | 0.02258 | -36.6% | -0.8255% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.02 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **40,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
