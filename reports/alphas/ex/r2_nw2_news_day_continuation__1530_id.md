# r2_nw2_news_day_continuation__1530_id

[1530] as __1530 scoring the intraday part: the open -> 15:30 move of t (row t), then the open -> close move zi[t] (later rows), each over its own sigma63.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.73 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 23% / 50% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 1.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.65 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | 0.45 | 0.65 |
| residual Sharpe after momentum and reversal | 0.73 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.62 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.71 | 0.97 |
| P&L t-stat, gross, unsmoothed | 1.46 | 2.08 |
| Sharpe, gross, best-net half-life | 0.64 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.01 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.64 | **0.73** | 0.11 | -0.11 | 0.09 |
| unsmoothed (h0) | 0.45 | 0.65 | 0.02 | -0.49 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | -0.04 | 0.09 | -0.07 | -0.12 | 0.22 | 0.17 | 0.10 | 0.16 | -0.10 | -0.10 | -0.05 | -0.07 | 0.05 | 0.12 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.45 | -6.99% | 10.26% | 81.4% |
| 2 | -0.47 | 0.53 | -2.37% | 4.79% | 38.0% |
| 5 | -0.22 | 0.59 | -0.83% | 2.77% | 22.0% |
| 10 | -0.08 | 0.59 | -0.25% | 1.71% | 13.6% |
| 20 | 0.07 | 0.62 | 0.16% | 1.07% | 8.5% |
| 40 | 0.17 | 0.64 | 0.37% | 0.73% | 5.8% |
| 60 | 0.15 | 0.57 | 0.31% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.00 | -0.02 | 0.06 | 0.08 | 0.02 | 0.09 | 0.02 | 0.03 | 0.06 | 0.02 | 0.01 | 0.01 | 0.04 | 0.02 | 0.04 | 0.02 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.36 | -0.30 | -1.14 | -2.62 | 0.36 | -0.30 |
| 2013 | -0.10 | 0.11 | -0.53 | 0.39 | -1.50 | 0.11 | -0.53 |
| 2014 | 0.02 | 0.32 | -0.15 | -0.98 | -2.78 | 0.32 | -0.15 |
| 2015 | 0.06 | -0.67 | -1.19 | 0.98 | -0.58 | -0.67 | -1.19 |
| 2016 | -0.15 | 0.68 | 0.16 | 0.37 | -0.92 | 0.68 | 0.16 |
| 2017 | 0.17 | 0.36 | -0.16 | 2.10 | 0.46 | 0.36 | -0.16 |
| 2018 | 0.07 | 1.85 | 1.37 | -0.37 | -2.02 | 1.85 | 1.37 |
| 2019 | 0.04 | 1.32 | 0.90 | 1.42 | 0.15 | 1.32 | 0.90 |
| 2020 | 0.11 | 0.71 | 0.37 | 0.76 | -0.15 | 0.71 | 0.37 |
| 2021 | 0.10 | 0.89 | 0.49 | 0.53 | -0.54 | 0.89 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.64

- Top 1% of name-days: 42% of the gross P&L (23% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.20% against 1.35%).
- Against the market: long side 0.27% a year (Sharpe 0.13), short side 1.06% (Sharpe 0.50; positive = its names lagged the market); long share 20%. Raw: long 8.15%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.60% | 0.48 | 0.26 |
| mid | 50% | 0.67% | 0.49 | 0.33 |
| high | 6% | 0.08% | 0.07 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.139% | 10.3% | 1258 |
| ITCI@2014-01-31 | ITCI | -0.111% | -8.3% | 1594 |
| CLVS@2011-11-16 | CLVS | 0.096% | 7.1% | 1853 |
| TXG@2019-09-12 | TXG | 0.089% | 6.6% | 331 |
| PLUG@2004-01-02 | PLUG | 0.084% | 6.3% | 403 |
| EROS@2013-11-13 | EROS | 0.084% | 6.2% | 867 |
| VRX@2004-01-02 | BHC | 0.080% | 5.9% | 2517 |
| RETA@2016-05-26 | RETA | 0.074% | 5.5% | 754 |
| SGMS@2004-01-02 | SGMS | 0.072% | 5.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.068% | 5.0% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01432 | 61.6% | 0.8822% | 6.6% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.03093 | -22.6% | 0.6976% | 5.2% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.02230 | -30.0% | -0.6686% | -5.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01018 | 64.4% | 0.6555% | 4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00208 | 295.4% | -0.6150% | -4.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00487 | 103.9% | 0.5054% | 3.8% |  |
| 2014-01-13 | ICPT@2012-10-11 | ICPT | 0.02216 | -18.3% | -0.4049% | -3.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00432 | -86.4% | -0.3731% | -2.8% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00475 | -75.9% | 0.3606% | 2.7% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.00569 | 58.5% | 0.3328% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 64% of the gross P&L (17% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 3.40% against 3.52%).
- Against the market: long side 1.08% a year (Sharpe 0.18), short side 2.42% (Sharpe 0.40; positive = its names lagged the market); long share 31%. Raw: long 8.98%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.40% | 0.53 | 0.23 |
| mid | 79% | 2.77% | 0.54 | 0.30 |
| high | -47% | -1.65% | -0.40 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.702% | 19.9% | 51 |
| AVII@2004-01-02 | SRPT | -0.606% | -17.2% | 386 |
| EBS@2006-11-15 | EBS | 0.528% | 15.0% | 277 |
| MRNA@2018-12-07 | MRNA | 0.393% | 11.2% | 258 |
| ARCT@2017-11-16 | ARCT | 0.368% | 10.4% | 30 |
| ICPT@2012-10-11 | ICPT | 0.356% | 10.1% | 204 |
| VVUS@2004-01-02 | VVUS | -0.353% | -10.0% | 128 |
| VNDA@2006-04-12 | VNDA | 0.328% | 9.3% | 168 |
| CCXI@2012-02-08 | CCXI | 0.326% | 9.3% | 33 |
| MNK@2013-07-01 | MNK | 0.311% | 8.8% | 264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.05845 | 68.1% | 3.9781% | 11.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04362 | 77.5% | -3.3817% | -9.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.05402 | -61.9% | 3.3463% | 9.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04803 | 57.0% | 2.7374% | 7.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03670 | 73.9% | -2.7105% | -7.7% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.04109 | -62.8% | 2.5815% | 7.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.02108 | 121.7% | -2.5642% | -7.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03647 | 61.6% | 2.2469% | 6.4% |  |
| 2019-09-04 | EBS@2006-11-15 | EBS | 0.18841 | 11.7% | 2.2021% | 6.3% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.07718 | 28.3% | -2.1860% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.11 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **24,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
