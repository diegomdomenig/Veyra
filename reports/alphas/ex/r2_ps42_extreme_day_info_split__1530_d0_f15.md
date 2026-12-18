# r2_ps42_extreme_day_info_split__1530_d0_f15

__1530_d0 with the live-name floor at 15.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.99 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 43% / 13% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.10% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.93 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.30 | 0.72 |
| residual Sharpe after momentum and reversal | 0.99 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.89 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.19 | 0.58 |
| P&L t-stat, gross, unsmoothed | 0.93 | 2.15 |
| Sharpe, gross, best-net half-life | 0.24 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.31 |
| best-net half-life | 60 | 2 |
| style R² | 0.45 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.99** | -0.04 | -0.72 | 0.15 |
| unsmoothed (h0) | 0.30 | 0.43 | -0.07 | -0.48 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.23 | 0.04 | 0.11 | -0.07 | -0.22 | 0.30 | 0.52 | 0.05 | 0.15 | -0.12 | -0.23 | -0.22 | -0.20 | 0.01 | 0.45 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.30 | -9.59% | 12.90% | 102.4% |
| 2 | -0.24 | 0.60 | -1.66% | 5.55% | 44.0% |
| 5 | -0.38 | 0.26 | -1.67% | 2.55% | 20.3% |
| 10 | -0.44 | 0.06 | -1.52% | 1.49% | 11.8% |
| 20 | -0.24 | 0.15 | -0.73% | 0.93% | 7.4% |
| 40 | -0.13 | 0.19 | -0.36% | 0.63% | 5.0% |
| 60 | -0.06 | 0.24 | -0.16% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | -0.05 | -0.00 | -0.03 | 0.06 | 0.14 | 0.01 | 0.02 | -0.01 | 0.14 | 0.07 | 0.08 | -0.02 | 0.05 | 0.01 | 0.07 | 0.05 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.02 | -0.04 | 1.12 | -0.39 | 0.47 | 0.04 |
| 2013 | 0.37 | 3.40 | 1.91 | 2.48 | 0.75 | 0.67 | 0.10 |
| 2014 | -0.32 | 0.39 | -0.73 | -1.02 | -2.47 | 0.31 | -0.07 |
| 2015 | 0.10 | 1.66 | 0.63 | 1.10 | -0.32 | 1.13 | 0.75 |
| 2016 | 0.14 | -0.14 | -1.15 | 0.10 | -0.98 | -0.37 | -0.83 |
| 2017 | -0.06 | 0.02 | -1.24 | 0.77 | -0.52 | 0.35 | -0.10 |
| 2018 | -0.32 | -1.93 | -3.23 | -1.83 | -3.28 | 0.56 | 0.12 |
| 2019 | -0.18 | 1.43 | 0.76 | -0.01 | -0.84 | 0.80 | 0.43 |
| 2020 | 0.60 | 0.25 | -0.16 | -0.10 | -0.73 | -0.30 | -0.44 |
| 2021 | -0.20 | 0.37 | -0.22 | 0.82 | 0.02 | 0.42 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: 108% of the gross P&L (43% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 3.67% against 4.12%).
- Against the market: long side 0.47% a year (Sharpe 0.09), short side 3.65% (Sharpe 0.73; positive = its names lagged the market); long share 11%. Raw: long 6.71%, short -2.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.88% | 0.24 | 0.30 |
| mid | 44% | 1.81% | 0.43 | 0.32 |
| high | 35% | 1.44% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.825% | 20.0% | 335 |
| GME@2004-01-02 | GME | 0.479% | 11.6% | 742 |
| WVE@2015-11-11 | WVE | 0.302% | 7.3% | 240 |
| CVM@2004-01-02 | CVM | -0.256% | -6.2% | 74 |
| LCI@2004-01-02 | LCI | -0.242% | -5.9% | 1037 |
| BRKL@2004-01-02 | BRKL | 0.218% | 5.3% | 1653 |
| RECN@2004-01-02 | RGP | -0.210% | -5.1% | 1239 |
| BBBY@2004-01-02 | BBBY | -0.206% | -5.0% | 1017 |
| ITMN@2004-01-02 |  | -0.201% | -4.9% | 402 |
| KRA@2009-12-17 | KRA | -0.191% | -4.6% | 1360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.10206 | 57.0% | 5.8169% | 14.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02247 | 134.8% | 3.0298% | 7.4% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.08416 | -27.8% | -2.3407% | -5.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.06784 | -32.3% | -2.1943% | -5.3% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.04123 | -49.5% | 2.0393% | 4.9% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.09368 | -19.5% | -1.8246% | -4.4% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | 0.05543 | -30.6% | -1.6969% | -4.1% |  |
| 2014-09-16 | GRT@2004-01-02 | GRT | -0.05669 | 29.8% | -1.6915% | -4.1% |  |
| 2019-10-01 | AXSM@2015-11-19 | AXSM | 0.08741 | -17.4% | -1.5245% | -3.7% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.05583 | 26.9% | 1.5032% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 109% of the gross P&L (16% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 4.07% against 3.44%).
- Against the market: long side -2.24% a year (Sharpe -0.28), short side 5.68% (Sharpe 0.65; positive = its names lagged the market); long share -65%. Raw: long 0.68%, short 2.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -1.15% | -0.16 | 0.17 |
| mid | 102% | 3.50% | 0.51 | 0.18 |
| high | 32% | 1.10% | 0.22 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCPH@2017-09-28 | DCPH | -0.956% | -27.8% | 7 |
| GME@2004-01-02 | GME | 0.721% | 21.0% | 15 |
| TSRO@2012-06-28 | TSRO | -0.688% | -20.0% | 16 |
| FIZ@2004-01-02 | FIZZ | 0.438% | 12.7% | 17 |
| BSFT@2010-06-16 | BSFT | 0.432% | 12.5% | 22 |
| ICPT@2012-10-11 | ICPT | 0.321% | 9.3% | 26 |
| BBBY@2004-01-02 | BBBY | -0.320% | -9.3% | 15 |
| LJPC@2004-01-02 | LJPC | 0.317% | 9.2% | 8 |
| DATA@2013-05-17 | DATA | 0.302% | 8.8% | 20 |
| ANF@2004-01-02 | ANF | 0.299% | 8.7% | 27 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.11447 | 79.9% | -9.1518% | -26.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.06408 | 108.0% | -6.9214% | -20.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.04653 | 134.8% | 6.2734% | 18.3% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.20355 | -19.5% | -3.9646% | -11.5% |  |
| 2019-06-10 | DATA@2013-05-17 | DATA | 0.11628 | 33.7% | 3.9189% | 11.4% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.09190 | 40.2% | 3.6919% | 10.7% |  |
| 2013-02-28 | BSFT@2010-06-16 | BSFT | -0.11176 | -32.1% | 3.5833% | 10.4% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | 0.13477 | -25.5% | -3.4325% | -10.0% |  |
| 2019-06-07 | LJPC@2004-01-02 | LJPC | 0.13007 | 25.6% | 3.3281% | 9.7% |  |
| 2021-10-04 | OMER@2009-10-08 | OMER | -0.19821 | -14.8% | 2.9244% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.02 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **38,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
