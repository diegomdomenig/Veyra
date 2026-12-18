# r2_nw4_overnight_news_gap_drift__sign_h10

As __h10 with x = sign(g) (equal weights).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.06 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.15 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6440% / 25% / -5532% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.21 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.32 | -0.17 |
| residual Sharpe after momentum and reversal | -0.06 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.06 |
| rank IC x 100 | -0.05 | -0.05 |
| IC t-stat | -1.05 | -1.02 |
| P&L t-stat, gross, unsmoothed | -1.07 | -0.54 |
| Sharpe, gross, best-net half-life | -0.01 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.00 | **-0.06** | 0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.32 | -0.30 | 0.05 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | 0.02 | -0.00 | 0.02 | 0.09 | 0.09 | -0.05 | 0.02 | -0.01 | -0.03 | -0.01 | 0.01 | 0.04 | 0.02 | 0.03 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.32 | -7.58% | 5.31% | 42.1% |
| 2 | -0.78 | -0.11 | -3.85% | 3.07% | 24.3% |
| 5 | -0.63 | -0.02 | -2.42% | 2.07% | 16.4% |
| 10 | -0.58 | -0.05 | -1.80% | 1.39% | 11.0% |
| 20 | -0.50 | -0.06 | -1.31% | 0.90% | 7.2% |
| 40 | -0.38 | 0.00 | -0.87% | 0.62% | 4.9% |
| 60 | -0.37 | -0.01 | -0.81% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.02 | 0.03 | -0.03 | -0.00 | 0.06 | 0.06 | 0.01 | -0.01 | -0.04 | -0.03 | -0.08 | -0.02 | 0.00 | -0.04 | -0.01 | -0.04 | -0.01 | -0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.71 | -1.13 | -0.97 | -2.13 | -0.79 | -1.16 |
| 2013 | 0.05 | 1.34 | 0.88 | 1.68 | 0.70 | 0.99 | 0.57 |
| 2014 | -0.40 | -1.04 | -1.46 | -1.28 | -2.41 | -0.80 | -1.18 |
| 2015 | -0.11 | -0.27 | -0.69 | -1.27 | -2.35 | -0.32 | -0.71 |
| 2016 | -0.15 | -0.37 | -0.77 | -1.25 | -1.99 | -0.50 | -0.88 |
| 2017 | -0.04 | 0.91 | 0.51 | 0.56 | -0.28 | 1.28 | 0.91 |
| 2018 | 0.05 | 0.28 | -0.10 | -0.19 | -1.07 | 0.41 | 0.04 |
| 2019 | -0.08 | -0.14 | -0.48 | -0.81 | -1.66 | 0.18 | -0.13 |
| 2020 | -0.02 | -0.44 | -0.78 | -0.67 | -1.43 | -0.81 | -1.13 |
| 2021 | 0.27 | 0.59 | 0.26 | 0.71 | -0.07 | 0.44 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.00

- Top 1% of name-days: -6440% of the gross P&L (25% of the absolute contributions); top 10 names: -5532%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.32% against 0.00%).
- Against the market: long side -0.22% a year (Sharpe -0.09), short side 0.25% (Sharpe 0.10; positive = its names lagged the market); long share -831%. Raw: long 7.64%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14531% | 0.64% | 0.47 | 0.26 |
| mid | -3902% | -0.17% | -0.11 | 0.33 |
| high | -10529% | -0.46% | -0.33 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.183% | 4181.9% | 1257 |
| PBYI@2012-10-19 | PBYI | -0.151% | -3458.3% | 1924 |
| FCEL@2004-01-02 | FCEL | -0.142% | -3248.1% | 272 |
| PTCT@2013-06-20 | PTCT | -0.127% | -2902.9% | 1820 |
| ROSG@2007-02-27 | ROSG | -0.102% | -2334.3% | 63 |
| GME@2004-01-02 | GME | 0.093% | 2127.5% | 2223 |
| SGMO@2004-01-02 | SGMO | 0.091% | 2087.2% | 1786 |
| SRNE@2013-10-25 | SRNE | -0.087% | -1996.3% | 873 |
| ARWR@2004-09-03 | ARWR | 0.079% | 1805.6% | 1319 |
| NVAX@2004-01-02 | NVAX | -0.079% | -1794.1% | 940 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01048 | 72.9% | 0.7638% | 1745.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00244 | 295.4% | -0.7213% | -1648.7% |  |
| 2019-08-07 | ATNX@2017-06-14 | ATNX | -0.03314 | -20.2% | 0.6704% | 1532.3% |  |
| 2012-08-02 | ROSG@2007-02-27 | ROSG | 0.03151 | -19.0% | -0.5982% | -1367.3% |  |
| 2020-08-11 | ARCT@2017-11-16 | ARCT | -0.03349 | -16.4% | 0.5491% | 1255.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00497 | 103.9% | 0.5164% | 1180.4% |  |
| 2012-08-03 | ROSG@2007-02-27 | ROSG | 0.02898 | -17.2% | -0.4980% | -1138.4% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.01031 | 46.2% | 0.4758% | 1087.5% |  |
| 2015-08-13 | SRNE@2013-10-25 | SRNE | 0.02971 | -13.9% | -0.4120% | -941.6% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.02866 | -14.2% | -0.4060% | -928.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 118% of the gross P&L (12% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -2.11% against -2.03%).
- Against the market: long side -2.74% a year (Sharpe -0.53), short side 0.69% (Sharpe 0.13; positive = its names lagged the market); long share 134%. Raw: long 5.23%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | 0.95% | 0.25 | 0.26 |
| mid | 36% | -0.73% | -0.18 | 0.33 |
| high | 111% | -2.25% | -0.60 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 | ARIA | 0.483% | -23.9% | 307 |
| ATRA@2014-10-16 | ATRA | -0.464% | 22.9% | 158 |
| AVII@2004-01-02 | SRPT | -0.438% | 21.6% | 414 |
| NVAX@2004-01-02 | NVAX | -0.398% | 19.6% | 224 |
| ACOR@2006-02-10 | ACOR | -0.323% | 15.9% | 219 |
| NABI@2004-01-02 | VXRT | 0.271% | -13.4% | 58 |
| GEB@2004-01-02 | INO | -0.253% | 12.5% | 269 |
| TSLA@2010-06-29 | TSLA | 0.244% | -12.0% | 518 |
| ENDP@2004-01-02 | ENDP | -0.227% | 11.2% | 230 |
| SNTA@2007-02-06 | MDGL | 0.221% | -10.9% | 91 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.03184 | -66.0% | 2.1008% | -10.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.04043 | -51.5% | -2.0809% | 10.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.04003 | -44.4% | 1.7792% | -8.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02083 | 77.5% | 1.6154% | -8.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01967 | 73.9% | -1.4528% | 7.2% |  |
| 2019-11-05 | EPZM@2013-05-31 | EPZM | 0.07659 | 18.5% | 1.4138% | -7.0% |  |
| 2017-08-25 | ADMS@2014-04-10 | ADMS | 0.03475 | 40.1% | 1.3918% | -6.9% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.02851 | -48.5% | 1.3826% | -6.8% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | -0.03244 | -41.2% | 1.3379% | -6.6% |  |
| 2020-05-26 | ATRA@2014-10-16 | ATRA | 0.05556 | -23.6% | -1.3093% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.11 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **43,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
