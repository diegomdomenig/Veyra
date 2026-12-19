# r2_nw73_stale_news_fade__z2

As main on large moves only, |z[k]| >= 2.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.42 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 30% / 9% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | -0.0026 / -0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.45% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.39 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.03 |
| residual Sharpe after momentum and reversal | 0.25 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.43 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.49 | -0.37 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.10 |
| Sharpe, gross, best-net half-life | 0.36 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.37 | **0.25** | -0.14 | 0.22 | 0.13 |
| unsmoothed (h0) | -0.07 | -0.25 | -0.08 | 0.63 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.27 | 0.03 | -0.11 | 0.02 | 0.12 | -0.31 | -0.23 | -0.13 | -0.13 | 0.15 | 0.21 | 0.12 | 0.18 | -0.07 | 0.25 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.07 | -11.13% | 10.24% | 81.2% |
| 2 | -0.96 | -0.21 | -6.35% | 4.73% | 37.6% |
| 5 | -0.53 | 0.08 | -2.54% | 2.67% | 21.2% |
| 10 | -0.22 | 0.30 | -0.79% | 1.61% | 12.8% |
| 20 | -0.06 | 0.37 | -0.17% | 1.00% | 8.0% |
| 40 | -0.01 | 0.36 | -0.03% | 0.69% | 5.4% |
| 60 | 0.01 | 0.36 | 0.03% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.01 | -0.02 | -0.04 | 0.00 | 0.12 | 0.11 | 0.07 | 0.09 | 0.04 | 0.03 | -0.02 | -0.02 | 0.02 | 0.03 | 0.06 | 0.15 | 0.15 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.22 | -0.74 | 0.27 | -0.81 | 0.35 | -0.03 |
| 2013 | -0.22 | -0.39 | -0.99 | -0.61 | -2.15 | 0.13 | -0.33 |
| 2014 | 0.06 | 1.03 | 0.54 | -0.48 | -1.96 | 0.81 | 0.41 |
| 2015 | -0.04 | 0.12 | -0.37 | 0.79 | -0.39 | -0.30 | -0.67 |
| 2016 | 0.03 | 1.02 | 0.59 | -0.91 | -2.03 | 1.76 | 1.40 |
| 2017 | -0.07 | -1.23 | -1.69 | -1.68 | -2.80 | -1.37 | -1.74 |
| 2018 | 0.17 | 0.76 | 0.32 | 1.64 | 0.27 | 0.14 | -0.24 |
| 2019 | -0.12 | 0.02 | -0.41 | -0.52 | -1.64 | -0.16 | -0.51 |
| 2020 | 0.16 | 1.03 | 0.75 | 0.24 | -0.59 | 0.90 | 0.65 |
| 2021 | -0.16 | 0.84 | 0.47 | 0.37 | -0.34 | 0.83 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.37

- Top 1% of name-days: 42% of the gross P&L (30% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.17% against 1.08%).
- Against the market: long side 0.50% a year (Sharpe 0.19), short side 0.56% (Sharpe 0.23; positive = its names lagged the market); long share 47%. Raw: long 8.38%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.05% | -0.04 | 0.21 |
| mid | 4% | 0.05% | 0.03 | 0.33 |
| high | 101% | 1.08% | 0.61 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.156% | 14.5% | 1847 |
| DVAX@2004-02-19 | DVAX | -0.116% | -10.7% | 790 |
| TXMD@2013-04-23 | TXMD | 0.114% | 10.6% | 624 |
| FCEL@2004-01-02 | FCEL | 0.108% | 10.0% | 271 |
| MDCO@2004-01-02 |  | -0.095% | -8.8% | 2034 |
| HRTX@2014-01-23 | HRTX | 0.090% | 8.4% | 1579 |
| FANG@2012-10-12 | FANG | -0.090% | -8.3% | 2021 |
| VUZI@2015-01-28 | VUZI | 0.089% | 8.2% | 209 |
| MRTX@2013-07-15 | MRTX | -0.082% | -7.6% | 936 |
| COUP@2016-10-06 | COUP | -0.080% | -7.4% | 1020 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.07217 | 13.2% | 0.9548% | 8.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00292 | 295.4% | 0.8638% | 8.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.03938 | -21.1% | -0.8291% | -7.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00888 | -92.8% | -0.8233% | -7.6% | yes |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.05139 | 11.2% | -0.5744% | -5.3% |  |
| 2018-06-06 | TXMD@2013-04-23 | TXMD | 0.06197 | 9.1% | 0.5642% | 5.2% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01243 | -44.4% | -0.5523% | -5.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00520 | 103.9% | -0.5406% | -5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00405 | 130.4% | 0.5282% | 4.9% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | -0.04388 | -11.3% | 0.4946% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -372% of the gross P&L (16% of the absolute contributions); top 10 names: -401%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -1.52% against -0.66%).
- Against the market: long side -2.84% a year (Sharpe -0.38), short side 2.14% (Sharpe 0.29; positive = its names lagged the market); long share 406%. Raw: long 3.57%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.33% | -0.07 | 0.19 |
| mid | 168% | -1.11% | -0.17 | 0.30 |
| high | -118% | 0.78% | 0.13 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | 0.859% | -129.5% | 80 |
| VVUS@2004-01-02 | VVUS | 0.690% | -104.0% | 58 |
| TLRY@2018-07-19 | TLRY | 0.663% | -100.0% | 47 |
| GBT@2015-08-12 | GBT | 0.523% | -78.8% | 140 |
| PBYI@2012-10-19 | PBYI | -0.468% | 70.5% | 121 |
| APPY@2007-08-28 | RIOT | 0.442% | -66.7% | 15 |
| ESPR@2013-06-26 | ESPR | -0.428% | 64.5% | 112 |
| VIR@2019-10-11 | VIR | 0.365% | -55.0% | 49 |
| AVII@2004-01-02 | SRPT | 0.339% | -51.1% | 225 |
| CCXI@2012-02-08 | CCXI | -0.326% | 49.1% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.08094 | 77.5% | 6.2757% | -94.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.08606 | -49.7% | 4.2756% | -64.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.06441 | -61.9% | -3.9902% | 60.2% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | -0.08377 | -43.0% | 3.6035% | -54.4% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.10813 | 32.9% | 3.5564% | -53.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.04706 | 73.9% | 3.4757% | -52.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02424 | 134.8% | -3.2678% | 49.3% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | -0.11290 | -28.7% | 3.2453% | -49.0% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | -0.12462 | -23.5% | 2.9278% | -44.2% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | -0.09164 | 29.7% | -2.7191% | 41.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.07 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **84,009**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
