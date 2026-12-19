# r2_pa50_share_class_z__indneut

Control: PA50 under the default industry + style neutralisation (industry only beside it).

Family PX-A, catalogue idea PA50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 10% / 94% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0160 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 4.3% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 1.14% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.18.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.18 |
| residual Sharpe after momentum and reversal | 0.23 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.18 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.54 |
| Sharpe, gross, best-net half-life | 0.21 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.25 |
| best-net half-life | 5 | 40 |
| style R² | 0.05 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.23** | -0.03 | 0.08 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.23 | -0.03 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.11 | -0.01 | 0.03 | -0.02 | -0.02 | 0.00 | -0.07 | 0.02 | -0.02 | -0.05 | -0.03 | -0.02 | -0.03 | 0.09 | 0.05 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.25 | 0.52% | 1.19% | 9.5% |
| 2 | 0.08 | 0.19 | 0.58% | 0.67% | 5.3% |
| 5 | 0.13 | 0.21 | 0.88% | 0.54% | 4.3% |
| 10 | -0.02 | 0.05 | -0.17% | 0.47% | 3.7% |
| 20 | -0.24 | -0.16 | -1.66% | 0.45% | 3.6% |
| 40 | -0.38 | -0.32 | -2.69% | 0.42% | 3.3% |
| 60 | -0.47 | -0.40 | -3.25% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | 0.77 | 0.54 | 0.77 | 0.54 | 0.79 | 0.59 |
| 2018 | nan | 0.04 | -0.16 | 0.04 | -0.16 | 0.58 | 0.48 |
| 2019 | nan | 1.39 | 1.23 | 1.39 | 1.23 | 0.36 | 0.28 |
| 2020 | nan | 0.92 | 0.60 | 0.92 | 0.60 | 0.72 | 0.59 |
| 2021 | nan | -0.51 | -0.90 | -0.51 | -0.90 | -0.10 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 7% of the gross P&L (10% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.76% against 1.76%).
- Against the market: long side 0.11% a year (Sharpe 0.02), short side 1.65% (Sharpe 0.32; positive = its names lagged the market); long share 6%. Raw: long 3.92%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.02 | 0.04 |
| mid | -24% | -0.42% | -0.11 | 0.04 |
| high | 129% | 2.27% | 0.36 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOXA@2019-03-19 | FOXA | 1.135% | 64.5% | 464 |
| Z@2011-07-20 | Z | 0.588% | 33.4% | 534 |
| LILAK@2015-07-02 | LILAK | 0.516% | 29.3% | 407 |
| LGF.B@2016-12-09 | LGF.B | -0.356% | -20.2% | 21 |
| LBRDK@2014-11-05 | LBRDK | -0.338% | -19.2% | 534 |
| GOOGL@2014-04-03 | GOOGL | 0.239% | 13.6% | 430 |
| LBTYK@2005-09-07 | LBTYK | -0.225% | -12.8% | 534 |
| LGF@2004-01-02 | LGF.A | -0.220% | -12.5% | 472 |
| LSXMK@2016-04-18 | LSXMK | 0.168% | 9.5% | 38 |
| GOOG@2004-08-19 | GOOG | 0.139% | 7.9% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | LBTYK@2005-09-07 | LBTYK | 0.45566 | -9.9% | -4.5092% | -25.6% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.18660 | 22.1% | -4.1168% | -23.4% |  |
| 2020-03-23 | LBTYK@2005-09-07 | LBTYK | 0.38088 | -10.2% | -3.8940% | -22.1% |  |
| 2020-03-17 | LBTYK@2005-09-07 | LBTYK | 0.45812 | 7.9% | 3.6028% | 20.5% |  |
| 2020-03-19 | LBTYK@2005-09-07 | LBTYK | 0.41672 | 8.4% | 3.5113% | 20.0% |  |
| 2020-03-26 | LBRDK@2014-11-05 | LBRDK | -0.29237 | 11.8% | -3.4371% | -19.5% |  |
| 2020-04-06 | Z@2011-07-20 | Z | -0.14133 | 22.5% | -3.1753% | -18.1% |  |
| 2020-03-24 | LBTYK@2005-09-07 | LBTYK | 0.33522 | 9.0% | 3.0269% | 17.2% |  |
| 2021-11-03 | Z@2011-07-20 | Z | 0.11777 | -24.9% | -2.9348% | -16.7% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.17813 | -15.5% | 2.7561% | 15.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,548**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
