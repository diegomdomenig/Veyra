# r2_in1_buy_scaled__bps1_h10

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 10 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 176% / 41% / 6% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0064 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.52% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.57 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.54 | 0.55 |
| residual Sharpe after momentum and reversal | 0.63 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.61 |
| rank IC x 100 | 0.26 | -0.11 |
| IC t-stat | 0.68 | -0.49 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.68 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.19 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.63** | -0.08 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.54 | 0.63 | -0.08 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.15 | -0.08 | -0.05 | 0.02 | 0.01 | -0.34 | -0.03 | -0.21 | -0.03 | 0.21 | 0.25 | 0.17 | 0.27 | -0.12 | 0.19 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.54 | -0.60% | 1.54% | 12.2% |
| 2 | -0.11 | 0.49 | -0.21% | 1.09% | 8.7% |
| 5 | -0.18 | 0.33 | -0.39% | 0.95% | 7.5% |
| 10 | -0.07 | 0.38 | -0.16% | 0.88% | 7.0% |
| 20 | 0.20 | 0.52 | 0.52% | 0.60% | 4.7% |
| 40 | 0.09 | 0.36 | 0.22% | 0.39% | 3.1% |
| 60 | 0.05 | 0.31 | 0.10% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.17 | -0.08 | 0.04 | -0.07 | -0.12 | -0.24 | -0.25 | -0.24 | 0.12 | 0.68 | 0.60 | 0.59 | 0.63 | 0.61 | 0.72 | 0.85 | 0.69 | 0.78 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 1.18 | 0.12 | 1.18 | 0.12 | 0.26 | -0.09 |
| 2013 | -1.21 | 1.79 | 0.72 | 1.79 | 0.72 | 1.42 | 1.08 |
| 2014 | 0.37 | -0.64 | -1.56 | -0.64 | -1.56 | -0.75 | -1.09 |
| 2015 | 0.37 | -0.61 | -1.36 | -0.61 | -1.36 | -0.24 | -0.49 |
| 2016 | -1.05 | 1.39 | 0.62 | 1.39 | 0.62 | 1.60 | 1.28 |
| 2017 | 0.86 | 0.21 | -0.54 | 0.21 | -0.54 | 1.12 | 0.78 |
| 2018 | -0.54 | 0.95 | 0.04 | 0.95 | 0.04 | -0.26 | -0.67 |
| 2019 | 1.81 | 0.83 | -0.08 | 0.83 | -0.08 | 1.95 | 1.66 |
| 2020 | 1.85 | 0.60 | -0.18 | 0.60 | -0.18 | 0.50 | 0.21 |
| 2021 | 0.04 | -0.07 | -0.85 | -0.07 | -0.85 | 0.17 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 176% of the gross P&L (41% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.19% against 1.03%).
- Against the market: long side 1.10% a year (Sharpe 0.41), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 107%. Raw: long 2.73%, short -1.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.92% | 0.58 | 0.17 |
| mid | -3% | -0.03% | -0.03 | 0.12 |
| high | 14% | 0.15% | 0.17 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.131% | 12.7% | 959 |
| AXK@2004-01-02 | AXDX | 0.104% | 10.1% | 524 |
| EXXI@2007-08-01 | EXXI | -0.094% | -9.1% | 234 |
| MRNA@2018-12-07 | MRNA | 0.091% | 8.8% | 177 |
| HEES@2006-01-31 | HEES | 0.088% | 8.6% | 929 |
| TMSTw@2014-06-19 | TMST | -0.086% | -8.4% | 530 |
| PCRX@2011-02-03 | PCRX | -0.086% | -8.4% | 888 |
| TDW@2004-01-02 | TDW | -0.084% | -8.1% | 576 |
| ASPS@2009-08-10 | ASPS | 0.083% | 8.1% | 888 |
| ITCI@2014-01-31 | ITCI | -0.083% | -8.0% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.02098 | 27.8% | 0.5834% | 5.7% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01356 | -36.7% | -0.4970% | -4.8% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.01869 | 24.4% | 0.4567% | 4.4% |  |
| 2020-02-26 | MRNA@2018-12-07 | MRNA | 0.01976 | 22.7% | 0.4490% | 4.4% |  |
| 2015-08-11 | WRLD@2004-01-02 | WRLD | 0.01275 | -34.4% | -0.4382% | -4.3% |  |
| 2015-12-16 | PAH@2014-01-23 | PAH | 0.01790 | 20.9% | 0.3747% | 3.6% |  |
| 2019-05-13 | LCI@2004-01-02 | LCI | 0.01958 | -19.1% | -0.3740% | -3.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00582 | -64.1% | -0.3732% | -3.6% |  |
| 2017-09-11 | HRTG@2014-05-23 | HRTG | 0.01659 | 21.6% | 0.3577% | 3.5% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.01037 | 32.3% | 0.3347% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.03 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **14,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
