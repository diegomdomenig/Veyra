# r2_an33_pt_rev_net_of_price__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 20% / 44% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 1.69% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.94 |
| residual Sharpe after momentum and reversal | 0.78 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.97 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 1.21 | 1.69 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.93 |
| Sharpe, gross, best-net half-life | 0.68 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.55 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.78** | -0.03 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.78 | -0.03 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.10 | 0.01 | 0.03 | -0.01 | 0.01 | -0.02 | -0.06 | -0.00 | -0.09 | 0.01 | 0.05 | 0.01 | 0.04 | -0.04 | 0.02 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.80 | 0.69% | 1.93% | 15.3% |
| 2 | 0.31 | 0.73 | 1.06% | 1.22% | 9.7% |
| 5 | 0.31 | 0.68 | 1.01% | 0.95% | 7.6% |
| 10 | 0.25 | 0.58 | 0.74% | 0.77% | 6.1% |
| 20 | 0.08 | 0.39 | 0.22% | 0.60% | 4.8% |
| 40 | -0.07 | 0.23 | -0.17% | 0.48% | 3.8% |
| 60 | -0.17 | 0.13 | -0.38% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.04 | 0.00 | 0.01 | -0.00 | 0.02 | 0.01 | -0.02 | 0.01 | 0.01 | -0.02 | 0.00 | 0.02 | 0.00 | -0.02 | 0.01 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.53 | 0.03 | 0.53 | 0.03 | 0.49 | 0.19 |
| 2013 | 0.22 | 0.69 | -0.25 | 0.69 | -0.25 | -0.58 | -1.19 |
| 2014 | 0.01 | 0.95 | 0.30 | 0.95 | 0.30 | 0.91 | 0.45 |
| 2015 | 0.24 | 3.18 | 2.61 | 3.18 | 2.61 | 3.16 | 2.80 |
| 2016 | 0.10 | 0.83 | 0.32 | 0.83 | 0.32 | 0.17 | -0.18 |
| 2017 | -0.12 | 0.56 | -0.00 | 0.56 | -0.00 | 0.24 | -0.03 |
| 2018 | 0.02 | -0.68 | -1.28 | -0.68 | -1.28 | 0.72 | 0.40 |
| 2019 | 0.04 | 0.95 | 0.25 | 0.95 | 0.25 | 0.53 | 0.07 |
| 2020 | -0.12 | 0.08 | -0.71 | 0.08 | -0.71 | -0.46 | -0.93 |
| 2021 | 0.04 | 0.79 | 0.05 | 0.79 | 0.05 | 1.08 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 101% of the gross P&L (20% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.91% against 2.86%).
- Against the market: long side 0.82% a year (Sharpe 0.26), short side 2.02% (Sharpe 0.62; positive = its names lagged the market); long share 29%. Raw: long 8.46%, short -5.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.43% | 0.73 | 0.02 |
| mid | -9% | -0.25% | -0.14 | 0.20 |
| high | 93% | 2.68% | 0.83 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.594% | 20.7% | 290 |
| VRTX@2004-01-02 | VRTX | -0.307% | -10.7% | 1064 |
| SOLR@2008-07-24 |  | 0.271% | 9.5% | 19 |
| MU@2004-01-02 | MU | 0.248% | 8.7% | 1661 |
| STX@2004-01-02 | STX | 0.247% | 8.6% | 1179 |
| NFX@2004-01-02 | NFX | 0.231% | 8.1% | 438 |
| SWN@2004-01-02 | SWN | -0.219% | -7.6% | 376 |
| Z@2011-07-20 | Z | -0.218% | -7.6% | 1208 |
| CPA@2005-12-15 | CPA | 0.205% | 7.1% | 994 |
| P@2011-06-15 | P | 0.197% | 6.9% | 505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.04466 | 55.4% | -2.4723% | -8.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02255 | -55.0% | 1.2400% | 4.3% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.03456 | 34.4% | -1.1903% | -4.2% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.02431 | -47.8% | 1.1608% | 4.1% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.02223 | -48.7% | 1.0824% | 3.8% |  |
| 2018-01-25 | NTNX@2016-09-30 | NTNX | 0.12140 | -8.8% | -1.0639% | -3.7% |  |
| 2017-11-06 | HSIC@2004-01-02 | HSIC | 0.10720 | -9.8% | -1.0494% | -3.7% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.05607 | 18.5% | 1.0384% | 3.6% |  |
| 2018-02-16 | ANET@2014-06-06 | ANET | 0.05276 | -19.0% | -1.0018% | -3.5% |  |
| 2016-10-27 | GRPN@2011-11-04 | GRPN | 0.04466 | -22.1% | -0.9850% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **91,835**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
