# r2_xs21_ea_insider_contra_response__ctr1_z_large

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1_z, traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 27% / 49% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0039 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.18 |
| residual Sharpe after momentum and reversal | 0.35 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.40 |
| rank IC x 100 | 0.08 | 0.03 |
| IC t-stat | 0.60 | 0.19 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.55 |
| Sharpe, gross, best-net half-life | 0.47 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.35** | 0.19 | 0.00 | 0.12 |
| unsmoothed (h0) | 0.21 | 0.23 | 0.20 | -0.13 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | 0.20 | 0.01 | 0.02 | 0.05 | 0.31 | -0.02 | 0.26 | 0.01 | -0.25 | -0.26 | -0.27 | -0.30 | 0.21 | 0.23 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.21 | -1.23% | 1.73% | 13.7% |
| 2 | -0.35 | 0.06 | -1.22% | 1.19% | 9.5% |
| 5 | -0.33 | -0.01 | -1.13% | 0.86% | 6.8% |
| 10 | -0.28 | 0.01 | -0.86% | 0.65% | 5.1% |
| 20 | -0.08 | 0.19 | -0.21% | 0.50% | 4.0% |
| 40 | 0.13 | 0.38 | 0.32% | 0.39% | 3.1% |
| 60 | 0.22 | 0.47 | 0.54% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.15 | 0.15 | 0.13 | 0.12 | 0.12 | 0.06 | 0.04 | -0.03 | -0.02 | -0.00 | 0.03 | 0.05 | 0.09 | 0.15 | 0.20 | 0.18 | 0.19 | 0.24 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 0.73 | 0.41 | 1.64 | 0.96 | 0.73 | 0.41 |
| 2013 | -0.25 | -0.38 | -0.70 | -0.27 | -1.01 | -0.38 | -0.70 |
| 2014 | 0.19 | 0.74 | 0.40 | -1.15 | -1.92 | 0.74 | 0.40 |
| 2015 | -0.04 | 0.93 | 0.66 | 2.00 | 1.45 | 0.93 | 0.66 |
| 2016 | -0.41 | 0.50 | 0.28 | -0.35 | -0.76 | 0.50 | 0.28 |
| 2017 | -0.09 | 1.68 | 1.44 | 0.19 | -0.41 | 1.68 | 1.44 |
| 2018 | 0.20 | 1.05 | 0.80 | -1.00 | -1.79 | 1.05 | 0.80 |
| 2019 | 0.25 | 0.28 | 0.05 | -0.57 | -1.22 | 0.28 | 0.05 |
| 2020 | -0.21 | 0.34 | 0.13 | 1.46 | 1.06 | 0.34 | 0.13 |
| 2021 | 0.48 | -0.81 | -1.03 | -0.68 | -1.18 | -0.81 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 42% of the gross P&L (27% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.99% against 1.13%).
- Against the market: long side 0.34% a year (Sharpe 0.16), short side 0.81% (Sharpe 0.31; positive = its names lagged the market); long share 29%. Raw: long 8.20%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.04 | 0.01 |
| mid | 10% | 0.12% | 0.07 | 0.31 |
| high | 89% | 1.01% | 0.51 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.171% | 15.1% | 670 |
| AVII@2004-01-02 | SRPT | 0.154% | 13.6% | 2327 |
| AVP@2004-01-02 |  | 0.125% | 11.0% | 1085 |
| CINF@2004-01-02 | CINF | -0.118% | -10.4% | 2517 |
| PLCE@2004-01-02 | PLCE | 0.118% | 10.4% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.114% | 10.1% | 373 |
| ORI@2004-01-02 | ORI | -0.102% | -9.0% | 2517 |
| ADM@2004-01-02 | ADM | -0.097% | -8.5% | 2517 |
| OPK@2007-06-13 | OPK | 0.096% | 8.5% | 1141 |
| TDSC@2004-01-02 | DDD | 0.095% | 8.4% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.01668 | -39.2% | 0.6536% | 5.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00270 | 171.6% | 0.4633% | 4.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00670 | -64.0% | 0.4286% | 3.8% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00839 | 50.1% | -0.4200% | -3.7% |  |
| 2015-08-06 | GMCR@2004-01-02 | GMCR | -0.01409 | -29.8% | 0.4193% | 3.7% |  |
| 2016-08-09 | ENDP@2004-01-02 | ENDP | -0.01906 | 21.8% | -0.4159% | -3.7% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00948 | 43.6% | 0.4131% | 3.6% |  |
| 2013-08-07 | WFR@2004-01-02 | SUNE | 0.01647 | -24.0% | -0.3960% | -3.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00631 | 62.1% | -0.3920% | -3.5% |  |
| 2020-10-29 | HOME@2016-08-04 | HOME | 0.01711 | -22.3% | -0.3821% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -140% of the gross P&L (39% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.60% against 0.72%).
- Against the market: long side -0.76% a year (Sharpe -0.25), short side 1.50% (Sharpe 0.41; positive = its names lagged the market); long share -103%. Raw: long 6.92%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 57% | 0.41% | 0.16 | 0.28 |
| high | 43% | 0.31% | 0.11 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.276% | 38.1% | 1275 |
| CCL@2004-01-02 | CCL | -0.194% | -26.7% | 2329 |
| JOYG@2004-01-02 |  | 0.192% | 26.6% | 1234 |
| JCP@2004-01-02 | JCP | -0.192% | -26.5% | 1288 |
| FCEL@2004-01-02 | FCEL | 0.191% | 26.5% | 231 |
| CEMP@2012-02-03 | CEMP | -0.189% | -26.1% | 235 |
| MAXR@2017-10-10 | MAXR | -0.189% | -26.1% | 208 |
| GME@2004-01-02 | GME | 0.168% | 23.2% | 2076 |
| OPK@2007-06-13 | OPK | 0.168% | 23.1% | 789 |
| WMB@2004-01-02 | WMB | -0.164% | -22.6% | 2329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02825 | 67.6% | 1.9099% | 26.4% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.03534 | -44.1% | -1.5580% | -21.6% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.03318 | 39.3% | -1.3038% | -18.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.03618 | 35.7% | 1.2902% | 17.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01796 | -64.1% | 1.1514% | 15.9% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | 0.04140 | 26.3% | 1.0882% | 15.1% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.02033 | 47.3% | 0.9613% | 13.3% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.03596 | -26.3% | -0.9453% | -13.1% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.01231 | 73.1% | 0.8998% | 12.4% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | 0.04561 | 19.5% | 0.8885% | 12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.07 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **45,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
