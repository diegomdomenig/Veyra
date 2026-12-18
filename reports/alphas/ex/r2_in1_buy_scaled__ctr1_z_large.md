# r2_in1_buy_scaled__ctr1_z_large

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 40 sessions, z-scored, traded in the more liquid half only.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.84 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 24% / 57% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 1.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.66 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.42 |
| residual Sharpe after momentum and reversal | 0.84 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.50 |
| rank IC x 100 | 0.21 | 0.13 |
| IC t-stat | 1.56 | 1.01 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.30 |
| Sharpe, gross, best-net half-life | 0.86 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.86 | **0.84** | 0.17 | -0.04 | 0.13 |
| unsmoothed (h0) | 0.45 | 0.47 | 0.15 | -0.08 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.19 | 0.01 | -0.02 | 0.08 | 0.31 | 0.08 | 0.24 | 0.03 | -0.25 | -0.28 | -0.28 | -0.30 | 0.19 | 0.23 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.45 | -0.50% | 1.43% | 11.4% |
| 2 | -0.13 | 0.37 | -0.33% | 1.00% | 7.9% |
| 5 | -0.09 | 0.35 | -0.22% | 0.80% | 6.4% |
| 10 | 0.01 | 0.40 | 0.03% | 0.64% | 5.1% |
| 20 | 0.24 | 0.57 | 0.54% | 0.50% | 3.9% |
| 40 | 0.48 | 0.77 | 1.03% | 0.39% | 3.1% |
| 60 | 0.58 | 0.86 | 1.23% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.22 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.25 | 0.25 | 0.27 | 0.26 | 0.26 | 0.28 | 0.28 | 0.31 | 0.32 | 0.32 | 0.29 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.15 | -0.13 | 0.89 | 0.44 | 0.15 | -0.13 |
| 2013 | -0.10 | 0.40 | -0.01 | -0.36 | -1.22 | 0.40 | -0.01 |
| 2014 | 0.62 | 0.00 | -0.40 | -1.17 | -2.03 | 0.00 | -0.40 |
| 2015 | -0.02 | 1.46 | 1.16 | 2.01 | 1.29 | 1.46 | 1.16 |
| 2016 | -0.37 | 1.41 | 1.15 | 0.06 | -0.49 | 1.41 | 1.15 |
| 2017 | 0.26 | 2.05 | 1.75 | 1.06 | 0.27 | 2.05 | 1.75 |
| 2018 | 0.06 | 1.91 | 1.63 | -0.10 | -0.88 | 1.91 | 1.63 |
| 2019 | 0.24 | 0.41 | 0.13 | 0.28 | -0.44 | 0.41 | 0.13 |
| 2020 | 0.27 | 1.32 | 1.10 | 2.09 | 1.60 | 1.32 | 1.10 |
| 2021 | 0.82 | -0.90 | -1.18 | -1.35 | -2.04 | -0.90 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.86

- Top 1% of name-days: 105% of the gross P&L (24% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.48% against 1.83%).
- Against the market: long side 0.74% a year (Sharpe 0.36), short side 1.09% (Sharpe 0.45; positive = its names lagged the market); long share 40%. Raw: long 8.61%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.03 | 0.01 |
| mid | 42% | 0.76% | 0.54 | 0.31 |
| high | 58% | 1.06% | 0.61 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.244% | 13.4% | 335 |
| AVII@2004-01-02 | SRPT | 0.217% | 11.9% | 2327 |
| MNK@2013-07-01 | MNK | 0.181% | 9.9% | 1301 |
| TDG@2006-03-15 | TDG | 0.153% | 8.4% | 2517 |
| OPK@2007-06-13 | OPK | 0.141% | 7.7% | 1141 |
| FAST@2004-01-02 | FAST | -0.134% | -7.3% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.127% | 6.9% | 2517 |
| CLF@2004-01-02 | CLF | 0.109% | 6.0% | 2222 |
| ACAD@2004-05-27 | ACAD | 0.101% | 5.5% | 2197 |
| ORI@2004-01-02 | ORI | -0.101% | -5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00739 | 199.7% | 1.4751% | 8.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00860 | -64.1% | 0.5516% | 3.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01042 | -50.5% | 0.5261% | 2.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01042 | 48.3% | 0.5035% | 2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00487 | 98.0% | 0.4768% | 2.6% |  |
| 2016-12-30 | OPK@2007-06-13 | OPK | -0.02068 | -18.8% | 0.3898% | 2.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00602 | 62.1% | -0.3741% | -2.1% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00952 | -39.2% | 0.3729% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00322 | 112.2% | 0.3607% | 2.0% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.00898 | 39.4% | 0.3539% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 65% of the gross P&L (29% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.85% against 1.18%).
- Against the market: long side -0.23% a year (Sharpe -0.09), short side 1.42% (Sharpe 0.49; positive = its names lagged the market); long share -19%. Raw: long 7.64%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 111% | 1.31% | 0.65 | 0.29 |
| high | -11% | -0.13% | -0.07 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.291% | 24.7% | 2225 |
| FAST@2004-01-02 | FAST | -0.135% | -11.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.132% | -11.2% | 906 |
| LTD@2004-01-02 |  | -0.131% | -11.1% | 2433 |
| TSLA@2010-06-29 | TSLA | 0.114% | 9.7% | 2517 |
| PLCE@2004-01-02 | PLCE | 0.110% | 9.4% | 1736 |
| OPK@2007-06-13 | OPK | 0.109% | 9.3% | 848 |
| MDCO@2004-01-02 |  | 0.102% | 8.7% | 1320 |
| LC@2014-12-11 | LC | -0.095% | -8.1% | 523 |
| APA@2004-01-02 | APA | -0.095% | -8.0% | 2495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01517 | 199.7% | 3.0297% | 25.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01285 | 67.6% | 0.8687% | 7.4% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01576 | -44.1% | -0.6950% | -5.9% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01625 | 35.7% | 0.5796% | 4.9% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01440 | 35.4% | -0.5090% | -4.3% |  |
| 2019-07-30 | CNX@2004-01-02 | CNX | 0.01925 | 26.3% | 0.5068% | 4.3% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | 0.01917 | 26.3% | 0.5039% | 4.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00777 | -64.1% | 0.4984% | 4.2% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.01708 | -26.3% | -0.4489% | -3.8% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01120 | 39.3% | -0.4402% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **14,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
