# r2_an1_rc_quiet_signed__nonews

Quiet by news only: rating changes without a NEWS / ERN article, moves ignored.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / -28% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.50 |
| residual Sharpe after momentum and reversal | 0.60 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.58 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 2.17 | 1.96 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.68 |
| Sharpe, gross, best-net half-life | 0.36 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.60** | 0.04 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.60 | 0.04 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.00 | -0.03 | 0.03 | 0.06 | -0.05 | 0.22 | -0.17 | 0.07 | -0.01 | -0.16 | -0.09 | -0.04 | -0.05 | 0.07 | 0.12 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.55 | -1.84% | 3.10% | 24.6% |
| 2 | -0.60 | 0.28 | -1.52% | 1.97% | 15.7% |
| 5 | -0.56 | 0.18 | -1.27% | 1.44% | 11.5% |
| 10 | -0.47 | 0.18 | -0.95% | 1.06% | 8.4% |
| 20 | -0.31 | 0.24 | -0.55% | 0.74% | 5.9% |
| 40 | -0.17 | 0.30 | -0.28% | 0.53% | 4.2% |
| 60 | -0.07 | 0.36 | -0.11% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.07 | 0.04 | 0.05 | 0.04 | 0.04 | 0.04 | 0.02 | 0.05 | 0.03 | 0.02 | 0.03 | 0.04 | 0.07 | 0.05 | 0.04 | -0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.29 | -0.10 | 1.29 | -0.10 | -0.57 | -0.93 |
| 2013 | 0.48 | 2.89 | 1.41 | 2.89 | 1.41 | 1.89 | 1.33 |
| 2014 | 0.29 | 0.96 | -0.45 | 0.96 | -0.45 | 1.41 | 0.89 |
| 2015 | 0.10 | 1.83 | 0.54 | 1.83 | 0.54 | 1.57 | 1.08 |
| 2016 | -0.04 | 0.33 | -0.93 | 0.33 | -0.93 | -1.68 | -2.09 |
| 2017 | 0.13 | 0.76 | -0.55 | 0.76 | -0.55 | 1.59 | 1.05 |
| 2018 | 0.09 | 0.02 | -1.36 | 0.02 | -1.36 | 0.14 | -0.34 |
| 2019 | 0.03 | 0.11 | -1.06 | 0.11 | -1.06 | 0.79 | 0.25 |
| 2020 | -0.04 | -1.29 | -2.19 | -1.29 | -2.19 | -1.25 | -1.59 |
| 2021 | 0.13 | 0.05 | -1.04 | 0.05 | -1.04 | 1.98 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.68% against 1.51%).
- Against the market: long side 0.87% a year (Sharpe 0.36), short side 0.65% (Sharpe 0.26; positive = its names lagged the market); long share 57%. Raw: long 8.75%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.02 | 0.15 |
| mid | 79% | 1.19% | 0.62 | 0.32 |
| high | 23% | 0.35% | 0.18 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.134% | -8.9% | 993 |
| BE@2018-07-25 | BE | 0.114% | 7.5% | 133 |
| X@2004-01-02 | X | -0.108% | -7.1% | 923 |
| SM@2004-01-02 | SM | -0.107% | -7.0% | 819 |
| OKE@2004-01-02 | OKE | -0.101% | -6.7% | 788 |
| TRGP@2010-12-07 | TRGP | 0.096% | 6.3% | 955 |
| OIS@2004-01-02 | OIS | -0.095% | -6.3% | 517 |
| WLL@2004-01-02 | WLL | 0.094% | 6.2% | 735 |
| INFN@2007-06-07 | INFN | -0.089% | -5.9% | 510 |
| APA@2004-01-02 | APA | -0.087% | -5.8% | 743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00354 | 199.7% | -0.7075% | -4.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01155 | -59.5% | -0.6872% | -4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00466 | 130.4% | -0.6072% | -4.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00571 | 106.0% | 0.6046% | 4.0% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.01307 | -42.7% | -0.5586% | -3.7% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.01445 | 38.2% | -0.5516% | -3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00445 | 112.4% | 0.5007% | 3.3% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.01057 | 46.6% | 0.4928% | 3.3% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01389 | 35.4% | -0.4919% | -3.3% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00855 | -53.9% | -0.4608% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.25 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **87,887**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
