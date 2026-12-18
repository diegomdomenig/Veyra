# r2_al32_trial_ph3_start

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + the company's Phase 3 trials known in the previous 756 sessions), held 63 sessions (catalogue main).

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 14% / 136% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.81% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.14 |
| residual Sharpe after momentum and reversal | 0.66 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.41 |
| rank IC x 100 | 0.31 | 1.14 |
| IC t-stat | 1.81 | 3.62 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.44 |
| Sharpe, gross, best-net half-life | 0.59 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.66** | -0.05 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.47 | -0.08 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.05 | -0.04 | 0.10 | -0.02 | -0.06 | 0.11 | -0.01 | -0.03 | -0.05 | -0.03 | 0.04 | -0.04 | -0.01 | 0.04 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.40 | 1.08% | 0.68% | 5.4% |
| 2 | 0.23 | 0.39 | 1.15% | 0.53% | 4.2% |
| 5 | 0.24 | 0.39 | 1.17% | 0.48% | 3.8% |
| 10 | 0.29 | 0.43 | 1.38% | 0.44% | 3.5% |
| 20 | 0.37 | 0.51 | 1.73% | 0.41% | 3.3% |
| 40 | 0.42 | 0.55 | 1.91% | 0.38% | 3.0% |
| 60 | 0.45 | 0.59 | 2.05% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.33 | 0.31 | 0.32 | 0.34 | 0.31 | 0.29 | 0.25 | 0.25 | 0.26 | 0.20 | 0.16 | 0.19 | 0.15 | 0.16 | 0.18 | 0.19 | 0.15 | 0.17 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 0.69 | 0.55 | 1.00 | 0.78 | 0.69 | 0.55 |
| 2013 | 0.59 | 1.20 | 1.06 | 1.18 | 0.99 | 1.20 | 1.06 |
| 2014 | -0.09 | -0.04 | -0.17 | 0.22 | 0.04 | -0.04 | -0.17 |
| 2015 | -0.30 | 1.63 | 1.47 | 0.19 | -0.05 | 1.63 | 1.47 |
| 2016 | 0.71 | -0.66 | -0.82 | -1.32 | -1.51 | -0.66 | -0.82 |
| 2017 | -0.40 | -0.57 | -0.71 | -0.51 | -0.69 | -0.57 | -0.71 |
| 2018 | 0.69 | 2.26 | 2.12 | 1.08 | 0.88 | 2.26 | 2.12 |
| 2019 | 0.96 | 1.21 | 1.08 | 1.63 | 1.46 | 1.21 | 1.08 |
| 2020 | -0.25 | -0.78 | -0.90 | -0.44 | -0.62 | -0.78 | -0.90 |
| 2021 | 0.70 | 1.20 | 1.08 | 0.95 | 0.80 | 1.20 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 139% of the gross P&L (14% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.99% against 2.67%).
- Against the market: long side 2.81% a year (Sharpe 0.36), short side -0.14% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 10.67%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.34% | 0.43 | 0.23 |
| mid | 10% | 0.27% | 0.09 | 0.26 |
| high | 39% | 1.05% | 0.39 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.655% | 24.6% | 695 |
| GILD@2004-01-02 | GILD | 0.399% | 15.0% | 2517 |
| LLY@2004-01-02 | LLY | 0.394% | 14.8% | 2517 |
| PCYC@2004-01-02 |  | 0.366% | 13.7% | 857 |
| BTAI@2018-03-08 | BTAI | 0.351% | 13.2% | 442 |
| ESPR@2013-06-26 | ESPR | 0.312% | 11.7% | 1762 |
| JAZZ@2007-06-01 | JAZZ | 0.309% | 11.6% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.284% | 10.7% | 2517 |
| MED@2004-01-02 | MED | 0.280% | 10.5% | 1738 |
| ABBVw@2012-12-10 | ABBV | 0.271% | 10.2% | 2035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00727 | 295.4% | -2.1468% | -8.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02919 | 70.5% | 2.0597% | 7.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00864 | 230.9% | 1.9960% | 7.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01845 | 86.9% | 1.6031% | 6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00649 | 199.7% | -1.2960% | -4.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00456 | 281.1% | -1.2823% | -4.8% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.01866 | -63.6% | -1.1868% | -4.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01575 | 74.1% | 1.1680% | 4.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.02884 | 36.0% | 1.0391% | 3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00982 | 97.6% | 0.9586% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 207% of the gross P&L (16% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.82% against 2.00%).
- Against the market: long side 1.94% a year (Sharpe 0.23), short side 0.03% (Sharpe 0.00; positive = its names lagged the market); long share 98%. Raw: long 9.81%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.96% | 0.30 | 0.21 |
| mid | 1% | 0.02% | 0.01 | 0.28 |
| high | 51% | 1.03% | 0.36 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.511% | 25.5% | 1762 |
| PCYC@2004-01-02 |  | 0.489% | 24.4% | 857 |
| AXSM@2015-11-19 | AXSM | 0.473% | 23.6% | 695 |
| VNDA@2006-04-12 | VNDA | 0.361% | 18.0% | 2098 |
| REGN@2004-01-02 | REGN | 0.332% | 16.6% | 2517 |
| LLY@2004-01-02 | LLY | 0.300% | 15.0% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.299% | -14.9% | 1660 |
| MYL@2004-01-02 |  | -0.284% | -14.2% | 2244 |
| AKBA@2014-03-20 | AKBA | 0.280% | 14.0% | 168 |
| OPK@2007-06-13 | OPK | 0.276% | 13.8% | 1321 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02377 | 101.1% | 2.4033% | 12.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00724 | 295.4% | -2.1376% | -10.7% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03004 | -63.6% | -1.9100% | -9.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02129 | -75.5% | -1.6072% | -8.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02222 | 70.5% | 1.5678% | 7.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02064 | 74.1% | 1.5304% | 7.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02420 | 61.9% | 1.4983% | 7.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.02316 | 63.2% | 1.4642% | 7.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01846 | -71.0% | -1.3110% | -6.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.01448 | -89.9% | -1.3016% | -6.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.55 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **33,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
