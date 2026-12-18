# r2_nw7_large_move_no_news_reversal__h5

As main, decayed over 5 sessions (variant d).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.76** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.44 / -0.70 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.87 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 1.10% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.62 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.29 | -0.26 |
| residual Sharpe after momentum and reversal | 0.44 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 1.68 | 1.78 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.85 |
| Sharpe, gross, best-net half-life | 0.71 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.37 |
| best-net half-life | 40 | 60 |
| style R² | 0.36 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.76 | **0.44** | -0.03 | 0.35 | 0.28 |
| unsmoothed (h0) | -0.29 | -0.70 | 0.04 | 0.76 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.22 | -0.00 | -0.09 | 0.05 | 0.21 | -0.12 | -0.49 | 0.08 | -0.14 | 0.07 | 0.16 | 0.18 | 0.15 | 0.07 | 0.36 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | -0.29 | -12.14% | 9.98% | 79.2% |
| 2 | -0.91 | 0.08 | -4.44% | 4.60% | 36.5% |
| 5 | -0.42 | 0.29 | -1.72% | 2.66% | 21.1% |
| 10 | -0.12 | 0.49 | -0.36% | 1.66% | 13.1% |
| 20 | 0.27 | 0.76 | 0.68% | 0.99% | 7.9% |
| 40 | 0.30 | 0.71 | 0.69% | 0.68% | 5.4% |
| 60 | 0.30 | 0.68 | 0.65% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.18 | 0.17 | 0.19 | 0.13 | 0.05 | 0.11 | 0.03 | 0.04 | 0.07 | 0.13 | 0.14 | 0.09 | 0.06 | 0.10 | 0.11 | 0.10 | 0.07 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.66 | -0.04 | 1.61 | -0.32 | 0.49 | -0.07 |
| 2013 | 0.02 | -0.97 | -1.77 | -2.23 | -4.77 | -1.09 | -1.72 |
| 2014 | -0.28 | -0.03 | -0.67 | -1.93 | -3.50 | -0.15 | -0.65 |
| 2015 | 0.09 | 0.93 | 0.35 | 1.22 | -0.46 | 1.11 | 0.63 |
| 2016 | 0.20 | 0.89 | 0.21 | 0.43 | -1.26 | 0.85 | 0.27 |
| 2017 | 0.08 | 0.16 | -0.48 | -1.61 | -3.29 | 0.67 | 0.13 |
| 2018 | 0.37 | 1.23 | 0.43 | 1.43 | -0.46 | 1.27 | 0.63 |
| 2019 | -0.11 | 1.31 | 0.75 | -1.70 | -3.10 | 1.20 | 0.69 |
| 2020 | 0.08 | 0.72 | 0.49 | -0.04 | -0.96 | 0.73 | 0.53 |
| 2021 | 0.25 | 2.93 | 2.43 | 0.00 | -1.36 | 2.44 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.76

- Top 1% of name-days: 15% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.10% against 1.92%).
- Against the market: long side 0.67% a year (Sharpe 0.38), short side 1.26% (Sharpe 0.82; positive = its names lagged the market); long share 35%. Raw: long 8.53%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.24% | 0.17 | 0.39 |
| mid | 61% | 1.17% | 0.88 | 0.35 |
| high | 27% | 0.51% | 0.51 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | 0.058% | 3.0% | 2057 |
| PBYI@2012-10-19 | PBYI | -0.058% | -3.0% | 1704 |
| BTE@2006-03-27 | BTE | -0.051% | -2.7% | 943 |
| AT@2010-07-23 | AT | -0.050% | -2.6% | 311 |
| HGO@2006-07-26 | HUSA | 0.046% | 2.4% | 83 |
| I@2013-04-18 | I | -0.046% | -2.4% | 58 |
| ZGNX@2010-11-23 | ZGNX | -0.044% | -2.3% | 1574 |
| TMSTw@2014-06-19 | TMST | 0.043% | 2.2% | 1174 |
| TGH@2007-10-10 | TGH | 0.042% | 2.2% | 2517 |
| SSW@2005-08-09 | ATCO | 0.042% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00306 | 172.2% | -0.5275% | -2.7% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01142 | 41.2% | -0.4703% | -2.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00448 | 95.9% | 0.4295% | 2.2% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | 0.01345 | -26.9% | -0.3617% | -1.9% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00456 | -69.3% | -0.3159% | -1.6% |  |
| 2017-03-14 | ADPT@2014-06-25 | ADPT | 0.00820 | -36.2% | -0.2968% | -1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00343 | 85.3% | -0.2929% | -1.5% |  |
| 2019-12-12 | CLVS@2011-11-16 | CLVS | 0.01917 | 14.6% | 0.2797% | 1.5% |  |
| 2019-12-10 | CLVS@2011-11-16 | CLVS | 0.01941 | 13.0% | 0.2519% | 1.3% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00496 | 50.6% | 0.2509% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 223% of the gross P&L (16% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -1.03% against -1.91%).
- Against the market: long side -1.89% a year (Sharpe -0.38), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 102%. Raw: long 4.99%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -1.76% | -0.37 | 0.40 |
| mid | 21% | -0.40% | -0.10 | 0.33 |
| high | -13% | 0.25% | 0.10 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.391% | 20.4% | 94 |
| AVN@2004-01-02 | AVNR | -0.321% | 16.8% | 5 |
| LGND@2004-01-02 | LGND | -0.254% | 13.3% | 133 |
| HIIQ@2013-02-08 | BFYT | 0.244% | -12.7% | 25 |
| PCRX@2011-02-03 | PCRX | -0.242% | 12.6% | 119 |
| CRC@2014-12-01 | CRC | 0.233% | -12.2% | 82 |
| ITCI@2014-01-31 | ITCI | 0.232% | -12.1% | 89 |
| OSG@2004-01-02 | OSG | -0.230% | 12.0% | 24 |
| ZOES@2014-04-11 | ZOES | -0.212% | 11.1% | 47 |
| ALEC@2019-02-07 | ALEC | 0.194% | -10.1% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.08608 | -46.8% | -4.0304% | 21.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.03873 | 85.3% | -3.3040% | 17.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.02842 | -63.6% | 1.8075% | -9.5% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.04456 | -40.2% | -1.7922% | 9.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.02328 | 71.6% | -1.6665% | 8.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.03157 | -50.7% | -1.6009% | 8.4% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | 0.05729 | -26.9% | -1.5409% | 8.1% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.02569 | -57.4% | -1.4747% | 7.7% |  |
| 2020-08-07 | TDCw@2007-09-12 | TDC | 0.07821 | 18.8% | 1.4704% | -7.7% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.05084 | -27.8% | 1.4126% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.12 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **52,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
