# r2_fl31_voluntary_disclosure_abnormal__sil_large

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1; the more liquid half only (63-session dollar-volume rank through t-1).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 17% / 7% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 1.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.05 |
| residual Sharpe after momentum and reversal | 0.80 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.35 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.54 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.16 |
| Sharpe, gross, best-net half-life | 0.72 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.80** | 0.02 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.31 | 0.01 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.02 | 0.03 | -0.01 | -0.14 | 0.06 | 0.11 | 0.04 | 0.05 | -0.02 | -0.07 | -0.05 | -0.11 | 0.02 | 0.05 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.21 | -1.61% | 1.76% | 13.9% |
| 2 | -0.40 | 0.34 | -0.74% | 1.11% | 8.8% |
| 5 | -0.15 | 0.46 | -0.27% | 0.86% | 6.8% |
| 10 | 0.07 | 0.57 | 0.12% | 0.69% | 5.4% |
| 20 | 0.26 | 0.67 | 0.49% | 0.53% | 4.2% |
| 40 | 0.37 | 0.71 | 0.70% | 0.42% | 3.3% |
| 60 | 0.40 | 0.72 | 0.78% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | 0.00 | 0.01 | 0.03 | 0.03 | 0.04 | 0.04 | 0.07 | 0.08 | 0.08 | 0.11 | 0.08 | 0.07 | 0.05 | 0.06 | 0.08 | 0.09 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.26 | 1.91 | 0.22 | -0.90 | 2.26 | 1.91 |
| 2013 | -0.01 | -0.19 | -0.62 | -0.43 | -1.79 | -0.19 | -0.62 |
| 2014 | -0.02 | 0.44 | 0.14 | -0.23 | -1.69 | 0.44 | 0.14 |
| 2015 | -0.03 | -1.08 | -1.42 | -0.12 | -1.18 | -1.08 | -1.42 |
| 2016 | -0.02 | 1.40 | 1.09 | 0.74 | -0.31 | 1.40 | 1.09 |
| 2017 | -0.13 | 0.33 | -0.04 | 0.15 | -0.97 | 0.33 | -0.04 |
| 2018 | 0.06 | 1.16 | 0.81 | 0.33 | -0.70 | 1.16 | 0.81 |
| 2019 | -0.09 | -0.29 | -0.66 | 0.45 | -0.65 | -0.29 | -0.66 |
| 2020 | -0.01 | 1.57 | 1.29 | 1.07 | 0.17 | 1.57 | 1.29 |
| 2021 | -0.03 | 0.96 | 0.70 | -0.38 | -1.18 | 0.96 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 23% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.14% against 1.39%).
- Against the market: long side 0.21% a year (Sharpe 0.11), short side 1.18% (Sharpe 0.56; positive = its names lagged the market); long share 15%. Raw: long 8.07%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.04 | 0.01 |
| mid | 48% | 0.67% | 0.51 | 0.29 |
| high | 51% | 0.71% | 0.42 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.169% | 12.1% | 463 |
| LRCX@2004-01-02 | LRCX | 0.135% | 9.7% | 1584 |
| MELI@2007-08-10 | MELI | 0.128% | 9.2% | 2226 |
| LCC@2005-09-27 | AAL | -0.125% | -9.0% | 2516 |
| SEDG@2015-03-26 | SEDG | -0.121% | -8.7% | 665 |
| PBYI@2012-10-19 | PBYI | 0.117% | 8.4% | 1950 |
| AMC@2013-12-18 | AMC | -0.112% | -8.0% | 1007 |
| MRVL@2004-01-02 | MRVL | 0.108% | 7.8% | 1470 |
| TDG@2006-03-15 | TDG | -0.103% | -7.4% | 2517 |
| HPQ@2004-01-02 | HPQ | -0.095% | -6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00520 | 295.4% | 1.5355% | 11.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00286 | 199.7% | 0.5721% | 4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00467 | 95.2% | -0.4443% | -3.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00551 | 71.9% | -0.3965% | -2.9% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00598 | 62.5% | 0.3740% | 2.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00426 | 87.3% | 0.3721% | 2.7% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00606 | 59.0% | 0.3570% | 2.6% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00913 | 37.5% | 0.3420% | 2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00322 | 99.8% | -0.3213% | -2.3% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.00797 | 39.4% | 0.3141% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 125% of the gross P&L (12% of the absolute contributions); top 10 names: 141%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.33% against 0.40%).
- Against the market: long side -0.33% a year (Sharpe -0.16), short side 0.72% (Sharpe 0.34; positive = its names lagged the market); long share -84%. Raw: long 7.53%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 78% | 0.31% | 0.24 | 0.28 |
| high | 22% | 0.09% | 0.05 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NCLH@2013-01-18 | NCLH | 0.126% | 31.5% | 937 |
| RCL@2004-01-02 | RCL | -0.117% | -29.3% | 1077 |
| X@2004-01-02 | X | 0.113% | 28.4% | 1415 |
| AMC@2013-12-18 | AMC | -0.111% | -27.9% | 559 |
| LRCX@2004-01-02 | LRCX | 0.103% | 25.8% | 1584 |
| VIA.B@2004-01-02 | VIAC | 0.094% | 23.6% | 884 |
| SAGE@2014-07-18 | SAGE | 0.092% | 23.0% | 929 |
| MELI@2007-08-10 | MELI | 0.091% | 22.8% | 1828 |
| PLAY@2014-10-10 | PLAY | 0.087% | 21.7% | 415 |
| MRVL@2004-01-02 | MRVL | 0.087% | 21.7% | 1322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00325 | 199.7% | 0.6482% | 16.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00479 | 95.2% | -0.4565% | -11.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00592 | 71.9% | -0.4258% | -10.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00479 | 87.0% | -0.4163% | -10.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00529 | 70.0% | 0.3706% | 9.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00577 | -64.1% | 0.3699% | 9.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00456 | 77.5% | -0.3533% | -8.9% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.00815 | 43.0% | -0.3502% | -8.8% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00586 | -59.7% | 0.3496% | 8.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00355 | 98.0% | 0.3476% | 8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.02 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **32,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
