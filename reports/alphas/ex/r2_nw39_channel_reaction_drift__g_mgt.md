# r2_nw39_channel_reaction_drift__g_mgt

Single group MGT (management): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 32% / -83% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.49 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.49 |
| residual Sharpe after momentum and reversal | 0.21 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.53 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 3.03 | 2.90 |
| P&L t-stat, gross, unsmoothed | 0.40 | 1.54 |
| Sharpe, gross, best-net half-life | 0.24 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.06 |
| best-net half-life | 60 | 2 |
| style R² | 0.09 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.21** | 0.18 | -0.07 | 0.07 |
| unsmoothed (h0) | 0.12 | 0.28 | 0.04 | -0.50 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.09 | 0.01 | -0.05 | 0.00 | 0.27 | 0.05 | 0.10 | 0.03 | -0.12 | -0.10 | -0.09 | -0.04 | 0.06 | 0.09 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.12 | -5.54% | 6.50% | 51.6% |
| 2 | -0.30 | 0.16 | -2.60% | 3.79% | 30.1% |
| 5 | -0.17 | 0.21 | -1.16% | 2.33% | 18.5% |
| 10 | -0.14 | 0.20 | -0.72% | 1.51% | 12.0% |
| 20 | -0.13 | 0.15 | -0.57% | 0.97% | 7.7% |
| 40 | -0.07 | 0.19 | -0.24% | 0.66% | 5.3% |
| 60 | -0.02 | 0.24 | -0.07% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.05 | 0.03 | 0.02 | 0.08 | 0.07 | 0.07 | 0.04 | 0.01 | 0.00 | 0.02 | 0.03 | -0.02 | 0.04 | 0.06 | 0.05 | 0.03 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.30 | -0.63 | 1.11 | 0.31 | -0.30 | -0.63 |
| 2013 | 0.21 | 1.27 | 0.94 | -0.87 | -1.95 | 1.27 | 0.94 |
| 2014 | -0.02 | -1.19 | -1.43 | -0.25 | -1.47 | -1.19 | -1.43 |
| 2015 | -0.04 | 0.81 | 0.50 | 0.46 | -0.50 | 0.81 | 0.50 |
| 2016 | 0.29 | -0.22 | -0.58 | 0.24 | -0.29 | -0.22 | -0.58 |
| 2017 | 0.14 | 0.78 | 0.50 | 0.56 | -0.36 | 0.78 | 0.50 |
| 2018 | -0.01 | 1.44 | 1.17 | -1.00 | -1.65 | 1.44 | 1.17 |
| 2019 | 0.04 | -1.28 | -1.53 | -0.88 | -1.53 | -1.28 | -1.53 |
| 2020 | 0.19 | 1.29 | 1.06 | 0.37 | -0.11 | 1.29 | 1.06 |
| 2021 | 0.34 | -0.09 | -0.27 | 0.81 | 0.18 | -0.09 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -115% of the gross P&L (32% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.84% against 0.74%).
- Against the market: long side -0.38% a year (Sharpe -0.15), short side 1.10% (Sharpe 0.44; positive = its names lagged the market); long share -52%. Raw: long 7.51%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 0.92% | 0.55 | 0.24 |
| mid | -17% | -0.12% | -0.06 | 0.30 |
| high | -8% | -0.06% | -0.03 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.290% | 39.3% | 879 |
| PBYI@2012-10-19 | PBYI | -0.245% | -33.2% | 1847 |
| SNAP@2017-03-02 | SNAP | -0.215% | -29.1% | 833 |
| PLUG@2004-01-02 | PLUG | -0.162% | -22.0% | 300 |
| ENDP@2004-01-02 | ENDP | -0.149% | -20.2% | 1653 |
| SGMS@2004-01-02 | SGMS | 0.147% | 19.9% | 2517 |
| TPIC@2016-07-22 | TPIC | -0.146% | -19.7% | 667 |
| OPK@2007-06-13 | OPK | -0.141% | -19.1% | 1166 |
| GTXw@2018-09-17 | GTX | 0.137% | 18.6% | 142 |
| UNFI@2004-01-02 | UNFI | -0.127% | -17.2% | 1584 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00904 | 295.4% | -2.6695% | -36.2% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | -0.03572 | -29.4% | 1.0492% | 14.2% |  |
| 2021-02-17 | APPY@2007-08-28 | RIOT | 0.03084 | 30.9% | 0.9536% | 12.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01467 | 64.4% | 0.9441% | 12.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01976 | 47.2% | 0.9316% | 12.6% |  |
| 2021-02-23 | APPY@2007-08-28 | RIOT | 0.03704 | -24.6% | -0.9128% | -12.4% |  |
| 2021-03-12 | AMRS@2010-09-28 | AMRS | 0.05641 | 14.6% | 0.8233% | 11.2% |  |
| 2021-03-01 | APPY@2007-08-28 | RIOT | 0.03323 | 22.5% | 0.7491% | 10.2% |  |
| 2021-03-09 | APPY@2007-08-28 | RIOT | 0.02164 | 33.8% | 0.7316% | 9.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00977 | -68.8% | 0.6724% | 9.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -233% of the gross P&L (16% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.76% against 1.17%).
- Against the market: long side 3.11% a year (Sharpe 0.43), short side -1.96% (Sharpe -0.30; positive = its names lagged the market); long share 269%. Raw: long 9.30%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.01 | 0.18 |
| mid | 176% | 2.06% | 0.36 | 0.23 |
| high | -72% | -0.84% | -0.13 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.028% | 87.9% | 94 |
| AER@2006-11-21 | AER | 0.826% | 70.7% | 7 |
| BA@2004-01-02 | BA | -0.620% | -53.0% | 311 |
| OPK@2007-06-13 | OPK | -0.552% | -47.2% | 375 |
| MMR@2004-01-02 | MMR | -0.418% | -35.8% | 10 |
| MDXG@2013-04-25 | MDXG | 0.410% | 35.0% | 40 |
| SNAP@2017-03-02 | SNAP | -0.397% | -34.0% | 38 |
| TSLA@2010-06-29 | TSLA | 0.396% | 33.9% | 713 |
| CRUS@2004-01-02 | CRUS | 0.376% | 32.2% | 39 |
| ATRA@2014-10-16 | ATRA | -0.358% | -30.6% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.15914 | 73.9% | 11.7531% | 100.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.04776 | 87.0% | -4.1549% | -35.6% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.10136 | -32.9% | 3.3389% | 28.6% |  |
| 2018-03-07 | FORM@2004-01-02 | FORM | -0.28227 | 10.7% | -3.0095% | -25.8% |  |
| 2020-11-09 | TCB@2004-01-02 | TCF | -0.15314 | 19.5% | -2.9855% | -25.6% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.07253 | 39.7% | -2.8818% | -24.7% |  |
| 2021-08-23 | RMG@2019-05-01 | RMO | 0.16276 | 17.5% | 2.8455% | 24.4% |  |
| 2020-09-22 | ACB@2018-10-23 | ACB | -0.16866 | 15.8% | -2.6686% | -22.8% |  |
| 2020-03-18 | PUMP@2017-03-17 | PUMP | -0.10613 | -24.9% | 2.6401% | 22.6% |  |
| 2021-03-15 | ICPT@2012-10-11 | ICPT | -0.18535 | 14.1% | -2.6113% | -22.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.18 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **76,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
