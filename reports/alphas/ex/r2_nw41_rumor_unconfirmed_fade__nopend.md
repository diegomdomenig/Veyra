# r2_nw41_rumor_unconfirmed_fade__nopend

As main, events with a confirmation known in the 63 rows before k dropped (a rumour about a name with an announced deal).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.38 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.57 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -149% / 29% / -102% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0084 / -1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.76% / 1.98% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.48 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.15 | 0.20 |
| residual Sharpe after momentum and reversal | 0.38 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.63 |
| rank IC x 100 | -0.11 | -0.02 |
| IC t-stat | -0.61 | -0.10 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.62 |
| Sharpe, gross, best-net half-life | 0.42 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.10 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.42 | **0.38** | -0.02 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.06 | -0.01 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.15 | -0.05 | 0.05 | -0.04 | -0.18 | -0.01 | -0.09 | 0.06 | -0.06 | 0.04 | 0.07 | 0.09 | 0.01 | -0.00 | 0.10 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.15 | -1.78% | 2.21% | 17.5% |
| 2 | -0.15 | 0.24 | -0.63% | 1.41% | 11.2% |
| 5 | -0.00 | 0.35 | -0.01% | 1.08% | 8.6% |
| 10 | 0.09 | 0.42 | 0.30% | 0.82% | 6.5% |
| 20 | 0.13 | 0.42 | 0.37% | 0.60% | 4.8% |
| 40 | 0.04 | 0.30 | 0.09% | 0.46% | 3.7% |
| 60 | -0.05 | 0.21 | -0.13% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.13 | -0.18 | -0.13 | -0.14 | -0.15 | -0.10 | -0.12 | -0.16 | -0.24 | -0.25 | -0.28 | -0.25 | -0.30 | -0.32 | -0.26 | -0.28 | -0.33 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.80 | 1.19 | 0.91 | 1.68 | 1.10 | 1.19 | 0.91 |
| 2013 | -0.50 | -0.37 | -0.67 | 0.23 | -0.37 | -0.37 | -0.67 |
| 2014 | -0.14 | 1.71 | 1.38 | 2.34 | 1.65 | 1.71 | 1.38 |
| 2015 | -0.09 | 1.29 | 0.88 | -0.62 | -1.37 | 1.29 | 0.88 |
| 2016 | -0.43 | 0.91 | 0.58 | -0.31 | -1.01 | 0.91 | 0.58 |
| 2017 | 0.63 | 1.53 | 1.15 | 0.62 | -0.12 | 1.53 | 1.15 |
| 2018 | 0.46 | -0.22 | -0.59 | -0.97 | -1.77 | -0.22 | -0.59 |
| 2019 | 0.47 | 1.21 | 0.86 | 1.50 | 0.81 | 1.21 | 0.86 |
| 2020 | 0.30 | -0.28 | -0.56 | 0.18 | -0.32 | -0.28 | -0.56 |
| 2021 | -1.10 | -0.87 | -1.05 | -1.26 | -1.55 | -0.87 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.42

- Top 1% of name-days: -149% of the gross P&L (29% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.54% against 1.22%).
- Against the market: long side -0.76% a year (Sharpe -0.40), short side 1.98% (Sharpe 0.60; positive = its names lagged the market); long share -62%. Raw: long 7.10%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.64% | -0.56 | 0.19 |
| mid | 108% | 1.32% | 0.78 | 0.28 |
| high | 44% | 0.54% | 0.21 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.512% | -42.0% | 2517 |
| GME@2004-01-02 | GME | -0.321% | -26.3% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.195% | -16.0% | 2517 |
| FB@2012-05-18 | FB | -0.195% | -16.0% | 2162 |
| AAPL@2004-01-02 | AAPL | -0.163% | -13.4% | 2517 |
| RIMM@2004-01-02 | BB | 0.155% | 12.7% | 2307 |
| MRNA@2018-12-07 | MRNA | -0.140% | -11.5% | 525 |
| AMC@2013-12-18 | AMC | -0.134% | -11.0% | 1491 |
| SOLR@2008-07-24 |  | 0.129% | 10.6% | 506 |
| JCP@2004-01-02 | JCP | 0.129% | 10.6% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01151 | 103.9% | -1.1967% | -9.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00814 | 112.4% | -0.9147% | -7.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01649 | 52.7% | -0.8688% | -7.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00893 | 95.2% | -0.8499% | -7.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00585 | 134.8% | -0.7891% | -6.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01826 | -41.2% | 0.7524% | 6.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01156 | 64.9% | -0.7500% | -6.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00757 | 97.6% | -0.7387% | -6.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01080 | -62.9% | 0.6795% | 5.6% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.01100 | 51.3% | -0.5641% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -551% of the gross P&L (43% of the absolute contributions); top 10 names: -250%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.67% against 0.67%).
- Against the market: long side -0.29% a year (Sharpe -0.15), short side 0.96% (Sharpe 0.19; positive = its names lagged the market); long share -43%. Raw: long 7.51%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -101% | -0.68% | -0.39 | 0.19 |
| mid | 141% | 0.95% | 0.41 | 0.27 |
| high | 59% | 0.40% | 0.10 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.947% | -141.0% | 2272 |
| TSLA@2010-06-29 | TSLA | -0.371% | -55.3% | 2504 |
| PLUG@2004-01-02 | PLUG | -0.364% | -54.2% | 429 |
| LEAP@2005-06-29 |  | -0.278% | -41.4% | 564 |
| AMC@2013-12-18 | AMC | -0.222% | -33.0% | 1478 |
| SOLR@2008-07-24 |  | 0.203% | 30.3% | 506 |
| SNAP@2017-03-02 | SNAP | -0.180% | -26.8% | 954 |
| HOME@2016-08-04 |  | 0.173% | 25.8% | 657 |
| CLVS@2011-11-16 | CLVS | 0.156% | 23.2% | 1900 |
| RIMM@2004-01-02 | BB | 0.152% | 22.6% | 2294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02007 | 134.8% | -2.7058% | -40.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02215 | 112.4% | -2.4899% | -37.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02408 | 92.7% | -2.2320% | -33.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02614 | 73.9% | -1.9309% | -28.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01751 | 103.9% | -1.8202% | -27.1% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.03020 | 51.1% | -1.5426% | -23.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01353 | 95.2% | -1.2887% | -19.2% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.05726 | 22.3% | -1.2783% | -19.0% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.03624 | 35.1% | -1.2725% | -19.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.02386 | 52.7% | -1.2575% | -18.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.38 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **79,585**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
