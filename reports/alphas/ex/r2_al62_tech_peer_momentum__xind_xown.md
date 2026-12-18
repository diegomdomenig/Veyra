# r2_al62_tech_peer_momentum__xind_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC, residual on the company's own summed return.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.54 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.52 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 14% / 27% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / -0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.56 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.14 |
| residual Sharpe after momentum and reversal | 0.54 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.49 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 0.50 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.45 |
| Sharpe, gross, best-net half-life | 0.60 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.54** | 0.13 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.17 | 0.22 | 0.03 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.12 | -0.05 | 0.03 | -0.00 | 0.26 | 0.03 | 0.15 | 0.01 | -0.13 | -0.12 | -0.15 | -0.14 | 0.11 | 0.09 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.17 | -3.83% | 3.96% | 31.4% |
| 2 | -0.97 | -0.03 | -2.15% | 1.84% | 14.6% |
| 5 | -0.63 | 0.07 | -1.41% | 1.32% | 10.5% |
| 10 | -0.27 | 0.31 | -0.61% | 1.05% | 8.3% |
| 20 | 0.02 | 0.49 | 0.06% | 0.83% | 6.6% |
| 40 | 0.22 | 0.60 | 0.52% | 0.66% | 5.3% |
| 60 | 0.26 | 0.60 | 0.63% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.01 | -0.00 | 0.02 | -0.06 | -0.08 | -0.07 | -0.05 | -0.03 | -0.06 | -0.04 | -0.00 | 0.09 | 0.18 | 0.13 | 0.14 | 0.21 | 0.22 | 0.26 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.12 | -0.33 | -0.27 | -2.36 | 0.22 | -0.19 |
| 2013 | 0.52 | 2.10 | 1.69 | 2.10 | -0.18 | 2.04 | 1.66 |
| 2014 | 0.37 | 0.93 | 0.60 | 1.52 | -0.26 | 0.77 | 0.49 |
| 2015 | -0.18 | 0.75 | 0.42 | -0.84 | -2.80 | 1.00 | 0.71 |
| 2016 | -0.59 | -0.59 | -0.98 | -1.39 | -3.11 | -0.97 | -1.34 |
| 2017 | 0.15 | -0.19 | -0.63 | 0.45 | -1.66 | -0.00 | -0.39 |
| 2018 | 0.35 | 1.13 | 0.76 | 0.67 | -1.29 | 1.09 | 0.76 |
| 2019 | 0.19 | 1.06 | 0.62 | 0.70 | -1.20 | 0.97 | 0.58 |
| 2020 | -0.23 | 0.45 | 0.12 | -0.08 | -1.55 | 0.33 | 0.03 |
| 2021 | -0.03 | 0.35 | -0.05 | -0.62 | -2.56 | 0.64 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: 40% of the gross P&L (14% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.16% against 1.43%).
- Against the market: long side 2.21% a year (Sharpe 0.81), short side -0.79% (Sharpe -0.34; positive = its names lagged the market); long share 155%. Raw: long 10.08%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.75% | 0.61 | 0.26 |
| mid | -5% | -0.07% | -0.05 | 0.30 |
| high | 53% | 0.75% | 0.60 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.138% | 9.7% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.088% | 6.2% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.081% | 5.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.076% | 5.3% | 2517 |
| DBD@2004-01-02 | DBD | 0.074% | 5.2% | 1932 |
| RNG@2013-09-27 | RNG | -0.074% | -5.2% | 1616 |
| SAGE@2014-07-18 | SAGE | 0.073% | 5.1% | 1090 |
| PACB@2010-10-27 | PACB | -0.072% | -5.0% | 881 |
| TASR@2004-01-02 | AXON | -0.070% | -4.9% | 1868 |
| AERI@2013-10-25 | AERI | 0.070% | 4.9% | 1723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00582 | 295.4% | 1.7182% | 12.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00335 | 199.7% | -0.6683% | -4.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01168 | -48.4% | -0.5660% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00226 | 230.9% | 0.5216% | 3.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00686 | 70.0% | 0.4808% | 3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00325 | 130.4% | -0.4234% | -3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00456 | 86.9% | 0.3957% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00233 | 145.0% | -0.3381% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00264 | 120.1% | -0.3165% | -2.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00351 | 87.7% | -0.3082% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.28% against 0.38%).
- Against the market: long side 1.79% a year (Sharpe 0.69), short side -1.38% (Sharpe -0.58; positive = its names lagged the market); long share 437%. Raw: long 9.65%, short -9.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 0.50% | 0.43 | 0.25 |
| mid | -17% | -0.06% | -0.05 | 0.30 |
| high | -14% | -0.05% | -0.05 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.182% | 47.8% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.119% | 31.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.114% | -29.8% | 2517 |
| SABR@2014-04-17 | SABR | -0.086% | -22.5% | 1050 |
| WATT@2014-03-28 | WATT | 0.078% | 20.5% | 648 |
| ICPT@2012-10-11 | ICPT | 0.077% | 20.1% | 2014 |
| GTI@2004-01-02 |  | 0.073% | 19.2% | 710 |
| QDEL@2004-01-02 | QDEL | -0.071% | -18.7% | 2495 |
| ARWR@2004-09-03 | ARWR | 0.068% | 17.8% | 1326 |
| PCYC@2004-01-02 |  | -0.066% | -17.4% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00430 | 295.4% | 1.2713% | 33.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00332 | 168.1% | 0.5573% | 14.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00174 | 281.1% | 0.4888% | 12.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00387 | 120.1% | 0.4652% | 12.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00447 | 92.8% | -0.4149% | -10.9% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00565 | 70.0% | 0.3959% | 10.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 230.9% | 0.3557% | 9.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00305 | 112.2% | -0.3416% | -9.0% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00667 | -48.0% | -0.3202% | -8.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00607 | 51.9% | -0.3150% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.03 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **55,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
