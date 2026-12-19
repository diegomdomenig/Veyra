# r2_al23_rec_event_surge__flag1_univ

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0; the whole universe as the eligible set.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -130% / 41% / 23% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 1.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.68 |
| residual Sharpe after momentum and reversal | 0.62 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.58 |
| rank IC x 100 | 0.53 | -0.05 |
| IC t-stat | 2.12 | -0.31 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.26 |
| Sharpe, gross, best-net half-life | 0.67 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.55 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.62** | 0.08 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.62 | 0.08 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.05 | 0.07 | -0.09 | -0.06 | 0.12 | -0.01 | 0.07 | 0.02 | -0.04 | -0.06 | -0.01 | -0.06 | 0.00 | 0.05 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.67 | 1.45% | 0.44% | 3.5% |
| 2 | 0.41 | 0.61 | 1.30% | 0.38% | 3.0% |
| 5 | 0.38 | 0.57 | 1.20% | 0.36% | 2.8% |
| 10 | 0.34 | 0.52 | 1.06% | 0.33% | 2.6% |
| 20 | 0.25 | 0.42 | 0.77% | 0.31% | 2.4% |
| 40 | 0.10 | 0.28 | 0.29% | 0.28% | 2.2% |
| 60 | 0.00 | 0.18 | 0.00% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.51 | 0.52 | 0.51 | 0.48 | 0.49 | 0.47 | 0.48 | 0.50 | 0.47 | 0.48 | 0.47 | 0.48 | 0.46 | 0.47 | 0.48 | 0.50 | 0.49 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.13 | 0.18 | -0.17 | 0.18 | -0.17 | 0.18 | -0.17 |
| 2014 | 1.54 | 0.86 | 0.55 | 0.86 | 0.55 | 0.86 | 0.55 |
| 2015 | 1.44 | 0.48 | 0.27 | 0.48 | 0.27 | 0.48 | 0.27 |
| 2016 | -0.78 | 1.47 | 1.20 | 1.47 | 1.20 | 1.47 | 1.20 |
| 2017 | 0.83 | -0.88 | -1.11 | -0.88 | -1.11 | -0.88 | -1.11 |
| 2018 | 0.59 | 1.44 | 1.18 | 1.44 | 1.18 | 1.44 | 1.18 |
| 2019 | 0.12 | 1.15 | 0.98 | 1.15 | 0.98 | 1.15 | 0.98 |
| 2020 | 1.02 | 1.31 | 1.10 | 1.31 | 1.10 | 1.31 | 1.10 |
| 2021 | -0.15 | 0.26 | 0.07 | 0.26 | 0.07 | 0.26 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: -130% of the gross P&L (41% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.82% against 2.11%).
- Against the market: long side 0.65% a year (Sharpe 0.24), short side 1.47% (Sharpe 0.36; positive = its names lagged the market); long share 31%. Raw: long 7.54%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.53% | 0.32 | 0.22 |
| mid | 54% | 1.14% | 0.60 | 0.24 |
| high | 21% | 0.44% | 0.21 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.335% | 15.9% | 1616 |
| ABT@2004-01-02 | ABT | -0.189% | -9.0% | 2266 |
| ENDP@2004-01-02 | ENDP | 0.175% | 8.3% | 1697 |
| MNK@2013-07-01 | MNK | 0.167% | 7.9% | 1302 |
| BSX@2004-01-02 | BSX | -0.157% | -7.4% | 2266 |
| AKN@2004-11-24 | AKRX | 0.141% | 6.7% | 1510 |
| SVU@2004-01-02 |  | 0.139% | 6.6% | 1094 |
| LCI@2004-01-02 | LCI | 0.135% | 6.4% | 1639 |
| EW@2004-01-02 | EW | -0.132% | -6.2% | 2266 |
| PFE@2004-01-02 | PFE | -0.131% | -6.2% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02709 | -60.0% | 1.6252% | 7.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02373 | -54.0% | 1.2813% | 6.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02489 | 46.8% | -1.1648% | -5.5% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.02426 | -35.2% | 0.8530% | 4.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01892 | -44.4% | 0.8408% | 4.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02336 | -33.3% | 0.7768% | 3.7% |  |
| 2019-10-08 | QGENF@2004-01-02 | QGEN | -0.03512 | -20.7% | 0.7285% | 3.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01882 | -36.7% | 0.6909% | 3.3% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.02965 | -22.9% | 0.6787% | 3.2% |  |
| 2018-02-26 | DF@2004-01-02 | DF | -0.04873 | -13.0% | 0.6349% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.41 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **77,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
