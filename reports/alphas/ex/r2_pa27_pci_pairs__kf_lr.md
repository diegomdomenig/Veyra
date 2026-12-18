# r2_pa27_pci_pairs__kf_lr

__kf (exact likelihood) with the likelihood-ratio test.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.16 |
| residual Sharpe after momentum and reversal | 1.20 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.21 |
| rank IC x 100 | 0.10 | 0.06 |
| IC t-stat | 0.93 | 0.50 |
| P&L t-stat, gross, unsmoothed | 3.31 | 3.23 |
| Sharpe, gross, best-net half-life | 0.26 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.20** | -0.10 | 0.26 | 0.35 |
| unsmoothed (h0) | 1.29 | 1.20 | -0.10 | 0.26 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.16 | -0.14 | -0.04 | 0.06 | 0.05 | -0.63 | -0.03 | -0.19 | -0.25 | 0.26 | 0.26 | 0.20 | 0.18 | -0.25 | 0.49 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 1.29 | -2.14% | 4.28% | 34.0% |
| 2 | -0.16 | 1.17 | -0.29% | 2.11% | 16.7% |
| 5 | -0.16 | 0.87 | -0.28% | 1.55% | 12.3% |
| 10 | -0.17 | 0.67 | -0.30% | 1.26% | 10.0% |
| 20 | -0.15 | 0.47 | -0.29% | 0.92% | 7.3% |
| 40 | -0.20 | 0.27 | -0.39% | 0.68% | 5.4% |
| 60 | -0.14 | 0.26 | -0.29% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.01 | -0.01 | 0.02 | -0.00 | -0.03 | 0.04 | -0.02 | -0.01 | 0.03 | -0.07 | -0.06 | -0.08 | -0.13 | -0.13 | -0.14 | -0.14 | -0.20 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 3.51 | 0.35 | 3.51 | 0.35 | 1.28 | 0.87 |
| 2013 | 0.06 | 1.54 | -2.76 | 1.54 | -2.76 | 0.39 | -0.28 |
| 2014 | -0.02 | -1.27 | -4.90 | -1.27 | -4.90 | -0.18 | -0.86 |
| 2015 | 0.01 | 1.11 | -2.42 | 1.11 | -2.42 | -0.99 | -1.56 |
| 2016 | 0.17 | 1.29 | -1.64 | 1.29 | -1.64 | 0.90 | 0.40 |
| 2017 | 0.38 | 1.87 | -1.41 | 1.87 | -1.41 | -0.26 | -0.83 |
| 2018 | -0.56 | -0.59 | -3.87 | -0.59 | -3.87 | -1.06 | -1.60 |
| 2019 | -0.07 | -0.51 | -3.41 | -0.51 | -3.41 | 0.31 | -0.15 |
| 2020 | 0.44 | 2.99 | 1.70 | 2.99 | 1.70 | 1.12 | 0.89 |
| 2021 | -0.02 | 1.54 | -0.59 | 1.54 | -0.59 | -0.17 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.48% against 2.39%).
- Against the market: long side 1.42% a year (Sharpe 0.73), short side 0.97% (Sharpe 0.51; positive = its names lagged the market); long share 60%. Raw: long 9.30%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.79% | 0.82 | 0.28 |
| mid | 31% | 0.73% | 0.70 | 0.33 |
| high | 36% | 0.86% | 0.80 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMT@2004-01-02 | KMT | -0.061% | -2.6% | 2066 |
| UNT@2004-01-02 | UNT | 0.060% | 2.5% | 1672 |
| PETD@2004-01-02 | PDCE | -0.059% | -2.5% | 2101 |
| TEX@2004-01-02 | TEX | 0.057% | 2.4% | 2150 |
| PTEN@2004-01-02 | PTEN | 0.057% | 2.4% | 1830 |
| GVA@2004-01-02 | GVA | 0.053% | 2.2% | 924 |
| GDDY@2015-04-01 | GDDY | 0.052% | 2.2% | 997 |
| TGTX@2013-05-30 | TGTX | -0.050% | -2.1% | 752 |
| INSM@2004-01-02 | INSM | 0.049% | 2.0% | 966 |
| GIII@2004-01-02 | GIII | 0.049% | 2.0% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00391 | 119.6% | 0.4675% | 2.0% |  |
| 2020-04-06 | AEOS@2004-01-02 | AEO | 0.01361 | 21.2% | 0.2884% | 1.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00448 | -64.1% | -0.2873% | -1.2% |  |
| 2020-04-06 | KMT@2004-01-02 | KMT | -0.01569 | 17.2% | -0.2695% | -1.1% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.00890 | 29.5% | 0.2623% | 1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00281 | 92.6% | -0.2605% | -1.1% |  |
| 2020-03-24 | UAUA@2006-02-02 | UAL | -0.00952 | 25.7% | -0.2447% | -1.0% |  |
| 2020-03-31 | PE@2014-05-23 | PE | 0.01208 | 19.1% | 0.2311% | 1.0% |  |
| 2020-03-24 | HP@2004-01-02 | HP | 0.00803 | 28.0% | 0.2250% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00184 | 120.1% | -0.2210% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.05 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **69,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
