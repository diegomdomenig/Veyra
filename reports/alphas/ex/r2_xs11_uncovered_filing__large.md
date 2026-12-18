# r2_xs11_uncovered_filing__large

As main, large half only (market-cap rank <= 1,000 at the start row).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.50 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.35 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 37% / 90% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 10.3% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / 0.90% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.16 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.09 | -0.13 |
| residual Sharpe after momentum and reversal | 0.50 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.17 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.19 | -0.27 |
| P&L t-stat, gross, unsmoothed | 0.28 | -0.40 |
| Sharpe, gross, best-net half-life | 0.27 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.46 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.35 | **0.50** | -0.04 | -0.11 | 0.03 |
| unsmoothed (h0) | 0.09 | 0.27 | -0.07 | -0.17 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.06 | -0.11 | 0.10 | -0.04 | -0.07 | -0.04 | 0.20 | -0.06 | 0.08 | 0.01 | 0.00 | 0.01 | -0.01 | -0.05 | 0.06 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.09 | -4.49% | 4.54% | 36.0% |
| 2 | -0.64 | 0.33 | -1.94% | 2.70% | 21.4% |
| 5 | -0.46 | 0.35 | -1.21% | 1.86% | 14.8% |
| 10 | -0.42 | 0.27 | -0.95% | 1.30% | 10.3% |
| 20 | -0.50 | 0.09 | -0.95% | 0.87% | 6.9% |
| 40 | -0.66 | -0.15 | -1.12% | 0.61% | 4.9% |
| 60 | -0.74 | -0.26 | -1.21% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | -0.02 | 0.03 | -0.01 | 0.03 | 0.02 | 0.05 | 0.06 | 0.04 | 0.06 | 0.02 | 0.05 | 0.04 | 0.09 | 0.05 | 0.04 | 0.03 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.05 | -1.97 | -0.92 | -2.30 | -0.95 | -1.72 |
| 2013 | -0.03 | -0.21 | -1.17 | -0.03 | -1.77 | -0.07 | -0.94 |
| 2014 | -0.14 | -0.97 | -1.98 | -0.82 | -2.55 | -1.14 | -2.00 |
| 2015 | -0.02 | 1.17 | 0.31 | -0.55 | -2.08 | 1.85 | 1.11 |
| 2016 | 0.09 | 0.94 | 0.11 | 1.22 | -0.25 | 0.29 | -0.42 |
| 2017 | -0.05 | 0.70 | -0.37 | 0.66 | -1.36 | 0.93 | 0.08 |
| 2018 | 0.04 | 0.16 | -0.72 | -0.31 | -1.68 | 0.16 | -0.60 |
| 2019 | -0.01 | 0.81 | -0.03 | 0.42 | -0.91 | 0.61 | -0.14 |
| 2020 | 0.06 | 0.45 | -0.10 | 0.23 | -0.76 | 0.16 | -0.31 |
| 2021 | 0.13 | 0.98 | 0.32 | 0.84 | -0.42 | 0.59 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.35

- Top 1% of name-days: 90% of the gross P&L (37% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.91% against 0.90%).
- Against the market: long side -0.32% a year (Sharpe -0.11), short side 1.14% (Sharpe 0.42; positive = its names lagged the market); long share -39%. Raw: long 7.55%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.17% | 0.27 | 0.04 |
| mid | 47% | 0.43% | 0.23 | 0.37 |
| high | 34% | 0.31% | 0.15 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WAB@2004-01-02 | WAB | 0.166% | 18.3% | 2517 |
| SI@2019-11-07 | SI | 0.158% | 17.5% | 232 |
| WCG@2004-07-01 |  | 0.146% | 16.1% | 2034 |
| JUNO@2014-12-19 |  | 0.126% | 13.9% | 564 |
| MARA@2014-07-28 | MARA | -0.119% | -13.2% | 251 |
| GDDY@2015-04-01 | GDDY | -0.114% | -12.6% | 1449 |
| SWN@2004-01-02 | SWN | 0.113% | 12.5% | 1531 |
| PCYC@2004-01-02 |  | 0.113% | 12.5% | 703 |
| ANAC@2010-11-24 |  | 0.113% | 12.5% | 568 |
| ASAN@2020-09-30 | ASAN | 0.112% | 12.4% | 33 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01212 | 55.9% | 0.6776% | 7.5% |  |
| 2018-11-08 | ZAYO@2014-10-17 | ZAYO | 0.02288 | -25.7% | -0.5890% | -6.5% |  |
| 2021-11-22 | ASAN@2020-09-30 | ASAN | -0.02538 | -22.7% | 0.5753% | 6.4% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | -0.02097 | 26.8% | -0.5617% | -6.2% |  |
| 2021-02-02 | SI@2019-11-07 | SI | 0.03912 | 13.8% | 0.5401% | 6.0% |  |
| 2016-08-09 | W@2014-10-02 | W | 0.02648 | -19.6% | -0.5187% | -5.7% |  |
| 2020-11-09 | FITB@2004-01-02 | FITB | -0.03569 | 14.4% | -0.5151% | -5.7% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.01598 | 31.8% | -0.5087% | -5.6% |  |
| 2014-11-05 | AWAY@2011-06-29 | AWAY | 0.03221 | -15.3% | -0.4935% | -5.5% |  |
| 2019-02-22 | KHC@2015-07-06 | KHC | -0.01768 | -27.5% | 0.4855% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 179% of the gross P&L (13% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.22% against 0.29%).
- Against the market: long side -0.52% a year (Sharpe -0.15), short side 0.71% (Sharpe 0.22; positive = its names lagged the market); long share -262%. Raw: long 7.36%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.21% | 0.26 | 0.04 |
| mid | -105% | -0.31% | -0.13 | 0.36 |
| high | 134% | 0.39% | 0.14 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWN@2004-01-02 | SWN | 0.258% | 88.6% | 218 |
| JUNO@2014-12-19 |  | 0.228% | 78.2% | 131 |
| FANG@2012-10-12 | FANG | -0.224% | -76.7% | 423 |
| FITB@2004-01-02 | FITB | -0.214% | -73.3% | 699 |
| URI@2004-01-02 | URI | 0.179% | 61.3% | 609 |
| NBIX@2004-01-02 | NBIX | -0.162% | -55.7% | 232 |
| BC@2004-01-02 | BC | 0.152% | 52.3% | 340 |
| JDSU@2004-01-02 | JDSU | -0.149% | -51.0% | 103 |
| SAIC@2013-09-30 | SAIC | -0.138% | -47.3% | 177 |
| DUK@2004-01-02 | DUK | -0.137% | -47.0% | 567 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-22 | ASAN@2020-09-30 | ASAN | -0.03879 | -22.7% | 0.8793% | 30.2% |  |
| 2016-10-21 | ALKS@2004-01-02 | ALKS | -0.03115 | 27.8% | -0.8669% | -29.8% |  |
| 2020-07-30 | QCOM@2004-01-02 | QCOM | 0.05259 | 15.2% | 0.8005% | 27.5% |  |
| 2020-08-10 | RETA@2016-05-26 | RETA | -0.02282 | -33.2% | 0.7565% | 26.0% |  |
| 2012-10-31 | LPS@2008-07-03 | LPS | -0.06314 | -11.8% | 0.7439% | 25.5% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01308 | 55.9% | 0.7318% | 25.1% |  |
| 2020-11-09 | BK@2004-01-02 | BK | 0.06040 | 11.7% | 0.7044% | 24.2% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | -0.02602 | 26.8% | -0.6969% | -23.9% |  |
| 2016-08-09 | W@2014-10-02 | W | 0.03531 | -19.6% | -0.6916% | -23.7% |  |
| 2020-11-09 | FITB@2004-01-02 | FITB | -0.04662 | 14.4% | -0.6729% | -23.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **15,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
