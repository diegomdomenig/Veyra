# r2_al62_tech_peer_momentum__l2_1530_xown_z_strict

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, residual on own, winsorised z; patents matched by exact name only (catalogue D7).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.07 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -2.24 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 13.8% |
| cost-model cost a year | 8.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / -1.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.90 |
| residual Sharpe after momentum and reversal | 0.80 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.88 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 1.42 | 1.62 |
| P&L t-stat, gross, unsmoothed | 2.61 | 3.10 |
| Sharpe, gross, best-net half-life | 0.04 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.80** | -0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.76 | 0.80 | -0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | 0.07 | -0.03 | 0.02 | -0.01 | 0.10 | 0.01 | 0.07 | -0.03 | -0.08 | -0.08 | -0.09 | -0.09 | 0.07 | 0.02 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | 0.76 | -10.36% | 12.68% | 100.7% |
| 2 | -1.63 | 0.53 | -5.47% | 7.01% | 55.7% |
| 5 | -1.15 | 0.35 | -3.80% | 4.71% | 37.4% |
| 10 | -0.85 | 0.26 | -2.83% | 3.45% | 27.4% |
| 20 | -0.67 | 0.14 | -2.33% | 2.57% | 20.4% |
| 40 | -0.52 | 0.09 | -1.90% | 1.98% | 15.7% |
| 60 | -0.48 | 0.04 | -1.85% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.05 | -0.08 | 0.15 | 0.17 | 0.07 | 0.02 | -0.06 | -0.03 | -0.02 | -0.08 | 0.06 | -0.15 | -0.22 | 0.01 | -0.10 | 0.03 | 0.02 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.36 | -2.87 | 1.36 | -2.87 | 0.08 | -0.26 |
| 2013 | 0.94 | 3.02 | -1.69 | 3.02 | -1.69 | 0.91 | 0.25 |
| 2014 | 0.43 | 2.11 | -2.21 | 2.11 | -2.21 | -0.70 | -1.48 |
| 2015 | -0.51 | -0.06 | -4.03 | -0.06 | -4.03 | 0.71 | 0.21 |
| 2016 | -0.16 | -0.22 | -4.03 | -0.22 | -4.03 | -1.35 | -2.02 |
| 2017 | 0.27 | -0.14 | -3.79 | -0.14 | -3.79 | -1.11 | -1.75 |
| 2018 | 0.00 | 0.26 | -3.55 | 0.26 | -3.55 | 0.52 | -0.07 |
| 2019 | 0.21 | 1.05 | -2.83 | 1.05 | -2.83 | -0.66 | -1.31 |
| 2020 | -0.00 | 0.69 | -2.37 | 0.69 | -2.37 | 0.58 | 0.18 |
| 2021 | 0.07 | 0.31 | -3.30 | 0.31 | -3.30 | 0.76 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 56% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.48% against 2.57%).
- Against the market: long side 2.76% a year (Sharpe 0.79), short side -0.19% (Sharpe -0.05; positive = its names lagged the market); long share 107%. Raw: long 10.63%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.33% | 0.67 | 0.33 |
| mid | 9% | 0.22% | 0.11 | 0.34 |
| high | 40% | 1.02% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPPI@2004-01-02 | SPPI | 0.151% | 5.9% | 1233 |
| GB@2004-01-02 | ITGR | -0.140% | -5.5% | 2517 |
| FARO@2004-01-02 | FARO | 0.140% | 5.4% | 2517 |
| NLNK@2011-11-11 | NLNK | -0.140% | -5.4% | 691 |
| ISIS@2004-01-02 | IONS | 0.134% | 5.2% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.133% | 5.2% | 1890 |
| FLDM@2011-02-10 | FLDM | -0.129% | -5.0% | 881 |
| PLT@2004-01-02 | POLY | -0.124% | -4.8% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.118% | 4.6% | 735 |
| PAMT@2012-03-22 | HEAR | 0.108% | 4.2% | 567 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00481 | 170.8% | 0.8212% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00389 | 193.5% | 0.7532% | 2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00798 | 87.7% | -0.6996% | -2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00457 | 140.1% | 0.6398% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00437 | 145.0% | 0.6336% | 2.5% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.01067 | 58.5% | 0.6237% | 2.4% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00807 | 74.6% | -0.6017% | -2.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00584 | 101.1% | -0.5903% | -2.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00808 | -61.8% | 0.4997% | 1.9% |  |
| 2015-09-30 | ESPR@2013-06-26 | ESPR | 0.01699 | 28.7% | 0.4876% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.11 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **59,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
