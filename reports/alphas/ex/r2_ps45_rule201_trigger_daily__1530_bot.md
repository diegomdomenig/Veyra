# r2_ps45_rule201_trigger_daily__1530_bot

__1530, events in the less liquid half only.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 404% / 26% / 237% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0139 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -2.25 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 7.9% |
| cost-model cost a year | 6.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.44% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.61 |
| residual Sharpe after momentum and reversal | -0.06 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.12 |
| rank IC x 100 | -0.08 | -0.19 |
| IC t-stat | -0.36 | -1.14 |
| P&L t-stat, gross, unsmoothed | -1.96 | -1.89 |
| Sharpe, gross, best-net half-life | -0.04 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **-0.06** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.63 | -0.63 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | -0.16 | 0.01 | -0.01 | -0.00 | 0.01 | -0.03 | 0.02 | 0.05 | 0.04 | -0.03 | 0.14 | 0.07 | -0.03 | 0.08 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | -0.63 | -26.94% | 19.81% | 157.2% |
| 2 | -2.62 | -1.35 | -13.99% | 6.56% | 52.0% |
| 5 | -1.95 | -1.01 | -7.61% | 3.41% | 27.1% |
| 10 | -1.25 | -0.54 | -4.18% | 2.13% | 16.9% |
| 20 | -0.73 | -0.19 | -2.26% | 1.44% | 11.4% |
| 40 | -0.49 | -0.05 | -1.50% | 1.10% | 8.7% |
| 60 | -0.44 | -0.04 | -1.37% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.12 | -0.01 | -0.20 | 0.22 | -0.44 | -0.17 | -0.39 | -0.17 | -0.11 | -0.30 | -0.71 | -0.17 | -0.34 | -0.45 | -0.48 | -0.42 | -0.47 | 0.06 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.56 | -1.40 | -1.72 | -0.86 | -3.25 | -1.40 | -1.72 |
| 2013 | 1.00 | -1.35 | -1.68 | -1.68 | -3.37 | -1.35 | -1.68 |
| 2014 | -1.39 | 0.49 | 0.10 | -0.19 | -2.00 | 0.49 | 0.10 |
| 2015 | -0.20 | -0.21 | -0.60 | 0.63 | -1.85 | -0.21 | -0.60 |
| 2016 | 0.51 | 1.82 | 1.39 | 0.44 | -1.83 | 1.82 | 1.39 |
| 2017 | 0.56 | -0.15 | -0.60 | 1.02 | -0.88 | -0.15 | -0.60 |
| 2018 | -0.14 | -0.50 | -0.96 | -2.03 | -4.00 | -0.50 | -0.96 |
| 2019 | -0.20 | 0.64 | 0.22 | -0.18 | -2.17 | 0.64 | 0.22 |
| 2020 | -0.36 | 0.58 | 0.16 | -1.08 | -3.48 | 0.58 | 0.16 |
| 2021 | -0.02 | 0.12 | -0.32 | -1.58 | -2.69 | 0.12 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: 404% of the gross P&L (26% of the absolute contributions); top 10 names: 237%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.12% against -0.11%).
- Against the market: long side -0.44% a year (Sharpe -0.14), short side 0.34% (Sharpe 0.09; positive = its names lagged the market); long share 456%. Raw: long 7.42%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 498% | -0.57% | -0.17 | 0.49 |
| mid | -455% | 0.52% | 0.25 | 0.35 |
| high | 56% | -0.06% | -0.04 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LIVE@2008-02-01 | LIVE | 0.225% | -196.3% | 19 |
| CLN@2004-01-02 | CLSN | -0.209% | 182.4% | 21 |
| NTE@2004-01-02 | NTP | -0.177% | 154.2% | 439 |
| BVSN@2004-01-02 | BVSN | -0.170% | 148.4% | 231 |
| YELL@2004-01-02 | YRCW | 0.170% | -148.3% | 1386 |
| CWEI@2004-01-02 |  | 0.164% | -142.9% | 1340 |
| SPWRA@2008-09-30 | SPWR | -0.161% | 140.7% | 2331 |
| SRNE@2013-10-25 | SRNE | 0.142% | -123.7% | 885 |
| ZONA@2004-01-02 | RPRX | -0.130% | 113.8% | 674 |
| ARWR@2004-09-03 | ARWR | -0.125% | 108.7% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.05148 | 41.2% | -2.1199% | 185.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.02417 | -81.2% | -1.9617% | 171.4% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00635 | 145.0% | -0.9203% | 80.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00806 | 109.7% | -0.8842% | 77.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.01134 | 76.3% | -0.8660% | 75.7% |  |
| 2012-08-03 | ROSG@2007-02-27 | ROSG | 0.04966 | -17.2% | -0.8535% | 74.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00488 | 168.1% | -0.8199% | 71.6% |  |
| 2014-04-04 | ANAC@2010-11-24 | ANAC | -0.07145 | -10.4% | 0.7464% | -65.2% |  |
| 2015-09-28 | QURE@2014-02-05 | QURE | -0.06778 | -10.4% | 0.7027% | -61.4% |  |
| 2018-03-06 | GLYC@2014-01-10 | GLYC | 0.03588 | -17.8% | -0.6399% | 55.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.63

- Top 1% of name-days: 119% of the gross P&L (66% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -5.94% against -6.91%).
- Against the market: long side -9.10% a year (Sharpe -1.12), short side 2.19% (Sharpe 0.22; positive = its names lagged the market); long share 132%. Raw: long -1.55%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | -5.09% | -0.62 | 0.44 |
| mid | 25% | -1.70% | -0.22 | 0.32 |
| high | 2% | -0.11% | -0.08 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | -1.426% | 20.6% | 457 |
| DNJR@2018-03-20 | BTBT | -0.595% | 8.6% | 177 |
| UNXLD@2010-12-10 | UNXL | 0.502% | -7.3% | 339 |
| WATT@2014-03-28 | WATT | -0.472% | 6.8% | 641 |
| GDP@2004-01-02 | GDP | 0.443% | -6.4% | 654 |
| CVM@2004-01-02 | CVM | 0.419% | -6.1% | 445 |
| MGNX@2013-10-10 | MGNX | -0.400% | 5.8% | 1652 |
| LCI@2004-01-02 | LCI | 0.399% | -5.8% | 1532 |
| ALDR@2014-05-08 |  | 0.385% | -5.6% | 1033 |
| MDXG@2013-04-25 | MDXG | -0.369% | 5.3% | 897 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.15387 | 96.0% | -14.7668% | 21.4% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.09966 | 53.7% | -5.3528% | 7.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.04021 | 109.7% | -4.4103% | 6.4% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.11537 | -34.2% | 3.9500% | -5.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04928 | 74.1% | 3.6542% | -5.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.07653 | 45.9% | 3.5134% | -5.1% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.14282 | 21.9% | 3.1298% | -4.5% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | -0.07321 | 40.3% | -2.9511% | 4.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.04112 | -69.2% | 2.8439% | -4.1% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.09459 | -29.8% | -2.8233% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.11 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **46,594**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
