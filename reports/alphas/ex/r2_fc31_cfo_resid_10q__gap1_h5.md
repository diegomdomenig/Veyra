# r2_fc31_cfo_resid_10q__gap1_h5

__h5 where the 10-Q came 1 business day after the release.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.47** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 19% / 17% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / 1.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 38% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.61 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.14 | 0.23 |
| residual Sharpe after momentum and reversal | 0.39 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.71 |
| rank IC x 100 | 0.15 | 0.11 |
| IC t-stat | 2.12 | 1.48 |
| P&L t-stat, gross, unsmoothed | -0.40 | 0.62 |
| Sharpe, gross, best-net half-life | 0.47 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.47 | **0.39** | 0.08 | 0.02 | 0.03 |
| unsmoothed (h0) | -0.14 | -0.16 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.01 | -0.05 | -0.01 | -0.03 | 0.13 | -0.07 | -0.03 | 0.04 | -0.06 | -0.06 | 0.00 | -0.02 | 0.11 | 0.05 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.14 | -3.82% | 3.14% | 24.9% |
| 2 | -0.20 | 0.40 | -0.74% | 2.09% | 16.6% |
| 5 | -0.67 | 0.06 | -1.64% | 1.62% | 12.9% |
| 10 | -0.63 | 0.07 | -1.53% | 1.50% | 11.9% |
| 20 | 0.05 | 0.47 | 0.10% | 0.69% | 5.4% |
| 40 | -0.06 | 0.28 | -0.13% | 0.45% | 3.6% |
| 60 | -0.04 | 0.29 | -0.08% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.17 | 0.06 | 0.04 | 0.03 | 0.08 | 0.17 | 0.18 | 0.15 | 0.05 | 0.03 | 0.06 | 0.07 | 0.11 | -0.02 | 0.02 | 0.08 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.63 | 0.23 | 0.18 | -1.17 | 0.63 | 0.23 |
| 2013 | 0.47 | 3.18 | 2.64 | 2.11 | 0.62 | 3.18 | 2.64 |
| 2014 | 0.13 | 0.58 | 0.08 | 1.19 | -0.08 | 0.58 | 0.08 |
| 2015 | 0.11 | 0.58 | 0.14 | 0.90 | -0.11 | 0.58 | 0.14 |
| 2016 | 0.68 | -2.32 | -2.72 | 1.18 | 0.20 | -2.32 | -2.72 |
| 2017 | 0.17 | -0.02 | -0.47 | -0.18 | -0.90 | -0.02 | -0.47 |
| 2018 | 0.30 | 2.39 | 1.97 | 0.13 | -0.90 | 2.39 | 1.97 |
| 2019 | -0.22 | 0.19 | -0.23 | 1.20 | 0.07 | 0.19 | -0.23 |
| 2020 | 0.15 | -1.85 | -2.19 | -1.73 | -2.12 | -1.85 | -2.19 |
| 2021 | -0.07 | 1.91 | 1.48 | -1.66 | -2.58 | 1.91 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.47

- Top 1% of name-days: -31% of the gross P&L (19% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.15% against 1.03%).
- Against the market: long side -0.29% a year (Sharpe -0.16), short side 1.29% (Sharpe 0.68; positive = its names lagged the market); long share -29%. Raw: long 7.36%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.28 |
| mid | 87% | 0.90% | 0.59 | 0.33 |
| high | 13% | 0.13% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NIHD@2004-01-02 | NIHD | -0.272% | -26.5% | 256 |
| FWLT@2005-06-03 |  | 0.176% | 17.1% | 395 |
| RSH@2004-01-02 | RSH | 0.171% | 16.7% | 68 |
| UNT@2004-01-02 | UNT | -0.127% | -12.3% | 1608 |
| HZNP@2011-07-28 | HZNP | 0.122% | 11.9% | 1965 |
| HAR@2004-01-02 |  | 0.116% | 11.3% | 1107 |
| TSRO@2012-06-28 |  | -0.114% | -11.1% | 1137 |
| AES@2004-01-02 | AES | 0.113% | 11.0% | 2322 |
| GVA@2004-01-02 | GVA | -0.108% | -10.5% | 2114 |
| BCEI@2011-12-15 |  | 0.103% | 10.0% | 855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-26 | NIHD@2004-01-02 | NIHD | 0.03590 | -23.2% | -0.8317% | -8.1% |  |
| 2012-03-06 | FWLT@2005-06-03 | FWLT | -0.10911 | -7.1% | 0.7697% | 7.5% |  |
| 2012-04-24 | RSH@2004-01-02 | RSH | -0.05797 | -10.6% | 0.6117% | 6.0% |  |
| 2012-07-26 | BIIB@2004-01-02 | BIIB | 0.20152 | 3.0% | 0.6041% | 5.9% |  |
| 2012-02-29 | NIHD@2004-01-02 | NIHD | 0.08566 | -5.6% | -0.4837% | -4.7% |  |
| 2012-04-17 | FWLT@2005-06-03 | FWLT | -0.11205 | 4.3% | -0.4789% | -4.7% |  |
| 2012-03-01 | FWLT@2005-06-03 | FWLT | -0.13757 | 3.4% | -0.4636% | -4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00237 | 193.5% | -0.4595% | -4.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00422 | 108.0% | -0.4562% | -4.4% |  |
| 2012-03-26 | GVA@2004-01-02 | GVA | 0.11147 | 3.8% | 0.4290% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 238% of the gross P&L (21% of the absolute contributions); top 10 names: 364%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.32% against -0.60%).
- Against the market: long side 0.80% a year (Sharpe 0.27), short side -1.41% (Sharpe -0.34; positive = its names lagged the market); long share -133%. Raw: long 2.34%, short -2.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -95% | 0.57% | 0.20 | 0.08 |
| mid | 196% | -1.19% | -0.31 | 0.10 |
| high | -2% | 0.01% | 0.00 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.881% | 145.9% | 80 |
| LE@2014-04-07 | LE | -0.361% | 59.7% | 9 |
| GMS@2016-05-26 | GMS | -0.338% | 56.0% | 21 |
| MIK@2014-06-27 | MIK | 0.282% | -46.6% | 7 |
| ERII@2008-07-02 | ERII | -0.281% | 46.5% | 57 |
| CPE@2004-01-02 | CPE | -0.254% | 42.1% | 82 |
| BLNK@2018-02-14 | BLNK | -0.194% | 32.1% | 5 |
| BIIB@2004-01-02 | BIIB | 0.185% | -30.6% | 130 |
| SIG@2004-11-16 | SIG | -0.182% | 30.2% | 9 |
| ANIK@2004-01-02 | ANIK | -0.174% | 28.8% | 30 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.21315 | 46.8% | -9.9823% | 165.5% |  |
| 2020-03-13 | KRYS@2017-09-20 | KRYS | 0.21315 | 14.8% | 3.1613% | -52.4% |  |
| 2020-03-12 | KRYS@2017-09-20 | KRYS | 0.11956 | -22.9% | -2.7350% | 45.3% |  |
| 2019-09-09 | MIK@2014-06-27 | MIK | 0.15875 | 16.5% | 2.6185% | -43.4% |  |
| 2015-03-10 | CPE@2004-01-02 | CPE | 0.17415 | -12.2% | -2.1274% | 35.3% |  |
| 2020-03-12 | ERII@2008-07-02 | ERII | 0.13045 | -16.0% | -2.0872% | 34.6% |  |
| 2018-12-10 | GMS@2016-05-26 | GMS | 0.19106 | -9.8% | -1.8768% | 31.1% |  |
| 2017-12-13 | LE@2014-04-07 | LE | -0.20283 | 9.0% | -1.8328% | 30.4% |  |
| 2019-09-09 | SIG@2004-11-16 | SIG | -0.15875 | 11.0% | -1.7526% | 29.0% |  |
| 2020-03-12 | CCRN@2004-01-02 | CCRN | -0.09036 | -18.0% | 1.6251% | -26.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.11 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **74,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
