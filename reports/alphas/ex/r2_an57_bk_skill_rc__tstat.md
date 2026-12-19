# r2_an57_bk_skill_rc__tstat

As main with the skill as a t-statistic (mean / standard error over the realised events, 3+ events) in place of the shrunk mean.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 9.7% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.08% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.46 |
| residual Sharpe after momentum and reversal | 0.52 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.56 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 2.13 | 3.02 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.57 |
| Sharpe, gross, best-net half-life | 0.49 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.52** | 0.11 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.56 | 0.52 | 0.11 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.06 | 0.07 | 0.01 | -0.01 | -0.12 | 0.21 | -0.05 | 0.07 | -0.01 | -0.10 | -0.11 | -0.10 | -0.05 | 0.01 | 0.10 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.56 | -0.57% | 1.73% | 13.7% |
| 2 | -0.13 | 0.49 | -0.31% | 1.22% | 9.7% |
| 5 | -0.16 | 0.38 | -0.36% | 0.97% | 7.7% |
| 10 | -0.26 | 0.23 | -0.55% | 0.78% | 6.2% |
| 20 | -0.30 | 0.15 | -0.57% | 0.60% | 4.8% |
| 40 | -0.30 | 0.12 | -0.52% | 0.47% | 3.7% |
| 60 | -0.29 | 0.11 | -0.48% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.10 | 0.11 | 0.08 | 0.08 | 0.06 | 0.06 | 0.05 | 0.02 | 0.04 | 0.03 | 0.04 | 0.05 | 0.01 | -0.01 | 0.02 | -0.00 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.88 | 0.08 | 0.88 | 0.08 | 0.82 | 0.21 |
| 2013 | 0.26 | 2.32 | 1.30 | 2.32 | 1.30 | 1.73 | 0.95 |
| 2014 | -0.00 | 1.76 | 0.81 | 1.76 | 0.81 | 1.60 | 0.86 |
| 2015 | 0.25 | 2.10 | 1.19 | 2.10 | 1.19 | 1.33 | 0.63 |
| 2016 | 0.08 | -0.60 | -1.50 | -0.60 | -1.50 | -0.69 | -1.38 |
| 2017 | 0.09 | 1.14 | 0.24 | 1.14 | 0.24 | 1.33 | 0.62 |
| 2018 | -0.11 | -1.11 | -1.92 | -1.11 | -1.92 | -0.48 | -1.12 |
| 2019 | 0.12 | 0.14 | -0.63 | 0.14 | -0.63 | 0.09 | -0.52 |
| 2020 | 0.09 | 0.14 | -0.44 | 0.14 | -0.44 | -0.22 | -0.68 |
| 2021 | 0.21 | 0.01 | -0.62 | 0.01 | -0.62 | 0.31 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 10% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.54% against 1.41%).
- Against the market: long side 1.56% a year (Sharpe 0.81), short side -0.16% (Sharpe -0.07; positive = its names lagged the market); long share 111%. Raw: long 9.45%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.31% | 0.26 | 0.16 |
| mid | 42% | 0.60% | 0.39 | 0.31 |
| high | 36% | 0.50% | 0.28 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.124% | 8.8% | 1066 |
| DK@2006-05-04 | DK | -0.118% | -8.4% | 1076 |
| APA@2004-01-02 | APA | -0.108% | -7.7% | 890 |
| BOLD@2016-07-20 |  | 0.098% | 7.0% | 163 |
| SPWRA@2008-09-30 | SPWR | 0.098% | 6.9% | 751 |
| GEOY@2006-09-14 | GEOY | -0.093% | -6.6% | 155 |
| ANF@2004-01-02 | ANF | 0.087% | 6.1% | 1210 |
| FOLD@2007-05-31 | FOLD | 0.085% | 6.0% | 300 |
| RIG@2004-01-02 | RIG | 0.081% | 5.7% | 1041 |
| TGT@2004-01-02 | TGT | 0.079% | 5.6% | 979 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00719 | 106.0% | 0.7623% | 5.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01089 | 54.5% | -0.5929% | -4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00347 | 134.8% | -0.4682% | -3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00437 | 99.8% | -0.4364% | -3.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00495 | 87.0% | -0.4309% | -3.1% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00648 | 62.4% | 0.4042% | 2.9% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.01291 | -30.6% | -0.3946% | -2.8% |  |
| 2012-04-27 | MDRX@2004-01-02 | MDRX | -0.01099 | -35.7% | 0.3924% | 2.8% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | -0.00811 | 48.3% | -0.3917% | -2.8% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.00914 | 41.6% | -0.3802% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **93,431**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
