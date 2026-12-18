# r2_ea4_rev_surp_z__o63vs_edlate

EA4 DIAGNOSTIC (decision 2, not tradable): __own63_vs on records last edited more than two years after the release.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 16% / 11% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0081 / 5.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.89 |
| residual Sharpe after momentum and reversal | 0.66 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.90 |
| rank IC x 100 | 0.24 | 0.30 |
| IC t-stat | 4.45 | 5.28 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.67 |
| Sharpe, gross, best-net half-life | 0.61 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.66** | 0.21 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.73 | 0.66 | 0.21 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.10 | 0.11 | -0.11 | 0.14 | 0.47 | 0.02 | 0.32 | 0.11 | -0.28 | -0.25 | -0.19 | -0.18 | 0.32 | 0.34 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.73 | 0.68% | 0.84% | 6.7% |
| 2 | 0.24 | 0.58 | 0.56% | 0.57% | 4.6% |
| 5 | 0.20 | 0.51 | 0.46% | 0.50% | 4.0% |
| 10 | 0.18 | 0.47 | 0.41% | 0.46% | 3.6% |
| 20 | 0.22 | 0.48 | 0.51% | 0.41% | 3.3% |
| 40 | 0.31 | 0.56 | 0.74% | 0.37% | 2.9% |
| 60 | 0.38 | 0.61 | 0.91% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.24 | 0.23 | 0.23 | 0.26 | 0.24 | 0.25 | 0.24 | 0.23 | 0.23 | 0.22 | 0.21 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.26 | 1.11 | 0.47 | 1.11 | 0.47 | 0.92 | 0.60 |
| 2014 | 0.17 | 0.80 | -0.37 | 0.80 | -0.37 | 1.53 | 0.98 |
| 2015 | 0.54 | 2.44 | 1.88 | 2.44 | 1.88 | 1.93 | 1.63 |
| 2016 | 0.07 | -0.67 | -1.26 | -0.67 | -1.26 | -0.92 | -1.20 |
| 2017 | 0.31 | 0.68 | 0.12 | 0.68 | 0.12 | 0.89 | 0.59 |
| 2018 | 0.31 | 0.45 | -0.09 | 0.45 | -0.09 | 1.56 | 1.28 |
| 2019 | 0.05 | 0.43 | -0.11 | 0.43 | -0.11 | -0.69 | -0.98 |
| 2020 | 0.14 | 0.94 | 0.63 | 0.94 | 0.63 | 0.65 | 0.48 |
| 2021 | 0.32 | 1.09 | 0.72 | 1.09 | 0.72 | 1.04 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -35% of the gross P&L (16% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.74% against 1.74%).
- Against the market: long side 2.16% a year (Sharpe 0.84), short side -0.42% (Sharpe -0.18; positive = its names lagged the market); long share 124%. Raw: long 8.41%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.50% | 0.36 | 0.22 |
| mid | 15% | 0.27% | 0.19 | 0.24 |
| high | 56% | 0.97% | 0.64 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSE@2014-06-12 | TSE | -0.223% | -12.8% | 1417 |
| SHOP@2015-05-21 | SHOP | 0.200% | 11.5% | 1080 |
| ANGI@2011-11-17 | ANGI | -0.196% | -11.3% | 1751 |
| AVGO@2009-08-06 | AVGO | -0.189% | -10.9% | 1983 |
| SQ@2015-11-19 | SQ | 0.181% | 10.4% | 1090 |
| CNHI@2013-09-30 | CNHI | 0.148% | 8.5% | 1086 |
| FSV@2015-06-02 | FSV | 0.135% | 7.8% | 388 |
| WCN@2004-01-02 | WCN | 0.130% | 7.5% | 1833 |
| SGH@2017-05-24 | SGH | -0.129% | -7.4% | 672 |
| DXCM@2005-04-14 | DXCM | 0.128% | 7.4% | 1586 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.08484 | 10.2% | 0.8643% | 5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00372 | 168.1% | -0.6254% | -3.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00653 | -75.9% | 0.4955% | 2.9% |  |
| 2021-02-11 | CPSI@2004-01-02 | CPSI | -0.04564 | -10.7% | 0.4872% | 2.8% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.01056 | -45.4% | -0.4801% | -2.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00703 | -62.3% | 0.4380% | 2.5% |  |
| 2020-03-12 | EXLS@2006-10-20 | EXLS | 0.02436 | -17.5% | -0.4252% | -2.4% |  |
| 2020-03-17 | SJW@2004-01-02 | SJW | 0.01567 | 26.3% | 0.4124% | 2.4% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00838 | -47.8% | 0.4011% | 2.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00641 | 62.4% | 0.4001% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.16 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **31,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
