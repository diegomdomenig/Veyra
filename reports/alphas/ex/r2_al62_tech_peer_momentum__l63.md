# r2_al62_tech_peer_momentum__l63

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 63 sessions, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / 53% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.40% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.38 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | -0.03 |
| residual Sharpe after momentum and reversal | 0.55 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.39 |
| rank IC x 100 | 0.10 | -0.00 |
| IC t-stat | 0.80 | -0.02 |
| P&L t-stat, gross, unsmoothed | 0.66 | -0.08 |
| Sharpe, gross, best-net half-life | 0.61 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.55** | 0.24 | -0.02 | 0.16 |
| unsmoothed (h0) | 0.21 | 0.22 | 0.15 | -0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.19 | -0.04 | 0.04 | 0.01 | 0.40 | 0.03 | 0.18 | 0.07 | -0.20 | -0.21 | -0.26 | -0.22 | 0.19 | 0.23 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.21 | -1.99% | 2.29% | 18.2% |
| 2 | -0.26 | 0.24 | -0.67% | 1.05% | 8.4% |
| 5 | -0.09 | 0.29 | -0.23% | 0.75% | 5.9% |
| 10 | 0.06 | 0.38 | 0.16% | 0.60% | 4.8% |
| 20 | 0.25 | 0.53 | 0.67% | 0.51% | 4.0% |
| 40 | 0.37 | 0.63 | 1.01% | 0.43% | 3.4% |
| 60 | 0.38 | 0.61 | 1.03% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.15 | 0.16 | 0.14 | 0.16 | 0.14 | 0.12 | 0.13 | 0.15 | 0.16 | 0.19 | 0.21 | 0.23 | 0.18 | 0.15 | 0.12 | 0.12 | 0.15 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.50 | 0.17 | -0.32 | -1.61 | 0.26 | -0.03 |
| 2013 | 0.32 | 1.57 | 1.27 | 1.75 | 0.57 | 1.72 | 1.44 |
| 2014 | 0.39 | 0.24 | -0.03 | 0.90 | -0.09 | 0.06 | -0.21 |
| 2015 | 0.32 | 0.85 | 0.65 | 0.49 | -0.38 | 1.12 | 0.94 |
| 2016 | -0.51 | -0.19 | -0.49 | -0.82 | -1.84 | -0.50 | -0.79 |
| 2017 | -0.40 | -0.51 | -0.79 | -1.16 | -2.41 | -0.40 | -0.66 |
| 2018 | 0.56 | 1.26 | 1.00 | 0.03 | -0.90 | 1.50 | 1.25 |
| 2019 | -0.05 | 0.38 | 0.06 | 0.55 | -0.67 | 0.12 | -0.17 |
| 2020 | 0.36 | 0.76 | 0.57 | 0.72 | 0.09 | 0.67 | 0.48 |
| 2021 | -0.02 | 1.24 | 1.01 | -0.12 | -1.17 | 1.26 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.67% against 1.70%).
- Against the market: long side 2.44% a year (Sharpe 0.79), short side -0.75% (Sharpe -0.32; positive = its names lagged the market); long share 144%. Raw: long 10.30%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.15% | 0.89 | 0.26 |
| mid | -17% | -0.28% | -0.21 | 0.30 |
| high | 49% | 0.83% | 0.61 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.130% | 7.6% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.117% | 6.9% | 2331 |
| TDSC@2004-01-02 | DDD | 0.108% | 6.4% | 2434 |
| TSLA@2010-06-29 | TSLA | 0.086% | 5.1% | 2517 |
| WATT@2014-03-28 | WATT | 0.082% | 4.9% | 669 |
| ASTE@2004-01-02 | ASTE | 0.078% | 4.6% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.077% | 4.5% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.077% | 4.5% | 2517 |
| MODI@2004-01-02 | MOD | 0.075% | 4.4% | 1985 |
| ZGNX@2010-11-23 | ZGNX | 0.074% | 4.4% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00409 | 199.7% | -0.8163% | -4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00305 | 230.9% | 0.7033% | 4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00353 | 171.6% | -0.6056% | -3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00344 | 168.1% | 0.5783% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00176 | 295.4% | 0.5199% | 3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00360 | 140.1% | -0.5049% | -3.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00175 | 281.1% | -0.4911% | -2.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00423 | 97.6% | 0.4127% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00328 | 120.1% | -0.3944% | -2.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00401 | 95.1% | -0.3807% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 137% of the gross P&L (12% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.57% against 0.55%).
- Against the market: long side 1.49% a year (Sharpe 0.50), short side -0.92% (Sharpe -0.36; positive = its names lagged the market); long share 261%. Raw: long 9.34%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.46% | 0.38 | 0.25 |
| mid | -64% | -0.35% | -0.26 | 0.30 |
| high | 81% | 0.45% | 0.34 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.108% | 19.5% | 2331 |
| PBYI@2012-10-19 | PBYI | 0.098% | 17.8% | 1911 |
| AVII@2004-01-02 | SRPT | -0.091% | -16.4% | 2328 |
| SEDG@2015-03-26 | SEDG | 0.073% | 13.3% | 1449 |
| AVAV@2007-01-23 | AVAV | 0.073% | 13.2% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.072% | -13.0% | 2517 |
| SABR@2014-04-17 | SABR | -0.072% | -12.9% | 1050 |
| TROX@2012-06-18 | TROX | 0.069% | 12.5% | 1342 |
| NVAX@2004-01-02 | NVAX | 0.068% | 12.2% | 924 |
| DRNA@2014-01-30 |  | -0.062% | -11.3% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00214 | 295.4% | 0.6309% | 11.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00239 | 230.9% | 0.5519% | 10.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00268 | 199.7% | -0.5359% | -9.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00306 | 145.0% | -0.4430% | -8.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00283 | 119.6% | -0.3380% | -6.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00397 | -84.5% | -0.3359% | -6.1% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00371 | 84.4% | 0.3131% | 5.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00299 | 95.1% | -0.2843% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2802% | -5.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00311 | 88.3% | -0.2750% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.14 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **53,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
