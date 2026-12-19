# r2_fc63_asset_growth_by_funding__cgap_z

__cgap with a winsorised z-score (sizes the bet by the gap).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -396% / 24% / -139% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0066 / 2.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.09 |
| residual Sharpe after momentum and reversal | 0.40 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.29 |
| rank IC x 100 | 0.01 | 0.59 |
| IC t-stat | 0.05 | 4.94 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.28 |
| Sharpe, gross, best-net half-life | 0.22 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.40** | -0.42 | -0.03 | 0.12 |
| unsmoothed (h0) | 0.22 | 0.40 | -0.42 | -0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.45 | 0.08 | 0.03 | -0.27 | -0.34 | 0.02 | -0.32 | 0.17 | 0.26 | 0.35 | 0.62 | 0.40 | -0.28 | 0.57 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.22 | 0.39% | 0.54% | 4.3% |
| 2 | 0.05 | 0.18 | 0.27% | 0.44% | 3.5% |
| 5 | 0.03 | 0.16 | 0.17% | 0.41% | 3.3% |
| 10 | 0.02 | 0.14 | 0.10% | 0.40% | 3.1% |
| 20 | 0.01 | 0.13 | 0.05% | 0.39% | 3.1% |
| 40 | 0.04 | 0.17 | 0.21% | 0.38% | 3.0% |
| 60 | 0.04 | 0.16 | 0.18% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | -0.01 | -0.01 | -0.00 | 0.00 | 0.01 | 0.01 | 0.01 | -0.00 | -0.01 | -0.01 | -0.02 | -0.03 | -0.02 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.56 | 0.25 | 0.56 | 0.25 | 0.56 | 0.25 |
| 2013 | -0.36 | 0.57 | 0.34 | 0.57 | 0.34 | 0.57 | 0.34 |
| 2014 | -0.12 | -0.13 | -0.29 | -0.13 | -0.29 | -0.13 | -0.29 |
| 2015 | -0.68 | 0.12 | -0.02 | 0.12 | -0.02 | 0.12 | -0.02 |
| 2016 | 0.93 | 1.80 | 1.68 | 1.80 | 1.68 | 1.80 | 1.68 |
| 2017 | -0.14 | -1.30 | -1.44 | -1.30 | -1.44 | -1.30 | -1.44 |
| 2018 | 0.33 | 0.68 | 0.51 | 0.68 | 0.51 | 0.68 | 0.51 |
| 2019 | 0.14 | -1.20 | -1.36 | -1.20 | -1.36 | -1.20 | -1.36 |
| 2020 | -0.12 | -0.94 | -1.05 | -0.94 | -1.05 | -0.94 | -1.05 |
| 2021 | 0.27 | 2.29 | 2.15 | 2.29 | 2.15 | 2.29 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -396% of the gross P&L (24% of the absolute contributions); top 10 names: -139%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.23% against 1.18%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side 0.80% (Sharpe 0.13; positive = its names lagged the market); long share 30%. Raw: long 8.22%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 1.83% | 0.67 | 0.36 |
| mid | -65% | -0.77% | -0.27 | 0.36 |
| high | 10% | 0.12% | 0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.246% | -20.8% | 2328 |
| ALNY@2004-05-28 | ALNY | -0.227% | -19.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.174% | -14.7% | 2412 |
| STRP@2013-08-01 |  | -0.156% | -13.2% | 565 |
| IMMU@2004-01-02 |  | -0.151% | -12.8% | 926 |
| ITMN@2004-01-02 |  | -0.141% | -11.9% | 568 |
| ICPT@2012-10-11 | ICPT | -0.140% | -11.9% | 2014 |
| TSLA@2010-06-29 | TSLA | -0.139% | -11.8% | 2420 |
| ACAD@2004-05-27 | ACAD | -0.139% | -11.7% | 2245 |
| CVNA@2017-04-28 | CVNA | -0.128% | -10.8% | 855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00491 | 281.1% | -1.3808% | -11.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00416 | 295.4% | -1.2278% | -10.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00626 | 168.1% | -1.0518% | -8.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00418 | 199.7% | -0.8358% | -7.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00530 | 151.2% | -0.8013% | -6.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00445 | 170.8% | -0.7607% | -6.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00275 | 230.9% | -0.6342% | -5.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00368 | 171.6% | -0.6309% | -5.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00380 | 145.0% | -0.5508% | -4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00266 | 193.5% | -0.5149% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | -0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **87,607**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
