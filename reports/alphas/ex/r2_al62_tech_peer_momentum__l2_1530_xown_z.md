# r2_al62_tech_peer_momentum__l2_1530_xown_z

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, residual on own, winsorised z in place of rank.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 14% / 20% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.65 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 13.1% |
| cost-model cost a year | 6.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.71% / -0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 1.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 1.22 |
| residual Sharpe after momentum and reversal | 1.07 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.16 |
| rank IC x 100 | 0.20 | 0.24 |
| IC t-stat | 1.69 | 1.94 |
| P&L t-stat, gross, unsmoothed | 3.49 | 4.15 |
| Sharpe, gross, best-net half-life | 0.53 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.07** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.04 | 1.07 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.07 | -0.01 | 0.04 | -0.01 | 0.16 | 0.03 | 0.10 | 0.01 | -0.10 | -0.10 | -0.13 | -0.12 | 0.11 | 0.05 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.65 | 1.04 | -10.03% | 12.65% | 100.4% |
| 2 | -2.00 | 0.69 | -5.39% | 6.99% | 55.5% |
| 5 | -1.34 | 0.51 | -3.59% | 4.70% | 37.3% |
| 10 | -0.84 | 0.49 | -2.33% | 3.43% | 27.2% |
| 20 | -0.43 | 0.52 | -1.25% | 2.52% | 20.0% |
| 40 | -0.11 | 0.56 | -0.37% | 1.91% | 15.2% |
| 60 | -0.02 | 0.53 | -0.08% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.01 | -0.06 | 0.11 | 0.06 | -0.08 | 0.02 | -0.01 | 0.03 | 0.08 | -0.02 | -0.01 | -0.11 | -0.11 | -0.01 | 0.03 | 0.14 | 0.07 | 0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.02 | 2.16 | -3.19 | 2.16 | -3.19 | -0.09 | -0.51 |
| 2013 | 0.43 | 2.73 | -3.26 | 2.73 | -3.26 | 2.48 | 1.71 |
| 2014 | 0.35 | 1.95 | -2.29 | 1.95 | -2.29 | 1.26 | 0.84 |
| 2015 | -0.71 | -0.50 | -5.43 | -0.50 | -5.43 | 0.48 | -0.05 |
| 2016 | -0.02 | 0.79 | -3.86 | 0.79 | -3.86 | -0.87 | -1.61 |
| 2017 | 0.68 | 1.46 | -3.56 | 1.46 | -3.56 | -0.12 | -0.85 |
| 2018 | -0.22 | -0.58 | -5.66 | -0.58 | -5.66 | 0.20 | -0.47 |
| 2019 | 0.43 | 2.07 | -2.69 | 2.07 | -2.69 | 1.19 | 0.52 |
| 2020 | 0.33 | 0.99 | -2.69 | 0.99 | -2.69 | 0.56 | 0.09 |
| 2021 | -0.30 | -0.13 | -4.46 | -0.13 | -4.46 | 0.68 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 72% of the gross P&L (14% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.63% against 2.87%).
- Against the market: long side 2.74% a year (Sharpe 0.93), short side 0.12% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 10.63%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.42% | 1.02 | 0.26 |
| mid | 29% | 0.82% | 0.54 | 0.31 |
| high | 22% | 0.63% | 0.47 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPPI@2004-01-02 | SPPI | 0.116% | 4.0% | 1592 |
| ICPT@2012-10-11 | ICPT | 0.107% | 3.7% | 2014 |
| FARO@2004-01-02 | FARO | 0.104% | 3.6% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.101% | -3.5% | 1804 |
| ALNY@2004-05-28 | ALNY | 0.098% | 3.4% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.094% | 3.3% | 567 |
| AXSM@2015-11-19 | AXSM | -0.088% | -3.1% | 695 |
| SGMO@2004-01-02 | SGMO | 0.088% | 3.1% | 1890 |
| SZYM@2011-05-27 | SZYM | 0.081% | 2.8% | 523 |
| WDC@2004-01-02 | WDC | 0.078% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00450 | 281.1% | 1.2647% | 4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00200 | 295.4% | 0.5905% | 2.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00567 | 101.1% | -0.5735% | -2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00374 | 140.1% | 0.5236% | 1.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00707 | 73.9% | -0.5221% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00230 | 170.8% | 0.3921% | 1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00375 | 103.9% | 0.3897% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00267 | 145.0% | 0.3864% | 1.3% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00573 | 67.1% | 0.3848% | 1.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00593 | -61.8% | 0.3664% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.26 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **57,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
