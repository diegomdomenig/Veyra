# r2_ow67_13d_first_fast__ann_ctrl

Control for OW67: the announcement-day move without a 13D. Per event, 5 names of the same $-volume decile, no OW67 event in 21 sessions, with the closest industry-relative close K-1 -> 15:30 K return; v held 5 sessions.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.40 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 300% / 49% / 27% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0166 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -3.03 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 23.7% |
| cost-model cost a year | 17.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.19% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.53 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.34 | 0.24 |
| residual Sharpe after momentum and reversal | 0.57 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.45 |
| rank IC x 100 | 0.29 | -0.17 |
| IC t-stat | 1.18 | -0.89 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.74 |
| Sharpe, gross, best-net half-life | 0.50 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.05 |
| best-net half-life | 2 | 5 |
| style R² | 0.01 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.57** | -0.04 | -0.10 | 0.01 |
| unsmoothed (h0) | 0.34 | 0.40 | -0.01 | -0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | -0.00 | 0.03 | -0.02 | 0.00 | -0.03 | 0.09 | -0.06 | 0.02 | 0.04 | 0.01 | -0.01 | 0.01 | -0.04 | 0.01 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.34 | -3.35% | 4.82% | 38.2% |
| 2 | -0.17 | 0.50 | -0.81% | 2.98% | 23.7% |
| 5 | -0.18 | 0.34 | -0.70% | 1.78% | 14.1% |
| 10 | -0.21 | 0.23 | -0.64% | 1.11% | 8.8% |
| 20 | -0.27 | 0.12 | -0.65% | 0.71% | 5.6% |
| 40 | -0.33 | 0.03 | -0.69% | 0.50% | 4.0% |
| 60 | -0.34 | -0.00 | -0.70% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.11 | -0.05 | 0.22 | -0.02 | -0.28 | -0.11 | -0.27 | -0.39 | -0.16 | 0.09 | -0.02 | 0.15 | 0.28 | -0.03 | 0.02 | 0.07 | -0.16 | -0.30 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.74 | 1.64 | 0.86 | 1.11 | -0.08 | 1.64 | 0.86 |
| 2013 | 0.11 | 0.06 | -0.79 | 0.83 | -0.50 | 0.06 | -0.79 |
| 2014 | 0.79 | 0.64 | -0.25 | 0.72 | -0.55 | 0.64 | -0.25 |
| 2015 | 1.10 | -0.69 | -1.57 | -0.19 | -1.76 | -0.69 | -1.57 |
| 2016 | -1.06 | 0.97 | 0.48 | 0.15 | -0.66 | 0.97 | 0.48 |
| 2017 | 0.13 | 0.60 | -0.33 | 0.58 | -0.73 | 0.60 | -0.33 |
| 2018 | 0.08 | 0.42 | -0.53 | -0.31 | -1.45 | 0.42 | -0.53 |
| 2019 | 0.17 | 0.40 | -0.17 | 0.86 | 0.03 | 0.40 | -0.17 |
| 2020 | -0.12 | 0.49 | 0.07 | -0.15 | -0.79 | 0.49 | 0.07 |
| 2021 | 2.55 | 0.37 | -0.28 | 0.28 | -0.66 | 0.37 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: 300% of the gross P&L (49% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.72% against 2.41%).
- Against the market: long side 2.19% a year (Sharpe 0.43), short side 0.19% (Sharpe 0.09; positive = its names lagged the market); long share 92%. Raw: long 8.61%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.55% | 0.44 | 0.32 |
| mid | 62% | 1.48% | 0.35 | 0.33 |
| high | -26% | -0.63% | -0.24 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TMSTw@2014-06-19 | TMST | 0.509% | 21.2% | 1093 |
| AIMT@2015-08-06 |  | 0.413% | 17.2% | 882 |
| WOR@2004-01-02 | WOR | 0.253% | 10.5% | 2333 |
| OSTK@2004-01-02 | OSTK | -0.209% | -8.7% | 2001 |
| GNRC@2010-02-11 | GNRC | 0.186% | 7.7% | 2333 |
| CY@2004-01-02 |  | -0.177% | -7.3% | 1962 |
| ARNA@2004-01-02 | ARNA | 0.168% | 7.0% | 1466 |
| STRA@2004-01-02 | STRA | -0.167% | -6.9% | 2333 |
| PFGC@2015-10-01 | PFGC | -0.161% | -6.7% | 1154 |
| XONE@2013-02-07 |  | -0.157% | -6.5% | 1122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02601 | 171.6% | 4.4632% | 18.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.05144 | 75.0% | 3.8557% | 16.0% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.04045 | 42.6% | 1.7251% | 7.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.01821 | 84.2% | 1.5335% | 6.4% |  |
| 2019-06-17 | BID@2004-01-02 | BID | 0.02433 | 58.6% | 1.4257% | 5.9% |  |
| 2020-05-05 | IPGP@2006-12-13 | IPGP | 0.06740 | 21.0% | 1.4168% | 5.9% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.03259 | -42.1% | -1.3733% | -5.7% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | 0.03305 | 40.0% | 1.3214% | 5.5% |  |
| 2016-02-04 | THRX@2004-10-05 | INVA | 0.05337 | 22.0% | 1.1729% | 4.9% |  |
| 2019-10-23 | VCYT@2013-10-30 | VCYT | 0.06996 | -15.7% | -1.0971% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 242% of the gross P&L (52% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.57% against 1.65%).
- Against the market: long side 0.68% a year (Sharpe 0.13), short side 0.96% (Sharpe 0.45; positive = its names lagged the market); long share 42%. Raw: long 5.89%, short -4.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.42% | 0.12 | 0.26 |
| mid | 105% | 1.74% | 0.39 | 0.27 |
| high | -30% | -0.50% | -0.17 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | 0.428% | 25.8% | 373 |
| PBYI@2012-10-19 | PBYI | 0.350% | 21.2% | 1486 |
| TMSTw@2014-06-19 | TMST | 0.345% | 20.9% | 902 |
| ARNA@2004-01-02 | ARNA | 0.278% | 16.8% | 1186 |
| PAH@2014-01-23 | ESI | -0.247% | -14.9% | 1319 |
| CRC@2014-12-01 | CRC | 0.236% | 14.2% | 735 |
| WOR@2004-01-02 | WOR | 0.232% | 14.0% | 1907 |
| BPOP@2004-01-02 | BPOP | 0.215% | 13.0% | 1827 |
| CRSP@2016-10-19 | CRSP | 0.213% | 12.9% | 699 |
| SMP@2004-01-02 | SMP | -0.207% | -12.5% | 1827 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.04123 | 75.0% | 3.0905% | 18.7% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.07898 | 27.8% | 2.1963% | 13.3% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | 0.04477 | 40.0% | 1.7902% | 10.8% |  |
| 2020-02-26 | MRNA@2018-12-07 | MRNA | 0.07685 | 22.7% | 1.7465% | 10.6% |  |
| 2020-05-05 | IPGP@2006-12-13 | IPGP | 0.08262 | 21.0% | 1.7367% | 10.5% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.04046 | 42.6% | 1.7253% | 10.4% |  |
| 2018-09-24 | SPPI@2004-01-02 | SPPI | 0.07391 | -22.7% | -1.6748% | -10.1% |  |
| 2020-03-24 | BPOP@2004-01-02 | BPOP | 0.07398 | 20.1% | 1.4864% | 9.0% |  |
| 2020-03-24 | HTZ@2006-11-16 | HTZ | 0.05916 | 24.8% | 1.4655% | 8.9% |  |
| 2016-02-08 | PAH@2014-01-23 | PAH | 0.08019 | -18.2% | -1.4610% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.24 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **54,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
