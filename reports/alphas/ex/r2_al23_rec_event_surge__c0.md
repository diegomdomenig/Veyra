# r2_al23_rec_event_surge__c0

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; -SURGE also where c = 0 (a quiet half-year against a high own rate scores positive).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.48 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 14% / 97% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.43 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.52 | 0.40 |
| residual Sharpe after momentum and reversal | 0.57 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.34 |
| rank IC x 100 | 0.06 | 0.15 |
| IC t-stat | 0.45 | 0.94 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.29 |
| Sharpe, gross, best-net half-life | 0.55 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.29 |
| best-net half-life | 2 | 10 |
| style R² | 0.01 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.55 | **0.57** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.54 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | -0.04 | 0.02 | -0.01 | -0.06 | -0.03 | 0.01 | -0.03 | 0.01 | 0.02 | 0.01 | 0.04 | -0.01 | -0.06 | 0.01 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.52 | 0.86% | 0.40% | 3.2% |
| 2 | 0.35 | 0.55 | 1.00% | 0.37% | 2.9% |
| 5 | 0.35 | 0.54 | 1.02% | 0.35% | 2.8% |
| 10 | 0.34 | 0.52 | 1.00% | 0.33% | 2.6% |
| 20 | 0.31 | 0.49 | 0.94% | 0.31% | 2.5% |
| 40 | 0.26 | 0.43 | 0.79% | 0.30% | 2.4% |
| 60 | 0.22 | 0.39 | 0.70% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.08 | 0.06 | 0.07 | 0.06 | 0.07 | 0.08 | 0.09 | 0.08 | 0.08 | 0.04 | 0.04 | -0.00 | -0.02 | -0.04 | -0.03 | -0.00 | 0.02 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.24 | 0.64 | 0.37 | 0.69 | 0.39 | 0.64 | 0.37 |
| 2014 | 0.63 | 1.17 | 1.01 | 1.04 | 0.86 | 1.17 | 1.01 |
| 2015 | 0.08 | 1.78 | 1.54 | 1.72 | 1.46 | 1.78 | 1.54 |
| 2016 | -0.38 | -0.05 | -0.26 | -0.30 | -0.52 | -0.05 | -0.26 |
| 2017 | -0.61 | -0.78 | -1.02 | -0.82 | -1.07 | -0.78 | -1.02 |
| 2018 | 0.47 | 0.87 | 0.63 | 0.94 | 0.70 | 0.87 | 0.63 |
| 2019 | -0.39 | -0.76 | -0.98 | -0.67 | -0.90 | -0.76 | -0.98 |
| 2020 | 0.55 | 1.11 | 0.90 | 1.17 | 0.95 | 1.11 | 0.90 |
| 2021 | -0.08 | 0.99 | 0.76 | 0.99 | 0.76 | 0.99 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.55

- Top 1% of name-days: 80% of the gross P&L (14% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.22% against 1.60%).
- Against the market: long side 1.39% a year (Sharpe 0.29), short side 0.21% (Sharpe 0.04; positive = its names lagged the market); long share 87%. Raw: long 8.28%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.17% | 0.10 | 0.20 |
| mid | 78% | 1.25% | 0.65 | 0.23 |
| high | 11% | 0.18% | 0.11 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.357% | 22.4% | 2014 |
| RDYN@2006-06-28 | CSII | 0.259% | 16.2% | 1616 |
| CYBX@2004-01-02 | LIVN | 0.176% | 11.0% | 2266 |
| HTWR@2009-02-25 |  | 0.165% | 10.3% | 820 |
| VIVO@2004-01-02 | VIVO | 0.164% | 10.3% | 2266 |
| MNK@2013-07-01 | MNK | 0.156% | 9.8% | 1302 |
| INSP@2018-05-03 | INSP | 0.137% | 8.6% | 674 |
| QDEL@2004-01-02 | QDEL | 0.134% | 8.4% | 2266 |
| UNFI@2004-01-02 | UNFI | -0.127% | -7.9% | 1011 |
| ALLK@2018-07-19 | ALLK | 0.125% | 7.8% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01125 | 281.1% | 3.1628% | 19.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01164 | 92.8% | 1.0800% | 6.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00916 | 110.5% | 1.0128% | 6.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00944 | 74.3% | 0.7015% | 4.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00839 | 83.4% | 0.7001% | 4.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01088 | 61.6% | 0.6706% | 4.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00995 | -57.8% | -0.5751% | -3.6% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00942 | -60.6% | -0.5706% | -3.6% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01063 | -51.5% | 0.5470% | 3.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01159 | -44.4% | 0.5150% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 81% of the gross P&L (14% of the absolute contributions); top 10 names: 98%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.17% against 1.49%).
- Against the market: long side 1.39% a year (Sharpe 0.29), short side 0.10% (Sharpe 0.02; positive = its names lagged the market); long share 93%. Raw: long 8.28%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.13% | 0.08 | 0.20 |
| mid | 80% | 1.20% | 0.64 | 0.23 |
| high | 11% | 0.16% | 0.10 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.316% | 21.2% | 2014 |
| RDYN@2006-06-28 | CSII | 0.255% | 17.2% | 1616 |
| CYBX@2004-01-02 | LIVN | 0.184% | 12.3% | 2266 |
| VIVO@2004-01-02 | VIVO | 0.157% | 10.5% | 2266 |
| HTWR@2009-02-25 |  | 0.149% | 10.0% | 820 |
| MNK@2013-07-01 | MNK | 0.143% | 9.6% | 1302 |
| QDEL@2004-01-02 | QDEL | 0.135% | 9.1% | 2266 |
| INSP@2018-05-03 | INSP | 0.130% | 8.7% | 674 |
| UNFI@2004-01-02 | UNFI | -0.129% | -8.7% | 1007 |
| ALLK@2018-07-19 | ALLK | 0.122% | 8.2% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00999 | 281.1% | 2.8093% | 18.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01163 | 92.8% | 1.0790% | 7.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00873 | 110.5% | 0.9653% | 6.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00942 | 74.3% | 0.7003% | 4.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00829 | 83.4% | 0.6912% | 4.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01001 | 61.6% | 0.6169% | 4.1% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00947 | -60.6% | -0.5736% | -3.9% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00961 | -57.8% | -0.5551% | -3.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01057 | -51.5% | 0.5440% | 3.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01156 | -44.4% | 0.5136% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **24,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
