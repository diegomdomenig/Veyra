# r2_nw4_overnight_news_gap_drift__dayonly_1530_z2_h5

Contrast for __ox_1530_z2_h5: the article came only after the open (a non-LIST article known by 15:30 of t, none in the OVN slot).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.30 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.08 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -916% / 20% / -1159% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.0% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 0.41% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.04 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | -0.23 | -0.36 |
| residual Sharpe after momentum and reversal | 0.30 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.03 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -0.45 | -0.42 |
| P&L t-stat, gross, unsmoothed | -0.75 | -1.05 |
| Sharpe, gross, best-net half-life | -0.01 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.03 |
| best-net half-life | 2 | 10 |
| style R² | 0.16 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.01 | **0.30** | -0.05 | -0.38 | 0.12 |
| unsmoothed (h0) | -0.23 | 0.09 | -0.05 | -0.40 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.10 | -0.05 | 0.01 | -0.02 | -0.07 | -0.06 | 0.38 | -0.05 | 0.07 | 0.03 | -0.06 | -0.06 | -0.04 | -0.01 | 0.16 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.23 | -1.44% | 0.51% | 4.0% |
| 2 | -0.11 | -0.01 | -0.43% | 0.38% | 3.0% |
| 5 | -0.31 | -0.22 | -1.26% | 0.33% | 2.6% |
| 10 | -0.36 | -0.28 | -1.59% | 0.33% | 2.6% |
| 20 | -0.21 | -0.12 | -0.93% | 0.33% | 2.6% |
| 40 | -0.22 | -0.11 | -0.97% | 0.36% | 2.9% |
| 60 | -0.19 | -0.08 | -0.79% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.26 | -0.24 | -0.30 | -0.20 | -0.50 | -0.06 | -0.08 | 0.04 | -0.16 | -0.27 | 0.03 | 0.11 | -0.07 | 0.15 | 0.01 | -0.13 | -0.08 | -0.06 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.96 | 0.81 | -0.04 | -0.22 | 0.96 | 0.81 |
| 2013 | -0.10 | -1.34 | -1.41 | 0.38 | -0.28 | -1.34 | -1.41 |
| 2014 | 0.48 | 1.35 | 1.13 | 0.22 | -0.03 | 1.35 | 1.13 |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | -0.82 | 0.71 | 0.48 | -0.63 | -0.98 | 0.71 | 0.48 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -1.37 | -0.46 | -0.58 | -0.99 | -1.13 | -0.46 | -0.58 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | -0.39 | -1.07 | -1.18 | -0.61 | -0.77 | -1.07 | -1.18 |
| 2021 | -0.22 | 0.39 | 0.33 | -0.84 | -0.94 | 0.39 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.01

- Top 1% of name-days: -916% of the gross P&L (20% of the absolute contributions); top 10 names: -1159%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.27% against -0.03%).
- Against the market: long side -0.46% a year (Sharpe -0.16), short side 0.41% (Sharpe 0.13; positive = its names lagged the market); long share 983%. Raw: long 0.19%, short -0.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -516% | 0.18% | 0.10 | 0.01 |
| mid | 42% | -0.01% | -0.00 | 0.02 |
| high | 574% | -0.20% | -0.09 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.573% | -1641.6% | 10 |
| RETA@2016-05-26 | RETA | 0.486% | -1392.2% | 5 |
| AFFY@2006-12-15 | AFFY | -0.395% | 1131.6% | 5 |
| FSLR@2006-11-17 | FSLR | -0.212% | 606.3% | 10 |
| MGNX@2013-10-10 | MGNX | -0.199% | 570.4% | 36 |
| TROX@2012-06-18 | TROX | 0.194% | -556.9% | 6 |
| IMMU@2004-01-02 | IMMU | -0.189% | 542.4% | 12 |
| CVM@2004-01-02 | CVM | -0.181% | 518.5% | 36 |
| ONNN@2004-01-02 | ON | 0.165% | -474.0% | 24 |
| ALK@2004-01-02 | ALK | 0.162% | -463.7% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-09 | RETA@2016-05-26 | RETA | -0.10328 | -46.5% | 4.8036% | -1378.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.05288 | -85.4% | -4.5131% | 1294.6% | yes |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | 0.11802 | 25.3% | 2.9830% | -855.7% |  |
| 2014-10-15 | NLNK@2011-11-11 | NLNK | 0.15346 | 16.5% | 2.5378% | -728.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.04522 | 51.2% | -2.3174% | 664.8% |  |
| 2020-03-02 | CVM@2004-01-02 | CVM | -0.12793 | 14.4% | -1.8426% | 528.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01823 | 99.8% | -1.8193% | 521.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02976 | -51.9% | 1.5430% | -442.6% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.07053 | -21.1% | -1.4848% | 425.9% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.03673 | -37.2% | 1.3668% | -392.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 110% of the gross P&L (14% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.41% against -0.93%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side -0.97% (Sharpe -0.30; positive = its names lagged the market); long share -3%. Raw: long 0.82%, short -1.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.12% | -0.07 | 0.01 |
| mid | 8% | -0.08% | -0.03 | 0.01 |
| high | 79% | -0.73% | -0.27 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | -0.508% | 54.8% | 1 |
| NLNK@2011-11-11 | NLNK | 0.432% | -46.6% | 4 |
| IMMU@2004-01-02 | IMMU | -0.353% | 38.0% | 5 |
| GBX@2004-01-02 | GBX | -0.226% | 24.3% | 5 |
| RIMM@2004-01-02 | BB | -0.213% | 23.0% | 3 |
| CVM@2004-01-02 | CVM | -0.204% | 22.0% | 9 |
| ALK@2004-01-02 | ALK | 0.197% | -21.2% | 22 |
| MUR@2004-01-02 | MUR | -0.166% | 17.9% | 5 |
| APYw@2018-04-27 | APY | 0.151% | -16.2% | 10 |
| MGG@2004-01-02 | MGM | 0.144% | -15.5% | 17 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.09906 | 51.2% | -5.0767% | 54.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.03682 | 99.8% | -3.6737% | 39.6% |  |
| 2014-10-15 | NLNK@2011-11-11 | NLNK | 0.15346 | 16.5% | 2.5378% | -27.4% |  |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | 0.09962 | 25.3% | 2.5179% | -27.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.09498 | -21.1% | -1.9996% | 21.6% |  |
| 2020-03-02 | CVM@2004-01-02 | CVM | -0.13437 | 14.4% | -1.9354% | 20.9% |  |
| 2020-04-07 | GBX@2004-01-02 | GBX | -0.08745 | 17.0% | -1.4860% | 16.0% |  |
| 2014-10-22 | OCN@2004-01-02 | OCN | -0.11722 | -11.4% | 1.3316% | -14.4% |  |
| 2014-10-21 | TRN@2004-01-02 | TRN | -0.15188 | 8.4% | -1.2773% | 13.8% |  |
| 2020-03-10 | SABR@2014-04-17 | SABR | -0.07565 | 16.4% | -1.2385% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **45,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
