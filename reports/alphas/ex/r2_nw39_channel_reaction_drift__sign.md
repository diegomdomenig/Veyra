# r2_nw39_channel_reaction_drift__sign

Composite with x = sign(z[k]) (the direction of the reaction only).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.26 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.34 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -108% / 23% / -54% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.27 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.27 |
| residual Sharpe after momentum and reversal | 0.26 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.26 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 2.64 | 1.89 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.78 |
| Sharpe, gross, best-net half-life | 0.29 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.31 | **0.26** | 0.11 | -0.03 | 0.06 |
| unsmoothed (h0) | 0.19 | 0.35 | 0.05 | -0.26 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | 0.06 | -0.00 | -0.01 | 0.03 | 0.25 | 0.02 | 0.10 | 0.05 | -0.15 | -0.10 | -0.11 | -0.04 | 0.08 | 0.08 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.19 | -5.23% | 5.86% | 46.5% |
| 2 | -0.78 | 0.16 | -2.90% | 3.25% | 25.8% |
| 5 | -0.67 | 0.12 | -2.04% | 2.15% | 17.0% |
| 10 | -0.52 | 0.14 | -1.34% | 1.46% | 11.6% |
| 20 | -0.32 | 0.22 | -0.72% | 0.97% | 7.7% |
| 40 | -0.13 | 0.31 | -0.28% | 0.69% | 5.5% |
| 60 | -0.10 | 0.29 | -0.22% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.11 | 0.09 | 0.10 | 0.11 | 0.13 | 0.09 | 0.07 | 0.03 | 0.04 | 0.02 | 0.08 | 0.08 | 0.08 | 0.06 | 0.09 | 0.07 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.10 | 0.55 | -0.11 | -2.19 | 1.28 | 0.79 |
| 2013 | 0.21 | 0.35 | -0.29 | 0.79 | -0.98 | 0.40 | -0.16 |
| 2014 | 0.02 | -0.23 | -0.77 | 0.30 | -1.77 | -0.14 | -0.62 |
| 2015 | 0.19 | 0.13 | -0.40 | -0.20 | -1.73 | -0.06 | -0.54 |
| 2016 | 0.31 | -1.06 | -1.62 | -0.96 | -2.34 | -1.16 | -1.67 |
| 2017 | 0.24 | 2.39 | 1.87 | 0.44 | -1.15 | 2.70 | 2.25 |
| 2018 | -0.15 | 0.27 | -0.16 | -1.53 | -2.81 | 0.17 | -0.23 |
| 2019 | -0.02 | 0.55 | 0.11 | 0.69 | -0.40 | 0.32 | -0.09 |
| 2020 | 0.27 | 0.67 | 0.33 | 1.82 | 0.89 | 0.46 | 0.15 |
| 2021 | 0.02 | -0.56 | -0.89 | -0.01 | -1.16 | -0.45 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.31

- Top 1% of name-days: -108% of the gross P&L (23% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.69% against 0.66%).
- Against the market: long side 0.19% a year (Sharpe 0.08), short side 0.45% (Sharpe 0.20; positive = its names lagged the market); long share 30%. Raw: long 8.07%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.20% | 0.18 | 0.24 |
| mid | 99% | 0.65% | 0.51 | 0.30 |
| high | -30% | -0.20% | -0.15 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOXC@2016-11-15 | MOXC | -0.236% | -35.7% | 85 |
| TSLA@2010-06-29 | TSLA | -0.108% | -16.3% | 2517 |
| IMMU@2004-01-02 |  | 0.106% | 16.1% | 926 |
| PBYI@2012-10-19 | PBYI | -0.091% | -13.8% | 1847 |
| X@2004-01-02 | X | -0.090% | -13.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.088% | -13.3% | 945 |
| AVRO@2018-06-21 | AVRO | -0.081% | -12.3% | 336 |
| APPY@2007-08-28 | RIOT | 0.079% | 11.9% | 414 |
| SGMO@2004-01-02 | SGMO | 0.076% | 11.5% | 1805 |
| VUZI@2015-01-28 | VUZI | 0.075% | 11.4% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02955 | -35.6% | -1.0531% | -15.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00263 | 295.4% | -0.7770% | -11.8% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.03085 | -24.7% | -0.7628% | -11.6% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.02085 | 27.4% | 0.5711% | 8.6% |  |
| 2021-08-09 | MOXC@2016-11-15 | MOXC | 0.02245 | -20.8% | -0.4667% | -7.1% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.00997 | 46.2% | 0.4602% | 7.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00703 | -61.8% | 0.4347% | 6.6% |  |
| 2019-08-07 | ATNX@2017-06-14 | ATNX | 0.02077 | -20.2% | -0.4202% | -6.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00402 | 101.1% | -0.4066% | -6.2% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | 0.01287 | 31.4% | 0.4046% | 6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -197% of the gross P&L (13% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.83% against 0.88%).
- Against the market: long side 0.14% a year (Sharpe 0.04), short side 0.72% (Sharpe 0.18; positive = its names lagged the market); long share 17%. Raw: long 8.03%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 196% | 1.72% | 0.68 | 0.20 |
| mid | -16% | -0.14% | -0.05 | 0.28 |
| high | -80% | -0.70% | -0.25 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.497% | 56.8% | 1897 |
| AVII@2004-01-02 | SRPT | -0.386% | -44.0% | 716 |
| ITEK@2015-02-18 | RCKT | 0.300% | 34.3% | 121 |
| RETA@2016-05-26 | RETA | 0.254% | 29.0% | 96 |
| PCG@2004-01-02 | PCG | -0.225% | -25.7% | 515 |
| OSTK@2004-01-02 | OSTK | -0.191% | -21.8% | 279 |
| AAPL@2004-01-02 | AAPL | 0.174% | 19.9% | 2055 |
| SGMS@2004-01-02 | SGMS | 0.156% | 17.8% | 484 |
| CCXI@2012-02-08 | CCXI | 0.156% | 17.8% | 59 |
| TDSC@2004-01-02 | DDD | 0.149% | 17.0% | 423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02892 | 83.4% | 2.4113% | 27.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02438 | 73.9% | -1.8002% | -20.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02386 | 57.0% | 1.3596% | 15.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00951 | 121.7% | 1.1568% | 13.2% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01934 | 53.6% | 1.0373% | 11.9% |  |
| 2019-08-30 | ULTA@2007-10-25 | ULTA | -0.03502 | -29.6% | 1.0350% | 11.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01829 | 55.9% | -1.0230% | -11.7% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.02869 | 35.6% | 1.0227% | 11.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01419 | 68.1% | 0.9657% | 11.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01548 | -55.7% | -0.8624% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **77,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
