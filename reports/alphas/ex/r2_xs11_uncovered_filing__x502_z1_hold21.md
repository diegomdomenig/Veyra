# r2_xs11_uncovered_filing__x502_z1_hold21

As __x502_hold21, only |z0| >= 1.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.32 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 51% / -59% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 9.4% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.23% / 2.50% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.34 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | 0.25 |
| residual Sharpe after momentum and reversal | 0.32 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.30 |
| rank IC x 100 | -0.04 | -0.00 |
| IC t-stat | -0.89 | -0.11 |
| P&L t-stat, gross, unsmoothed | -0.35 | 0.79 |
| Sharpe, gross, best-net half-life | 0.24 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.24 | **0.32** | 0.05 | -0.17 | 0.02 |
| unsmoothed (h0) | -0.11 | -0.05 | 0.00 | -0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | -0.02 | 0.09 | -0.04 | -0.06 | 0.03 | 0.11 | -0.00 | 0.04 | -0.02 | -0.01 | -0.01 | -0.02 | -0.00 | 0.03 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.11 | -5.13% | 4.02% | 31.9% |
| 2 | -0.37 | -0.02 | -2.77% | 2.36% | 18.7% |
| 5 | -0.16 | 0.13 | -1.03% | 1.65% | 13.1% |
| 10 | -0.03 | 0.24 | -0.16% | 1.18% | 9.4% |
| 20 | -0.07 | 0.18 | -0.30% | 0.82% | 6.5% |
| 40 | -0.20 | 0.05 | -0.66% | 0.58% | 4.6% |
| 60 | -0.24 | 0.01 | -0.72% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.05 | -0.02 | -0.04 | -0.03 | -0.04 | 0.01 | -0.00 | -0.01 | 0.00 | 0.00 | 0.02 | 0.08 | 0.04 | 0.08 | 0.07 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.15 | -0.46 | 0.15 | -0.45 | -0.15 | -0.46 |
| 2013 | -0.04 | 1.70 | 1.35 | 0.19 | -0.51 | 1.70 | 1.35 |
| 2014 | -0.02 | 0.64 | 0.30 | -0.40 | -1.03 | 0.64 | 0.30 |
| 2015 | 0.08 | 1.08 | 0.82 | 1.11 | 0.64 | 1.08 | 0.82 |
| 2016 | -0.05 | 1.30 | 1.04 | 0.64 | 0.09 | 1.30 | 1.04 |
| 2017 | -0.04 | -0.23 | -0.52 | -0.39 | -0.98 | -0.23 | -0.52 |
| 2018 | 0.07 | -0.13 | -0.47 | 0.16 | -0.36 | -0.13 | -0.47 |
| 2019 | -0.07 | -0.16 | -0.46 | -0.77 | -1.30 | -0.16 | -0.46 |
| 2020 | -0.02 | 0.50 | 0.32 | 0.24 | -0.17 | 0.50 | 0.32 |
| 2021 | -0.27 | -1.72 | -1.94 | -1.98 | -2.47 | -1.72 | -1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.24

- Top 1% of name-days: 24% of the gross P&L (51% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.04% against 1.27%).
- Against the market: long side -1.23% a year (Sharpe -0.31), short side 2.50% (Sharpe 0.59; positive = its names lagged the market); long share -96%. Raw: long 6.62%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.77% | 0.20 | 0.34 |
| mid | 108% | 1.37% | 0.39 | 0.37 |
| high | -69% | -0.87% | -0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PACB@2010-10-27 | PACB | -0.489% | -38.5% | 281 |
| PRLB@2012-02-24 | PRLB | -0.295% | -23.2% | 234 |
| IMMU@2004-01-02 |  | 0.282% | 22.2% | 814 |
| REXX@2007-07-25 | REXX | -0.258% | -20.3% | 274 |
| ITEK@2015-02-18 | RCKT | -0.246% | -19.4% | 474 |
| NYLD@2013-07-17 | CWEN | 0.241% | 19.0% | 1689 |
| DERM@2014-10-03 |  | 0.238% | 18.7% | 262 |
| TTGT@2007-05-17 | TTGT | -0.224% | -17.7% | 372 |
| RYAM@2014-06-30 | RYAM | 0.222% | 17.5% | 849 |
| NRG@2004-03-25 | NRG | -0.218% | -17.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.03126 | 84.4% | 2.6373% | 20.8% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.04729 | 47.6% | -2.2514% | -17.7% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.05576 | -37.1% | -2.0669% | -16.3% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.05562 | -31.1% | 1.7303% | 13.6% |  |
| 2016-05-03 | RYAM@2014-06-30 | RYAM | 0.04874 | 34.7% | 1.6934% | 13.3% |  |
| 2020-02-06 | CFCO@2016-07-20 | FG | -0.08014 | 19.4% | -1.5508% | -12.2% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.03129 | -48.8% | 1.5271% | 12.0% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.02726 | -53.5% | -1.4589% | -11.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.02483 | 55.7% | 1.3822% | 10.9% |  |
| 2012-08-16 | IDIX@2004-07-22 | IDIX | -0.04532 | -29.7% | 1.3469% | 10.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -83% of the gross P&L (13% of the absolute contributions); top 10 names: 170%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.94% against -0.88%).
- Against the market: long side -3.61% a year (Sharpe -0.59), short side 2.70% (Sharpe 0.42; positive = its names lagged the market); long share 398%. Raw: long 3.78%, short -4.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | 0.42% | 0.07 | 0.32 |
| mid | -147% | 1.29% | 0.23 | 0.35 |
| high | 295% | -2.59% | -0.68 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | -0.494% | 56.2% | 21 |
| NOG@2008-03-26 | NOG | 0.469% | -53.4% | 48 |
| SLAB@2004-01-02 | SLAB | -0.461% | 52.5% | 128 |
| NTRA@2015-07-02 | NTRA | -0.422% | 48.1% | 24 |
| LXU@2004-01-02 | LXU | 0.416% | -47.4% | 136 |
| KRO@2004-01-02 | KRO | -0.339% | 38.6% | 60 |
| FOLD@2007-05-31 | FOLD | -0.333% | 37.9% | 144 |
| PRLB@2012-02-24 | PRLB | -0.323% | 36.8% | 14 |
| ITEK@2015-02-18 | RCKT | -0.314% | 35.7% | 21 |
| FLDM@2011-02-10 | FLDM | 0.311% | -35.4% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.07614 | -53.5% | -4.0754% | 46.5% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.08157 | 47.6% | -3.8832% | 44.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.03883 | 84.4% | 3.2755% | -37.3% |  |
| 2012-08-16 | IDIX@2004-07-22 | IDIX | -0.10220 | -29.7% | 3.0378% | -34.6% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.06533 | -44.0% | 2.8759% | -32.8% |  |
| 2021-01-27 | AXK@2004-01-02 | AXDX | -0.11292 | 25.0% | -2.8183% | 32.1% |  |
| 2015-05-08 | FLDM@2011-02-10 | FLDM | -0.09632 | -28.0% | 2.6970% | -30.7% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.09514 | 28.1% | 2.6729% | -30.5% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.08231 | -31.1% | 2.5607% | -29.2% |  |
| 2020-11-09 | CUBI@2013-05-16 | CUBI | 0.13536 | 17.8% | 2.4028% | -27.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.08 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **18,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
