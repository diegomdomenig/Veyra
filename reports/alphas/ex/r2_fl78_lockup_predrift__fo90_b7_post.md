# r2_fl78_lockup_predrift__fo90_b7_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale by selling holders only; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 56% / 45% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0534 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -2.62 |
| annual return, net of 5 bps | 2.15% |
| daily turnover | 28.2% |
| cost-model cost a year | 29.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.55% / 6.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.81 |
| residual Sharpe after momentum and reversal | 0.76 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.78 |
| rank IC x 100 | -0.11 | 0.00 |
| IC t-stat | -0.49 | 0.00 |
| P&L t-stat, gross, unsmoothed | 2.08 | 2.34 |
| Sharpe, gross, best-net half-life | 0.71 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.76** | -0.14 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.76 | -0.14 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.06 | 0.00 | 0.01 | -0.10 | -0.07 | 0.01 | -0.02 | -0.04 | 0.01 | 0.04 | 0.02 | -0.01 | -0.04 | 0.02 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.71 | 2.15% | 3.56% | 28.2% |
| 2 | 0.16 | 0.51 | 1.23% | 2.34% | 18.6% |
| 5 | 0.05 | 0.32 | 0.31% | 1.58% | 12.5% |
| 10 | -0.12 | 0.12 | -0.65% | 1.08% | 8.6% |
| 20 | -0.15 | 0.06 | -0.70% | 0.73% | 5.8% |
| 40 | -0.07 | 0.12 | -0.28% | 0.52% | 4.1% |
| 60 | -0.06 | 0.13 | -0.24% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.06 | -0.05 | 0.12 | 0.19 | 0.23 | 0.16 | -0.01 | -0.18 | -0.19 | -0.22 | -0.28 | -0.36 | -0.33 | -0.10 | -0.13 | -0.07 | -0.09 | -0.14 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.05 | -0.47 | -0.05 | -0.47 | -0.05 | -0.47 |
| 2013 | -0.75 | 1.41 | 0.85 | 1.41 | 0.85 | 1.41 | 0.85 |
| 2014 | -0.19 | 0.34 | -0.29 | 0.34 | -0.29 | 0.34 | -0.29 |
| 2015 | 1.14 | -0.21 | -0.77 | -0.21 | -0.77 | -0.21 | -0.77 |
| 2016 | -0.55 | 1.12 | 0.70 | 1.12 | 0.70 | 1.12 | 0.70 |
| 2017 | 0.24 | -0.59 | -1.16 | -0.59 | -1.16 | -0.59 | -1.16 |
| 2018 | -0.09 | 0.98 | 0.54 | 0.98 | 0.54 | 0.98 | 0.54 |
| 2019 | 0.42 | 0.59 | 0.15 | 0.59 | 0.15 | 0.59 | 0.15 |
| 2020 | -0.90 | 1.68 | 1.40 | 1.68 | 1.40 | 1.68 | 1.40 |
| 2021 | -0.33 | 1.18 | 0.68 | 1.18 | 0.68 | 1.18 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 41% of the gross P&L (56% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 5.53% against 5.94%).
- Against the market: long side -0.55% a year (Sharpe -0.16), short side 6.50% (Sharpe 0.73; positive = its names lagged the market); long share -9%. Raw: long 7.04%, short -1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 4.00% | 0.89 | 0.25 |
| mid | 38% | 2.27% | 0.36 | 0.34 |
| high | -5% | -0.33% | -0.06 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AER@2006-11-21 | AER | 2.120% | 35.7% | 2292 |
| RIG@2004-01-02 | RIG | 0.682% | 11.5% | 1770 |
| JAZZ@2007-06-01 | JAZZ | -0.682% | -11.5% | 2292 |
| D@2004-01-02 | D | -0.612% | -10.3% | 2292 |
| OPK@2007-06-13 | OPK | 0.587% | 9.9% | 1212 |
| MDCA@2004-01-02 | MDCA | 0.561% | 9.4% | 631 |
| LBRT@2018-01-12 | LBRT | 0.523% | 8.8% | 288 |
| EDIT@2016-02-03 | EDIT | -0.520% | -8.8% | 1123 |
| TTEC@2004-01-02 | TTEC | 0.509% | 8.6% | 2292 |
| DVN@2004-01-02 | DVN | -0.497% | -8.4% | 2292 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | AER@2006-11-21 | AER | -0.20898 | -32.9% | 6.8841% | 11.6% |  |
| 2012-04-27 | JAZZ@2007-06-01 | JAZZ | -0.43126 | 14.4% | -6.2209% | -10.5% |  |
| 2018-10-26 | SGEN@2004-01-02 | SGEN | -0.36262 | -15.4% | 5.5766% | 9.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.08094 | -59.5% | 4.8180% | 8.1% |  |
| 2018-01-02 | EDIT@2016-02-03 | EDIT | -0.31573 | 11.7% | -3.6884% | -6.2% |  |
| 2020-03-17 | AER@2006-11-21 | AER | -0.21640 | -16.2% | 3.5098% | 5.9% |  |
| 2012-09-20 | IHS@2005-11-11 | IHS | -0.17920 | -17.8% | 3.1843% | 5.4% |  |
| 2020-07-13 | PLUG@2004-01-02 | PLUG | -0.29049 | -10.6% | 3.0923% | 5.2% |  |
| 2013-10-08 | CLNE@2007-05-25 | CLNE | -0.24679 | -12.4% | 3.0588% | 5.2% |  |
| 2012-07-27 | CFX@2008-05-08 | CFX | -0.40537 | 7.4% | -2.9926% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.06 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **69,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
