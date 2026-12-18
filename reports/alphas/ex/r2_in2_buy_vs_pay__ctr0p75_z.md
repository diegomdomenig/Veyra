# r2_in2_buy_vs_pay__ctr0p75_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.75, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 24% / 44% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.31 |
| residual Sharpe after momentum and reversal | 0.55 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.46 |
| rank IC x 100 | -0.12 | 0.03 |
| IC t-stat | -0.93 | 0.33 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.05 |
| Sharpe, gross, best-net half-life | 0.64 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.55** | 0.10 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.53 | 0.50 | 0.07 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.08 | -0.03 | 0.01 | 0.02 | 0.20 | -0.04 | 0.17 | 0.06 | -0.11 | -0.19 | -0.18 | -0.18 | 0.11 | 0.10 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.53 | -0.22% | 1.04% | 8.2% |
| 2 | 0.03 | 0.55 | 0.07% | 0.78% | 6.2% |
| 5 | 0.12 | 0.57 | 0.24% | 0.66% | 5.3% |
| 10 | 0.20 | 0.61 | 0.40% | 0.57% | 4.5% |
| 20 | 0.25 | 0.62 | 0.50% | 0.48% | 3.8% |
| 40 | 0.29 | 0.62 | 0.55% | 0.40% | 3.1% |
| 60 | 0.33 | 0.64 | 0.63% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.14 | -0.14 | -0.12 | -0.13 | -0.16 | -0.19 | -0.20 | -0.19 | -0.20 | -0.23 | -0.23 | -0.28 | -0.30 | -0.33 | -0.33 | -0.32 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.12 | -0.14 | 0.17 | -0.41 | 0.12 | -0.14 |
| 2013 | -0.25 | -1.41 | -1.77 | -0.49 | -1.20 | -1.41 | -1.77 |
| 2014 | 0.18 | 1.29 | 0.92 | 0.70 | 0.01 | 1.29 | 0.92 |
| 2015 | -0.35 | 1.20 | 0.88 | 0.20 | -0.45 | 1.20 | 0.88 |
| 2016 | 0.11 | 1.38 | 1.06 | 0.28 | -0.34 | 1.38 | 1.06 |
| 2017 | -0.02 | 0.22 | -0.12 | 1.37 | 0.70 | 0.22 | -0.12 |
| 2018 | -0.47 | -0.57 | -0.89 | 0.22 | -0.51 | -0.57 | -0.89 |
| 2019 | -0.54 | 0.91 | 0.63 | 0.41 | -0.17 | 0.91 | 0.63 |
| 2020 | -0.18 | 2.34 | 2.03 | 1.55 | 0.97 | 2.34 | 2.03 |
| 2021 | -0.00 | 0.29 | -0.05 | 0.63 | -0.02 | 0.29 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 97% of the gross P&L (24% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.01% against 1.24%).
- Against the market: long side 0.78% a year (Sharpe 0.40), short side 0.45% (Sharpe 0.21; positive = its names lagged the market); long share 64%. Raw: long 8.67%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.40% | 0.32 | 0.34 |
| mid | 21% | 0.26% | 0.18 | 0.32 |
| high | 46% | 0.57% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.146% | 11.8% | 336 |
| AVII@2004-01-02 | SRPT | 0.128% | 10.3% | 2328 |
| MNK@2013-07-01 | MNK | 0.121% | 9.8% | 1302 |
| ITCI@2014-01-31 | ITCI | 0.116% | 9.3% | 1595 |
| TDG@2006-03-15 | TDG | 0.101% | 8.1% | 2517 |
| LC@2014-12-11 | LC | -0.097% | -7.8% | 819 |
| UPWK@2018-10-03 | UPWK | 0.095% | 7.6% | 568 |
| MDCO@2004-01-02 |  | 0.085% | 6.9% | 2034 |
| ENPH@2012-03-30 | ENPH | -0.080% | -6.4% | 989 |
| FOSL@2004-01-02 | FOSL | -0.072% | -5.8% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00721 | 199.7% | 1.4408% | 11.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00485 | 193.5% | 0.9390% | 7.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00669 | -81.2% | -0.5434% | -4.4% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00498 | 87.7% | -0.4372% | -3.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00810 | 47.8% | -0.3873% | -3.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00601 | -64.1% | 0.3854% | 3.1% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00674 | 48.3% | 0.3256% | 2.6% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00645 | -49.8% | -0.3209% | -2.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00479 | 66.2% | -0.3174% | -2.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00483 | -62.3% | 0.3011% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 81% of the gross P&L (30% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.91% against 1.06%).
- Against the market: long side 0.42% a year (Sharpe 0.19), short side 0.64% (Sharpe 0.26; positive = its names lagged the market); long share 40%. Raw: long 8.30%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.56% | 0.43 | 0.33 |
| mid | 21% | 0.22% | 0.14 | 0.32 |
| high | 26% | 0.28% | 0.25 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDCA@2004-01-02 | MDCA | 0.115% | 10.8% | 692 |
| GTHX@2017-05-17 | GTHX | 0.105% | 9.9% | 861 |
| LC@2014-12-11 | LC | -0.105% | -9.8% | 819 |
| AVII@2004-01-02 | SRPT | 0.095% | 8.9% | 2328 |
| MDCO@2004-01-02 |  | 0.093% | 8.8% | 2034 |
| KOD@2018-10-04 | KOD | 0.093% | 8.7% | 504 |
| ARVN@2018-09-27 | ARVN | 0.086% | 8.1% | 525 |
| MNK@2013-07-01 | MNK | 0.085% | 8.0% | 1302 |
| SGEN@2004-01-02 | SGEN | 0.077% | 7.3% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.076% | -7.1% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00624 | 199.7% | 1.2456% | 11.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00657 | -62.3% | 0.4094% | 3.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00488 | -81.2% | -0.3960% | -3.7% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00408 | 95.1% | 0.3876% | 3.6% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00802 | 47.8% | -0.3837% | -3.6% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00680 | -49.6% | -0.3373% | -3.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00570 | -49.8% | -0.2836% | -2.7% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00669 | -42.0% | -0.2812% | -2.6% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00525 | -51.4% | -0.2697% | -2.5% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.00707 | -37.9% | -0.2680% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.09 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **23,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
