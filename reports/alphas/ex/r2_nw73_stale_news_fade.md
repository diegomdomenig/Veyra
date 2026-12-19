# r2_nw73_stale_news_fade

Fade moves on stale news: -z[k] (industry-adjusted move over sigma63) x ST[k], the mean token overlap of the day's non-LIST articles (title + teaser) with the company's 10 previous articles within 30 days, on sessions with |z| >= 0.75 and no NARROW earnings article on k or k-1; decayed over rows k+1 .. k+5 (variant a).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.07 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.29 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 25% / -37% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.30% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.29 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.05 | 0.08 |
| residual Sharpe after momentum and reversal | 0.07 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.29 |
| rank IC x 100 | 0.03 | 0.06 |
| IC t-stat | 0.64 | 0.95 |
| P&L t-stat, gross, unsmoothed | 0.16 | 0.24 |
| Sharpe, gross, best-net half-life | 0.12 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.31 | **0.07** | -0.12 | 0.28 | 0.25 |
| unsmoothed (h0) | 0.05 | -0.36 | -0.03 | 0.60 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | 0.02 | -0.12 | 0.06 | 0.14 | -0.49 | -0.23 | -0.21 | -0.25 | 0.25 | 0.28 | 0.20 | 0.22 | -0.17 | 0.43 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 0.05 | -9.75% | 9.74% | 77.3% |
| 2 | -1.43 | 0.01 | -4.93% | 4.70% | 37.3% |
| 5 | -0.90 | 0.20 | -2.48% | 2.79% | 22.2% |
| 10 | -0.53 | 0.31 | -1.27% | 1.78% | 14.1% |
| 20 | -0.36 | 0.27 | -0.79% | 1.15% | 9.1% |
| 40 | -0.35 | 0.14 | -0.75% | 0.80% | 6.4% |
| 60 | -0.32 | 0.12 | -0.69% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.03 | -0.02 | 0.01 | -0.02 | 0.03 | 0.03 | 0.07 | 0.01 | -0.00 | -0.05 | -0.06 | -0.01 | -0.03 | -0.02 | -0.05 | -0.06 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.09 | -1.01 | 0.71 | -1.71 | -0.03 | -0.51 |
| 2013 | -0.12 | -0.19 | -1.40 | -0.42 | -3.66 | -0.29 | -0.84 |
| 2014 | 0.19 | 0.63 | -0.44 | -0.88 | -3.83 | 0.47 | -0.09 |
| 2015 | -0.08 | -0.83 | -1.70 | -0.02 | -2.04 | -1.24 | -1.68 |
| 2016 | 0.14 | 1.74 | 0.84 | 0.68 | -1.48 | 2.78 | 2.31 |
| 2017 | -0.03 | -1.10 | -2.02 | -1.38 | -3.74 | -2.29 | -2.79 |
| 2018 | 0.01 | 0.50 | -0.49 | 0.34 | -2.26 | -0.08 | -0.54 |
| 2019 | 0.05 | 0.52 | -0.39 | -0.16 | -2.54 | 0.26 | -0.22 |
| 2020 | 0.26 | 0.99 | 0.50 | 1.48 | 0.10 | 0.87 | 0.58 |
| 2021 | 0.10 | 0.22 | -0.61 | -0.86 | -2.69 | -0.08 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.31

- Top 1% of name-days: 62% of the gross P&L (25% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.68% against 0.76%).
- Against the market: long side 0.09% a year (Sharpe 0.04), short side 0.66% (Sharpe 0.35; positive = its names lagged the market); long share 12%. Raw: long 7.96%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.05% | -0.05 | 0.19 |
| mid | -14% | -0.10% | -0.08 | 0.31 |
| high | 120% | 0.91% | 0.60 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.097% | -12.8% | 650 |
| GMCR@2004-01-02 |  | 0.075% | 9.8% | 1068 |
| MDCO@2004-01-02 |  | -0.070% | -9.2% | 2034 |
| FOLD@2007-05-31 | FOLD | -0.066% | -8.8% | 1783 |
| OIS@2004-01-02 | OIS | -0.064% | -8.5% | 2075 |
| DVAX@2004-02-19 | DVAX | -0.064% | -8.4% | 970 |
| NLNK@2011-11-11 | NLNK | 0.057% | 7.5% | 1048 |
| MMR@2004-01-02 |  | 0.056% | 7.4% | 375 |
| TGI@2004-01-02 | TGI | -0.055% | -7.3% | 2517 |
| MRTX@2013-07-15 | MRTX | -0.055% | -7.2% | 1002 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00765 | 71.9% | 0.5504% | 7.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00586 | 87.0% | 0.5096% | 6.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00958 | 51.7% | 0.4953% | 6.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00644 | 74.6% | 0.4800% | 6.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00572 | -82.8% | 0.4741% | 6.3% | yes |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | 0.02897 | 13.2% | 0.3833% | 5.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.03363 | 11.2% | -0.3759% | -5.0% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00773 | 41.7% | -0.3219% | -4.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.01441 | -21.1% | -0.3034% | -4.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00583 | 51.7% | -0.3012% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 121% of the gross P&L (16% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.25%).
- Against the market: long side -0.17% a year (Sharpe -0.05), short side 0.41% (Sharpe 0.11; positive = its names lagged the market); long share -73%. Raw: long 7.70%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | -0.15% | -0.07 | 0.16 |
| mid | 16% | 0.04% | 0.01 | 0.28 |
| high | 146% | 0.36% | 0.12 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.229% | -92.5% | 340 |
| HRTX@2014-01-23 | HRTX | 0.204% | 82.5% | 151 |
| VVUS@2004-01-02 | VVUS | 0.178% | 72.0% | 190 |
| TLRY@2018-07-19 | TLRY | 0.170% | 68.5% | 109 |
| GBT@2015-08-12 | GBT | 0.168% | 67.7% | 254 |
| INSY@2013-05-02 | INSY | -0.161% | -65.0% | 252 |
| JCP@2004-01-02 | JCP | -0.152% | -61.4% | 564 |
| AVII@2004-01-02 | SRPT | 0.141% | 56.9% | 619 |
| PBYI@2012-10-19 | PBYI | -0.138% | -55.8% | 272 |
| ICPT@2012-10-11 | ICPT | 0.138% | 55.6% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02236 | 77.5% | 1.7335% | 70.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01623 | 95.2% | -1.5454% | -62.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.02410 | 52.9% | 1.2751% | 51.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01703 | -61.9% | -1.0553% | -42.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.01916 | -50.7% | 0.9718% | 39.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01889 | -49.7% | 0.9382% | 37.9% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | -0.04916 | 18.7% | -0.9170% | -37.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00983 | 92.7% | -0.9111% | -36.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.01654 | -54.2% | -0.8961% | -36.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01192 | 73.9% | 0.8800% | 35.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.02 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **83,309**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
