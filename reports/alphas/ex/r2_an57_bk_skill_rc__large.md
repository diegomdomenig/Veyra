# r2_an57_bk_skill_rc__large

As main, ranks 1-1,000 only.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 10.2% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.54 |
| residual Sharpe after momentum and reversal | 0.45 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.60 |
| rank IC x 100 | 0.03 | 0.09 |
| IC t-stat | 0.82 | 2.16 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.88 |
| Sharpe, gross, best-net half-life | 0.31 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.19 |
| best-net half-life | 2 | 0 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.45** | 0.09 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.51 | 0.45 | 0.09 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.08 | 0.07 | 0.02 | -0.03 | -0.09 | 0.18 | -0.04 | 0.08 | -0.03 | -0.05 | -0.06 | -0.11 | -0.04 | 0.03 | 0.07 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.51 | -0.88% | 1.95% | 15.5% |
| 2 | -0.31 | 0.31 | -0.76% | 1.28% | 10.2% |
| 5 | -0.35 | 0.19 | -0.82% | 1.00% | 8.0% |
| 10 | -0.41 | 0.06 | -0.91% | 0.79% | 6.3% |
| 20 | -0.43 | 0.00 | -0.84% | 0.60% | 4.8% |
| 40 | -0.39 | 0.01 | -0.69% | 0.46% | 3.6% |
| 60 | -0.32 | 0.06 | -0.54% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.01 | 0.03 | 0.03 | 0.03 | 0.01 | 0.02 | 0.02 | 0.02 | 0.05 | 0.03 | 0.02 | 0.03 | 0.01 | -0.01 | -0.01 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.89 | 1.01 | 1.89 | 1.01 | 1.67 | 1.03 |
| 2013 | 0.24 | 2.66 | 1.72 | 2.66 | 1.72 | 2.40 | 1.70 |
| 2014 | -0.13 | 0.39 | -0.76 | 0.39 | -0.76 | 0.56 | -0.30 |
| 2015 | 0.01 | 2.11 | 1.10 | 2.11 | 1.10 | 1.62 | 0.92 |
| 2016 | -0.09 | -1.01 | -1.92 | -1.01 | -1.92 | -1.63 | -2.30 |
| 2017 | 0.14 | 1.10 | 0.04 | 1.10 | 0.04 | 1.17 | 0.37 |
| 2018 | -0.01 | -0.03 | -0.89 | -0.03 | -0.89 | 0.21 | -0.42 |
| 2019 | -0.11 | -0.82 | -1.66 | -0.82 | -1.66 | -1.19 | -1.80 |
| 2020 | 0.24 | 0.40 | -0.25 | 0.40 | -0.25 | -0.37 | -0.85 |
| 2021 | 0.09 | -0.60 | -1.28 | -0.60 | -1.28 | -0.29 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.41% against 1.32%).
- Against the market: long side 0.33% a year (Sharpe 0.12), short side 0.99% (Sharpe 0.36; positive = its names lagged the market); long share 25%. Raw: long 8.21%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.11% | 0.22 | 0.02 |
| mid | 44% | 0.58% | 0.43 | 0.22 |
| high | 48% | 0.64% | 0.27 | 0.76 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.146% | -11.0% | 896 |
| GME@2004-01-02 | GME | -0.137% | -10.3% | 364 |
| RIG@2004-01-02 | RIG | 0.124% | 9.3% | 1014 |
| TRGP@2010-12-07 | TRGP | 0.122% | 9.2% | 774 |
| TGT@2004-01-02 | TGT | 0.119% | 9.0% | 941 |
| FTN@2004-01-02 | FHN | -0.113% | -8.6% | 691 |
| TSLA@2010-06-29 | TSLA | 0.111% | 8.4% | 1533 |
| PAAS@2004-01-02 | PAAS | -0.104% | -7.9% | 877 |
| F@2004-01-02 | F | -0.098% | -7.4% | 1109 |
| DB@2004-01-02 | DB | 0.096% | 7.3% | 594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00620 | 134.8% | -0.8356% | -6.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.01018 | -66.0% | 0.6716% | 5.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00836 | 70.0% | 0.5855% | 4.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01014 | -53.9% | -0.5463% | -4.1% |  |
| 2012-04-27 | MDRX@2004-01-02 | MDRX | -0.01403 | -35.7% | 0.5012% | 3.8% |  |
| 2012-02-24 | VVUS@2004-01-02 | VVUS | 0.02698 | 18.2% | 0.4897% | 3.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00470 | 103.9% | -0.4880% | -3.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.01002 | 42.4% | -0.4254% | -3.2% |  |
| 2019-07-24 | SNAP@2017-03-02 | SNAP | 0.02176 | 18.7% | 0.4079% | 3.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00857 | 46.3% | -0.3972% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.00 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **93,627**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
