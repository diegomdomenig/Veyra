# r2_an1_rc_quiet_signed__sum

As main with x = the net number of quiet rating changes (not its sign).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 13% / -14% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.34 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.34 |
| residual Sharpe after momentum and reversal | 0.27 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.45 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 2.10 | 1.82 |
| P&L t-stat, gross, unsmoothed | 0.78 | 1.08 |
| Sharpe, gross, best-net half-life | 0.27 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.27** | 0.06 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.27 | 0.06 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | -0.02 | 0.02 | 0.06 | -0.03 | 0.21 | -0.20 | 0.07 | -0.03 | -0.14 | -0.07 | -0.02 | -0.01 | 0.08 | 0.12 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.27 | -2.58% | 3.15% | 25.0% |
| 2 | -0.73 | 0.10 | -1.98% | 2.00% | 15.8% |
| 5 | -0.64 | 0.06 | -1.56% | 1.46% | 11.6% |
| 10 | -0.54 | 0.08 | -1.14% | 1.06% | 8.4% |
| 20 | -0.37 | 0.16 | -0.69% | 0.74% | 5.9% |
| 40 | -0.25 | 0.21 | -0.42% | 0.53% | 4.2% |
| 60 | -0.15 | 0.27 | -0.26% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.08 | 0.06 | 0.06 | 0.05 | 0.05 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | 0.04 | 0.03 | 0.06 | 0.04 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.38 | 0.06 | 1.38 | 0.06 | -0.38 | -0.71 |
| 2013 | 0.42 | 2.70 | 1.31 | 2.70 | 1.31 | 2.15 | 1.61 |
| 2014 | 0.10 | 0.51 | -0.86 | 0.51 | -0.86 | 1.13 | 0.64 |
| 2015 | 0.11 | 1.11 | -0.17 | 1.11 | -0.17 | 1.55 | 1.07 |
| 2016 | 0.00 | 0.22 | -1.00 | 0.22 | -1.00 | -1.75 | -2.15 |
| 2017 | 0.20 | 0.74 | -0.47 | 0.74 | -0.47 | 1.71 | 1.18 |
| 2018 | 0.13 | -0.33 | -1.69 | -0.33 | -1.69 | -0.61 | -1.09 |
| 2019 | -0.01 | -0.08 | -1.14 | -0.08 | -1.14 | 0.70 | 0.19 |
| 2020 | -0.10 | -1.49 | -2.25 | -1.49 | -2.25 | -1.33 | -1.66 |
| 2021 | 0.15 | -0.31 | -1.35 | -0.31 | -1.35 | 1.75 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -80% of the gross P&L (13% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.99% against 0.81%).
- Against the market: long side 0.79% a year (Sharpe 0.32), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 96%. Raw: long 8.67%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.22% | -0.14 | 0.15 |
| mid | 85% | 0.69% | 0.34 | 0.32 |
| high | 42% | 0.34% | 0.16 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.151% | -18.5% | 959 |
| APA@2004-01-02 | APA | -0.125% | -15.3% | 669 |
| X@2004-01-02 | X | -0.109% | -13.4% | 884 |
| CREE@2004-01-02 | WOLF | -0.109% | -13.4% | 664 |
| AMD@2004-01-02 | AMD | 0.101% | 12.4% | 293 |
| INFN@2007-06-07 | INFN | -0.099% | -12.1% | 478 |
| EOG@2004-01-02 | EOG | 0.096% | 11.8% | 893 |
| ACHN@2006-10-26 | ACHN | 0.095% | 11.7% | 132 |
| DO@2004-01-02 | DO | 0.094% | 11.6% | 836 |
| NOI@2004-01-02 | NOV | 0.092% | 11.3% | 780 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01689 | 59.3% | -1.0019% | -12.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00367 | 199.7% | -0.7329% | -9.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01160 | -59.5% | -0.6902% | -8.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00592 | 112.4% | 0.6651% | 8.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01213 | -53.9% | -0.6532% | -8.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00474 | 130.4% | -0.6183% | -7.6% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01076 | 57.4% | -0.6182% | -7.6% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.01767 | -33.5% | 0.5924% | 7.3% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01613 | 35.4% | -0.5711% | -7.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00524 | 106.0% | 0.5551% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.18 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **87,005**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
