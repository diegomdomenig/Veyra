# r2_an14_rc_valuation_vs_fundamental__muted_vrev12

As muted_vrev with the looser cut a * z1530[k] < 1.2.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.70 |
| residual Sharpe after momentum and reversal | 0.69 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.80 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 3.34 | 3.08 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.55 |
| Sharpe, gross, best-net half-life | 0.57 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.69** | 0.13 | 0.06 | 0.05 |
| unsmoothed (h0) | 0.82 | 0.69 | 0.13 | 0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | 0.08 | 0.06 | 0.01 | 0.02 | 0.39 | -0.18 | 0.19 | -0.02 | -0.24 | -0.14 | -0.13 | -0.08 | 0.15 | 0.22 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.82 | -1.01% | 3.15% | 25.0% |
| 2 | -0.32 | 0.50 | -0.87% | 1.99% | 15.8% |
| 5 | -0.24 | 0.45 | -0.59% | 1.45% | 11.5% |
| 10 | -0.10 | 0.49 | -0.22% | 1.07% | 8.5% |
| 20 | 0.04 | 0.54 | 0.07% | 0.75% | 6.0% |
| 40 | 0.12 | 0.55 | 0.22% | 0.54% | 4.3% |
| 60 | 0.17 | 0.57 | 0.32% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.14 | 0.09 | 0.08 | 0.11 | 0.11 | 0.08 | 0.08 | 0.07 | 0.06 | 0.06 | 0.08 | 0.08 | 0.10 | 0.11 | 0.10 | 0.11 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.48 | -1.76 | -0.48 | -1.76 | -0.11 | -0.43 |
| 2013 | 0.29 | 1.59 | 0.17 | 1.59 | 0.17 | 0.89 | 0.37 |
| 2014 | 0.42 | 1.67 | 0.43 | 1.67 | 0.43 | 1.92 | 1.44 |
| 2015 | 0.28 | 1.87 | 0.60 | 1.87 | 0.60 | 1.99 | 1.51 |
| 2016 | -0.06 | 0.13 | -1.07 | 0.13 | -1.07 | -1.38 | -1.79 |
| 2017 | 0.35 | 1.61 | 0.37 | 1.61 | 0.37 | 1.18 | 0.69 |
| 2018 | 0.23 | 1.27 | 0.04 | 1.27 | 0.04 | 0.69 | 0.19 |
| 2019 | 0.02 | -0.07 | -1.33 | -0.07 | -1.33 | 0.58 | 0.15 |
| 2020 | -0.05 | 0.33 | -0.52 | 0.33 | -0.52 | -0.41 | -0.70 |
| 2021 | 0.20 | 0.68 | -0.32 | 0.68 | -0.32 | 1.84 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 18% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.63% against 2.39%).
- Against the market: long side 1.32% a year (Sharpe 0.54), short side 1.08% (Sharpe 0.41; positive = its names lagged the market); long share 55%. Raw: long 9.20%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.72% | 0.61 | 0.11 |
| mid | 22% | 0.52% | 0.29 | 0.29 |
| high | 48% | 1.15% | 0.51 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.202% | -8.5% | 834 |
| RIMM@2004-01-02 | BB | 0.170% | 7.1% | 691 |
| PLAY@2014-10-10 | PLAY | -0.128% | -5.4% | 193 |
| NFLX@2004-01-02 | NFLX | 0.118% | 5.0% | 649 |
| AVII@2004-01-02 | SRPT | -0.111% | -4.6% | 374 |
| EOG@2004-01-02 | EOG | 0.110% | 4.6% | 1085 |
| MRO@2004-01-02 | MRO | 0.105% | 4.4% | 957 |
| OIS@2004-01-02 | OIS | -0.101% | -4.2% | 457 |
| SM@2004-01-02 | SM | -0.096% | -4.0% | 704 |
| TRGP@2010-12-07 | TRGP | 0.095% | 4.0% | 716 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00412 | 199.7% | -0.8237% | -3.5% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01981 | 35.4% | -0.7014% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00481 | 130.4% | -0.6274% | -2.6% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.01541 | 35.4% | -0.5452% | -2.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00700 | 76.6% | -0.5361% | -2.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00844 | 57.4% | -0.4845% | -2.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00683 | 70.5% | -0.4816% | -2.0% |  |
| 2019-09-05 | GIII@2004-01-02 | GIII | -0.01739 | 26.5% | -0.4615% | -1.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00830 | -53.9% | -0.4471% | -1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00494 | -87.3% | 0.4313% | 1.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.25 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **90,309**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
