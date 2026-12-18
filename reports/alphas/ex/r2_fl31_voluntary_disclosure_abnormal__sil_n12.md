# r2_fl31_voluntary_disclosure_abnormal__sil_n12

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 12+ voluntary 8-Ks on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 18% / -17% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.97% / 2.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.29 |
| residual Sharpe after momentum and reversal | 0.56 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.20 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.22 | -0.51 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.98 |
| Sharpe, gross, best-net half-life | 0.57 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.56** | 0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.07 | 0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.04 | -0.07 | 0.07 | -0.12 | 0.04 | 0.02 | 0.02 | 0.05 | 0.04 | -0.04 | 0.02 | -0.02 | 0.02 | 0.03 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.06 | -2.80% | 2.40% | 19.0% |
| 2 | -0.62 | 0.09 | -1.53% | 1.49% | 11.9% |
| 5 | -0.43 | 0.12 | -1.08% | 1.14% | 9.0% |
| 10 | -0.27 | 0.18 | -0.68% | 0.89% | 7.1% |
| 20 | -0.05 | 0.31 | -0.13% | 0.67% | 5.3% |
| 40 | 0.18 | 0.48 | 0.44% | 0.51% | 4.0% |
| 60 | 0.29 | 0.57 | 0.73% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.06 | 0.08 | 0.09 | 0.07 | 0.07 | 0.04 | 0.02 | 0.06 | 0.07 | 0.09 | 0.10 | 0.09 | 0.07 | 0.08 | 0.08 | 0.08 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.11 | 0.91 | 1.88 | 0.75 | 1.11 | 0.91 |
| 2013 | -0.08 | 0.83 | 0.47 | 0.21 | -1.29 | 0.83 | 0.47 |
| 2014 | -0.10 | 1.01 | 0.60 | -0.98 | -2.41 | 1.01 | 0.60 |
| 2015 | -0.01 | 0.70 | 0.40 | -0.10 | -1.42 | 0.70 | 0.40 |
| 2016 | 0.13 | 1.74 | 1.47 | 0.35 | -0.73 | 1.74 | 1.47 |
| 2017 | -0.08 | 0.13 | -0.16 | -0.24 | -1.38 | 0.13 | -0.16 |
| 2018 | 0.22 | 0.33 | 0.05 | 0.96 | -0.04 | 0.33 | 0.05 |
| 2019 | -0.14 | -0.43 | -0.69 | -1.34 | -2.29 | -0.43 | -0.69 |
| 2020 | -0.13 | -0.47 | -0.74 | -1.12 | -1.88 | -0.47 | -0.74 |
| 2021 | 0.02 | 1.05 | 0.79 | 0.09 | -0.90 | 1.05 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 35% of the gross P&L (18% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.97% against 1.42%).
- Against the market: long side -0.97% a year (Sharpe -0.41), short side 2.36% (Sharpe 0.99; positive = its names lagged the market); long share -70%. Raw: long 6.91%, short -5.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.92% | 0.65 | 0.26 |
| mid | 15% | 0.21% | 0.11 | 0.30 |
| high | 21% | 0.29% | 0.21 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.239% | 16.9% | 695 |
| LCC@2005-09-27 | AAL | -0.215% | -15.2% | 2516 |
| AVII@2004-01-02 | SRPT | 0.177% | 12.5% | 2328 |
| PETS@2004-01-23 | PETS | -0.169% | -11.9% | 2517 |
| TDG@2006-03-15 | TDG | -0.143% | -10.1% | 2517 |
| FCNCA@2004-01-02 | FCNCA | -0.122% | -8.6% | 1015 |
| RCII@2004-01-02 | RCII | -0.121% | -8.5% | 1166 |
| CRK@2004-01-02 | CRK | 0.119% | 8.4% | 303 |
| INHX@2004-06-04 |  | 0.110% | 7.8% | 40 |
| LBIO@2015-02-26 | IOVA | -0.110% | -7.7% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01246 | 199.7% | 2.4884% | 17.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00759 | 140.1% | 1.0637% | 7.5% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01858 | -39.7% | 0.7369% | 5.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00998 | 70.5% | 0.7039% | 5.0% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00932 | 58.6% | -0.5460% | -3.9% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.01008 | -53.9% | 0.5433% | 3.8% |  |
| 2016-04-11 | UEPS@2005-08-03 | UEPS | -0.01747 | 30.5% | -0.5327% | -3.8% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | -0.01077 | 47.8% | -0.5149% | -3.6% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.01257 | 36.0% | 0.4528% | 3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00455 | 98.0% | 0.4456% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 199% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.21% against -0.16%).
- Against the market: long side -1.58% a year (Sharpe -0.64), short side 1.41% (Sharpe 0.56; positive = its names lagged the market); long share 903%. Raw: long 6.30%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -507% | 0.80% | 0.51 | 0.25 |
| mid | 182% | -0.29% | -0.16 | 0.30 |
| high | 425% | -0.67% | -0.46 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | -0.179% | 114.1% | 1049 |
| ZGNX@2010-11-23 | ZGNX | -0.147% | 93.6% | 1564 |
| NAV@2004-01-02 |  | 0.140% | -89.1% | 2286 |
| WVE@2015-11-11 | WVE | 0.133% | -84.7% | 621 |
| ATI@2004-01-02 | ATI | -0.125% | 79.4% | 1137 |
| TGTX@2013-05-30 | TGTX | 0.121% | -77.3% | 900 |
| KPTI@2013-11-06 | KPTI | -0.112% | 71.4% | 401 |
| BBT@2004-01-02 | TFC | -0.109% | 69.6% | 2410 |
| ZONA@2004-01-02 | RPRX | 0.107% | -68.3% | 674 |
| SGY@2004-01-02 | SGY | 0.104% | -66.4% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00626 | 199.7% | 1.2496% | -79.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00470 | 172.2% | -0.8096% | 51.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00784 | -85.4% | -0.6693% | 42.7% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00763 | 81.6% | 0.6222% | -39.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00441 | 140.1% | 0.6185% | -39.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00635 | 87.0% | -0.5520% | 35.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00502 | 98.0% | 0.4921% | -31.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00624 | 77.5% | -0.4840% | 30.9% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00741 | -64.7% | -0.4794% | 30.6% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00910 | -49.5% | -0.4501% | 28.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.07 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **32,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
