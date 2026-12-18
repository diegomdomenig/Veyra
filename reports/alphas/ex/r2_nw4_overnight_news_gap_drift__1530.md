# r2_nw4_overnight_news_gap_drift__1530

15:30-price version: the main's events scored z1530[t] (close t-1 -> 15:30 of t) at row t, then the full-day z[t] on rows t+1, t+2.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.32 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.37 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 24% / 111% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0053 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.45 | 0.12 |
| residual Sharpe after momentum and reversal | 0.32 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.33 |
| rank IC x 100 | -0.07 | 0.11 |
| IC t-stat | -0.80 | 1.16 |
| P&L t-stat, gross, unsmoothed | -1.50 | 0.33 |
| Sharpe, gross, best-net half-life | 0.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.32** | 0.14 | -0.08 | 0.04 |
| unsmoothed (h0) | -0.45 | -0.36 | -0.02 | -0.19 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.04 | 0.02 | -0.02 | -0.01 | 0.17 | 0.08 | 0.09 | 0.07 | -0.06 | -0.09 | -0.04 | -0.06 | 0.04 | 0.05 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.45 | -6.88% | 3.78% | 30.0% |
| 2 | -0.86 | -0.46 | -5.21% | 2.34% | 18.6% |
| 5 | -0.71 | -0.40 | -4.09% | 1.64% | 13.0% |
| 10 | -0.48 | -0.22 | -2.50% | 1.13% | 9.0% |
| 20 | 0.07 | 0.29 | 0.31% | 0.78% | 6.2% |
| 40 | 0.10 | 0.32 | 0.34% | 0.51% | 4.0% |
| 60 | -0.23 | -0.01 | -0.73% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.03 | -0.10 | -0.14 | -0.06 | 0.19 | 0.06 | -0.05 | -0.18 | -0.12 | -0.01 | 0.01 | -0.11 | 0.07 | 0.02 | -0.02 | 0.00 | 0.11 | 0.07 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.30 | -0.55 | -1.10 | -1.83 | -0.30 | -0.55 |
| 2013 | 0.39 | 0.34 | 0.10 | 1.95 | 1.26 | 0.34 | 0.10 |
| 2014 | 0.05 | 0.41 | 0.23 | -0.18 | -1.12 | 0.41 | 0.23 |
| 2015 | -0.25 | -0.46 | -0.74 | -1.86 | -2.45 | -0.46 | -0.74 |
| 2016 | -0.56 | -0.92 | -1.18 | -2.04 | -2.55 | -0.92 | -1.18 |
| 2017 | -0.36 | 1.81 | 1.60 | -0.84 | -1.25 | 1.81 | 1.60 |
| 2018 | -0.20 | 0.74 | 0.51 | -0.95 | -1.56 | 0.74 | 0.51 |
| 2019 | -0.82 | 0.84 | 0.65 | -0.07 | -0.45 | 0.84 | 0.65 |
| 2020 | 0.04 | -0.04 | -0.24 | 0.36 | -0.01 | -0.04 | -0.24 |
| 2021 | 0.30 | 0.05 | -0.19 | 0.38 | -0.13 | 0.05 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 32% of the gross P&L (24% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.17% against 1.10%).
- Against the market: long side 0.93% a year (Sharpe 0.27), short side 0.15% (Sharpe 0.05; positive = its names lagged the market); long share 86%. Raw: long 8.78%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.42% | 0.23 | 0.24 |
| mid | 44% | 0.49% | 0.20 | 0.34 |
| high | 17% | 0.19% | 0.09 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.405% | 36.9% | 287 |
| CSIQ@2006-11-09 | CSIQ | -0.302% | -27.6% | 1981 |
| PRTA@2012-12-21 | PRTA | 0.242% | 22.0% | 1574 |
| NVAX@2004-01-02 | NVAX | 0.206% | 18.8% | 821 |
| MNK@2013-07-01 | MNK | 0.186% | 17.0% | 1101 |
| VVUS@2004-01-02 | VVUS | 0.172% | 15.7% | 628 |
| RCPT@2013-05-09 |  | 0.166% | 15.2% | 309 |
| BPMC@2015-04-30 | BPMC | -0.161% | -14.7% | 1114 |
| MAXR@2017-10-10 | MAXR | 0.156% | 14.3% | 580 |
| IMMU@2004-01-02 |  | 0.151% | 13.8% | 460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04268 | 56.9% | 2.4302% | 22.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03354 | 61.6% | 2.0662% | 18.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00682 | 295.4% | -2.0160% | -18.4% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.06154 | -30.0% | -1.8450% | -16.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02815 | 51.7% | -1.4553% | -13.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01542 | 77.5% | 1.1958% | 10.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00899 | 130.4% | -1.1728% | -10.7% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.04983 | 22.9% | -1.1389% | -10.4% |  |
| 2017-08-09 | OMER@2009-10-08 | OMER | 0.07591 | 14.6% | 1.1115% | 10.1% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.05327 | 20.6% | -1.0976% | -10.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 107% of the gross P&L (14% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -2.76% against -3.04%).
- Against the market: long side -1.72% a year (Sharpe -0.34), short side -1.34% (Sharpe -0.25; positive = its names lagged the market); long share 56%. Raw: long 0.63%, short -3.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 1.00% | 0.25 | 0.06 |
| mid | 34% | -1.04% | -0.23 | 0.08 |
| high | 99% | -3.00% | -0.86 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RVNC@2014-02-06 | RVNC | -0.727% | 23.9% | 20 |
| LBIO@2015-02-26 | IOVA | -0.513% | 16.9% | 7 |
| APA@2004-01-02 | APA | -0.398% | 13.1% | 11 |
| VVI@2004-01-02 | VVI | 0.397% | -13.1% | 10 |
| ACAD@2004-05-27 | ACAD | -0.383% | 12.6% | 21 |
| NABI@2004-01-02 | VXRT | 0.358% | -11.8% | 6 |
| ESPR@2013-06-26 | ESPR | -0.352% | 11.6% | 11 |
| ONXX@2004-01-02 | ONXX | -0.347% | 11.4% | 10 |
| MNTA@2004-06-22 | MNTA | -0.342% | 11.3% | 20 |
| ZFGN@2014-06-19 | ZFGN | -0.333% | 11.0% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.12807 | -39.2% | -5.0190% | 16.5% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.24751 | 14.8% | -3.6679% | 12.1% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.08337 | 43.1% | -3.5906% | 11.8% |  |
| 2021-02-23 | EBIX@2004-01-02 | EBIX | -0.13236 | -23.9% | 3.1680% | -10.4% |  |
| 2021-10-13 | ALLO@2018-10-11 | ALLO | -0.16853 | 18.7% | -3.1498% | 10.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.04738 | 61.6% | 2.9188% | -9.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.05009 | 57.4% | -2.8764% | 9.5% |  |
| 2020-03-16 | APA@2004-01-02 | APA | 0.08482 | -32.3% | -2.7432% | 9.0% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.08164 | -33.4% | 2.7307% | -9.0% |  |
| 2021-12-22 | ACAD@2004-05-27 | ACAD | -0.21446 | 11.5% | -2.4695% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **41,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
