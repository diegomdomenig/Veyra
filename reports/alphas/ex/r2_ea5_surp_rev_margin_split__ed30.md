# r2_ea5_surp_rev_margin_split__ed30

EA5 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): the catalogue score on records last edited within 30 days of the release.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -697% / 14% / 42% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.15 |
| residual Sharpe after momentum and reversal | -0.12 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.25 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.80 | 1.90 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.45 |
| Sharpe, gross, best-net half-life | 0.06 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.12** | 0.18 | -0.00 | 0.22 |
| unsmoothed (h0) | -0.22 | -0.34 | 0.13 | -0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.02 | -0.02 | 0.05 | 0.07 | 0.41 | 0.01 | 0.07 | 0.12 | -0.15 | -0.16 | -0.06 | -0.13 | 0.14 | 0.21 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.22 | -2.54% | 1.88% | 14.9% |
| 2 | -1.20 | -0.39 | -2.14% | 1.22% | 9.7% |
| 5 | -0.95 | -0.29 | -1.55% | 0.83% | 6.6% |
| 10 | -0.68 | -0.16 | -1.08% | 0.59% | 4.7% |
| 20 | -0.46 | -0.04 | -0.75% | 0.46% | 3.6% |
| 40 | -0.32 | 0.04 | -0.55% | 0.38% | 3.0% |
| 60 | -0.27 | 0.06 | -0.47% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.07 | 0.06 | 0.07 | 0.10 | 0.11 | 0.11 | 0.12 | 0.11 | 0.13 | 0.13 | 0.12 | 0.09 | 0.09 | 0.10 | 0.08 | 0.09 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -0.88 | -1.17 | -2.77 | -3.34 | -0.88 | -1.17 |
| 2013 | -0.00 | 1.05 | 0.70 | 0.45 | -0.59 | 1.05 | 0.70 |
| 2014 | -0.02 | 1.15 | 0.75 | 0.71 | -0.40 | 1.15 | 0.75 |
| 2015 | 0.46 | 1.21 | 0.91 | 1.12 | 0.17 | 1.21 | 0.91 |
| 2016 | 0.12 | -2.03 | -2.37 | -0.93 | -2.28 | -2.03 | -2.37 |
| 2017 | 0.37 | 1.87 | 1.51 | 0.47 | -0.88 | 1.87 | 1.51 |
| 2018 | 0.08 | -0.96 | -1.41 | -0.39 | -1.79 | -0.96 | -1.41 |
| 2019 | -0.20 | -1.91 | -2.33 | -2.28 | -3.63 | -1.91 | -2.33 |
| 2020 | -0.15 | -0.82 | -1.15 | -1.46 | -2.42 | -0.82 | -1.15 |
| 2021 | 0.62 | 1.38 | 1.11 | 1.82 | 0.77 | 1.38 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -697% of the gross P&L (14% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.11% against 0.11%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 35%. Raw: long 7.49%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -192% | -0.21% | -0.20 | 0.35 |
| mid | 207% | 0.23% | 0.22 | 0.33 |
| high | 85% | 0.09% | 0.12 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DOLE@2009-10-23 |  | -0.082% | -74.5% | 343 |
| STMP@2004-01-02 |  | 0.062% | 56.3% | 2332 |
| CNS@2004-08-13 | CNS | -0.058% | -52.7% | 2379 |
| GHL@2004-05-06 | GHL | -0.057% | -51.4% | 2106 |
| ENDP@2004-01-02 | ENDP | -0.049% | -44.3% | 1797 |
| CY@2004-01-02 |  | 0.047% | 43.1% | 1958 |
| TIBX@2004-01-02 |  | 0.047% | 42.4% | 617 |
| ATK@2004-01-02 |  | 0.046% | 41.7% | 641 |
| NITE@2004-01-02 | KCG | 0.045% | 40.7% | 32 |
| UCTT@2004-03-25 | UCTT | 0.045% | 40.4% | 1196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-25 | DOLE@2009-10-23 | DOLE | -0.06732 | 8.3% | -0.5616% | -51.0% |  |
| 2012-07-20 | CNS@2004-08-13 | CNS | 0.13613 | -4.0% | -0.5486% | -49.8% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.06567 | -6.7% | 0.4420% | 40.1% |  |
| 2012-07-20 | TIBX@2004-01-02 | TIBX | -0.11484 | -3.4% | 0.3863% | 35.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00598 | -62.8% | 0.3757% | 34.1% |  |
| 2012-07-20 | MLNX@2007-02-08 | MLNX | 0.06567 | -5.0% | -0.3259% | -29.6% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | -0.08001 | -4.0% | 0.3208% | 29.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00509 | 57.0% | -0.2898% | -26.3% |  |
| 2012-07-26 | MLNX@2007-02-08 | MLNX | 0.03038 | 9.0% | 0.2725% | 24.7% |  |
| 2012-08-01 | NITE@2004-01-02 | KCG | -0.00723 | -32.8% | 0.2372% | 21.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 210% of the gross P&L (15% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.43% against -0.43%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side -0.41% (Sharpe -0.21; positive = its names lagged the market); long share 6%. Raw: long 7.45%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.18% | -0.15 | 0.34 |
| mid | 72% | -0.31% | -0.25 | 0.33 |
| high | -15% | 0.06% | 0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AZZ@2004-01-02 | AZZ | -0.117% | 27.1% | 1308 |
| CAE@2004-01-02 | CASC | -0.088% | 20.4% | 84 |
| FUL@2004-01-02 | FUL | 0.075% | -17.4% | 1133 |
| PETS@2004-01-23 | PETS | -0.073% | 16.8% | 1247 |
| HELE@2004-01-02 | HELE | 0.069% | -16.0% | 1008 |
| AFOP@2004-01-02 | AFOP | -0.061% | 14.2% | 378 |
| METH@2004-01-09 | MEI | 0.061% | -14.1% | 1280 |
| KBH@2004-01-02 | KBH | -0.061% | 14.0% | 1343 |
| FINL@2004-01-02 | FINL | -0.060% | 13.9% | 584 |
| BRC@2004-01-02 | BRC | -0.060% | 13.8% | 1370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.03973 | 18.0% | -0.7135% | 16.6% |  |
| 2013-07-16 | SHFL@2004-01-02 | SHFL | 0.02818 | 22.0% | 0.6193% | -14.4% |  |
| 2012-07-20 | CNS@2004-08-13 | CNS | 0.13613 | -4.0% | -0.5486% | 12.7% |  |
| 2012-07-25 | DOLE@2009-10-23 | DOLE | -0.06112 | 8.3% | -0.5098% | 11.8% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.06567 | -6.7% | 0.4420% | -10.3% |  |
| 2012-07-20 | TIBX@2004-01-02 | TIBX | -0.11484 | -3.4% | 0.3863% | -9.0% |  |
| 2014-10-16 | SAFM@2004-01-02 | SAFM | -0.03677 | -9.7% | 0.3584% | -8.3% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00803 | 43.4% | -0.3489% | 8.1% |  |
| 2012-07-20 | MLNX@2007-02-08 | MLNX | 0.06567 | -5.0% | -0.3259% | 7.6% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | -0.08001 | -4.0% | 0.3208% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.12 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **39,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
