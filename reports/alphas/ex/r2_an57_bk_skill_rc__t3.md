# r2_an57_bk_skill_rc__t3

Top third of brokers only: x = a where p >= 2/3, DECAY 42.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / 26% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.52 |
| residual Sharpe after momentum and reversal | 0.52 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.65 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 2.54 | 3.23 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.82 |
| Sharpe, gross, best-net half-life | 0.47 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.03 |
| best-net half-life | 5 | 5 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.52** | 0.10 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.55 | 0.52 | 0.10 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | 0.05 | 0.02 | -0.01 | -0.09 | 0.18 | -0.05 | 0.07 | -0.02 | -0.09 | -0.08 | -0.10 | -0.04 | 0.00 | 0.08 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.55 | -0.43% | 1.85% | 14.7% |
| 2 | -0.05 | 0.49 | -0.14% | 1.27% | 10.1% |
| 5 | 0.00 | 0.47 | 0.01% | 1.01% | 8.0% |
| 10 | -0.10 | 0.33 | -0.25% | 0.81% | 6.4% |
| 20 | -0.20 | 0.20 | -0.44% | 0.62% | 4.9% |
| 40 | -0.29 | 0.09 | -0.56% | 0.48% | 3.8% |
| 60 | -0.31 | 0.06 | -0.56% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.08 | 0.09 | 0.10 | 0.10 | 0.08 | 0.07 | 0.10 | 0.08 | 0.07 | 0.07 | 0.06 | 0.03 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.14 | 0.48 | 1.14 | 0.48 | 0.90 | 0.49 |
| 2013 | 0.23 | 2.63 | 1.80 | 2.63 | 1.80 | 1.98 | 1.43 |
| 2014 | 0.01 | 1.05 | 0.26 | 1.05 | 0.26 | 1.03 | 0.52 |
| 2015 | 0.07 | 1.66 | 0.91 | 1.66 | 0.91 | 0.84 | 0.32 |
| 2016 | 0.12 | -0.39 | -1.11 | -0.39 | -1.11 | -0.24 | -0.72 |
| 2017 | 0.25 | 1.02 | 0.22 | 1.02 | 0.22 | 1.10 | 0.56 |
| 2018 | -0.12 | -1.51 | -2.25 | -1.51 | -2.25 | -0.19 | -0.69 |
| 2019 | 0.01 | 0.06 | -0.58 | 0.06 | -0.58 | 0.16 | -0.29 |
| 2020 | 0.02 | 0.22 | -0.37 | 0.22 | -0.37 | -0.67 | -1.07 |
| 2021 | 0.26 | 0.21 | -0.37 | 0.21 | -0.37 | 0.45 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.88% against 1.67%).
- Against the market: long side 1.57% a year (Sharpe 0.67), short side 0.08% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 9.45%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.53% | 0.35 | 0.16 |
| mid | 51% | 0.85% | 0.45 | 0.30 |
| high | 17% | 0.28% | 0.13 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.153% | 9.2% | 830 |
| APA@2004-01-02 | APA | -0.138% | -8.3% | 536 |
| FOLD@2007-05-31 | FOLD | 0.128% | 7.7% | 258 |
| BOLD@2016-07-20 |  | 0.120% | 7.2% | 121 |
| GEOY@2006-09-14 | GEOY | -0.116% | -7.0% | 119 |
| PAAS@2004-01-02 | PAAS | -0.115% | -6.9% | 613 |
| ANF@2004-01-02 | ANF | 0.106% | 6.4% | 747 |
| NFLX@2004-01-02 | NFLX | 0.104% | 6.2% | 736 |
| RIG@2004-01-02 | RIG | 0.099% | 5.9% | 783 |
| ARIA@2004-01-02 | ARIA | 0.095% | 5.7% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00739 | 130.4% | -0.9637% | -5.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00816 | 106.0% | 0.8653% | 5.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00770 | 97.6% | -0.7515% | -4.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00825 | 87.0% | -0.7174% | -4.3% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01114 | 54.5% | -0.6066% | -3.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00768 | 74.1% | 0.5692% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00408 | 134.8% | -0.5506% | -3.3% |  |
| 2017-07-07 | OCUL@2014-07-25 | OCUL | -0.02018 | -25.1% | 0.5055% | 3.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00936 | -53.9% | -0.5040% | -3.0% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01365 | -36.0% | -0.4912% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **93,501**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
