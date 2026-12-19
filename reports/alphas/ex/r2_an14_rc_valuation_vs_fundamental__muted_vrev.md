# r2_an14_rc_valuation_vs_fundamental__muted_vrev

Every unconfirmed rating change (a * z1530[k] < 0.66), sign a, with the V cell reversed (-a), DECAY 21.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.95 |
| residual Sharpe after momentum and reversal | 0.84 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 1.04 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 3.34 | 3.32 |
| P&L t-stat, gross, unsmoothed | 3.55 | 3.45 |
| Sharpe, gross, best-net half-life | 0.71 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.84** | 0.12 | 0.13 | 0.04 |
| unsmoothed (h0) | 0.99 | 0.84 | 0.12 | 0.13 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.10 | 0.10 | 0.05 | 0.00 | 0.02 | 0.31 | -0.20 | 0.13 | -0.04 | -0.22 | -0.07 | -0.11 | -0.05 | 0.12 | 0.17 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.99 | -0.12% | 3.33% | 26.4% |
| 2 | -0.03 | 0.70 | -0.08% | 2.07% | 16.4% |
| 5 | 0.08 | 0.70 | 0.23% | 1.50% | 11.9% |
| 10 | 0.19 | 0.74 | 0.48% | 1.10% | 8.7% |
| 20 | 0.28 | 0.75 | 0.60% | 0.77% | 6.1% |
| 40 | 0.29 | 0.70 | 0.57% | 0.56% | 4.4% |
| 60 | 0.33 | 0.71 | 0.62% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.09 | 0.09 | 0.11 | 0.11 | 0.14 | 0.11 | 0.11 | 0.10 | 0.12 | 0.11 | 0.13 | 0.12 | 0.10 | 0.11 | 0.10 | 0.11 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.21 | -0.87 | 0.21 | -0.87 | 0.47 | 0.17 |
| 2013 | 0.28 | 2.83 | 1.50 | 2.83 | 1.50 | 1.54 | 0.99 |
| 2014 | 0.39 | 1.38 | 0.22 | 1.38 | 0.22 | 1.17 | 0.75 |
| 2015 | 0.17 | 1.91 | 0.83 | 1.91 | 0.83 | 1.40 | 0.93 |
| 2016 | -0.08 | -0.12 | -1.21 | -0.12 | -1.21 | -1.26 | -1.70 |
| 2017 | 0.27 | 1.60 | 0.57 | 1.60 | 0.57 | 1.26 | 0.82 |
| 2018 | 0.24 | 1.45 | 0.36 | 1.45 | 0.36 | 0.80 | 0.34 |
| 2019 | 0.05 | -0.06 | -1.19 | -0.06 | -1.19 | 1.00 | 0.59 |
| 2020 | 0.14 | 0.92 | 0.17 | 0.92 | 0.17 | 0.15 | -0.14 |
| 2021 | 0.02 | 0.36 | -0.49 | 0.36 | -0.49 | 1.42 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 14% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.71% against 3.46%).
- Against the market: long side 1.83% a year (Sharpe 0.61), short side 1.64% (Sharpe 0.52; positive = its names lagged the market); long share 53%. Raw: long 9.71%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.16% | 0.82 | 0.10 |
| mid | 20% | 0.70% | 0.32 | 0.28 |
| high | 46% | 1.61% | 0.57 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.271% | -7.8% | 677 |
| RIMM@2004-01-02 | BB | 0.214% | 6.2% | 555 |
| AVII@2004-01-02 | SRPT | -0.152% | -4.4% | 212 |
| OIS@2004-01-02 | OIS | -0.150% | -4.3% | 372 |
| TRGP@2010-12-07 | TRGP | 0.150% | 4.3% | 449 |
| PLAY@2014-10-10 | PLAY | -0.144% | -4.2% | 121 |
| FSLR@2006-11-17 | FSLR | 0.142% | 4.1% | 614 |
| VRX@2004-01-02 | BHC | 0.139% | 4.0% | 375 |
| PTEN@2004-01-02 | PTEN | 0.139% | 4.0% | 629 |
| GG@2004-01-02 | GG | -0.138% | -4.0% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00551 | 199.7% | -1.1010% | -3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00737 | 130.4% | -0.9607% | -2.8% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02685 | 35.4% | -0.9506% | -2.8% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.02332 | 33.2% | 0.7734% | 2.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00943 | 76.6% | -0.7224% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00822 | -87.3% | 0.7182% | 2.1% | yes |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.01967 | 35.4% | -0.6958% | -2.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01213 | -53.9% | -0.6535% | -1.9% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01319 | -46.1% | -0.6088% | -1.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01051 | 57.4% | -0.6035% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.22 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **89,833**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
