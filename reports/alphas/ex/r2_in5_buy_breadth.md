# r2_in5_buy_breadth

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; score NB / sqrt(ROSTER + 1) where NB >= 2, else 0; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -774% / 34% / 23% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.93 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.96% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.18 | -0.03 |
| residual Sharpe after momentum and reversal | -0.13 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | 0.01 |
| rank IC x 100 | 0.43 | 0.09 |
| IC t-stat | 2.33 | 0.70 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.11 |
| Sharpe, gross, best-net half-life | -0.40 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.18 | **-0.13** | -0.19 | 0.06 | 0.12 |
| unsmoothed (h0) | -0.18 | -0.13 | -0.19 | 0.06 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | -0.18 | -0.08 | 0.04 | 0.00 | -0.51 | -0.08 | -0.34 | -0.06 | 0.33 | 0.40 | 0.32 | 0.41 | -0.21 | 0.45 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.18 | -2.34% | 1.64% | 13.0% |
| 2 | -0.91 | -0.37 | -2.28% | 1.10% | 8.7% |
| 5 | -0.81 | -0.36 | -1.99% | 0.84% | 6.7% |
| 10 | -0.82 | -0.45 | -1.96% | 0.63% | 5.0% |
| 20 | -0.77 | -0.45 | -1.79% | 0.49% | 3.9% |
| 40 | -0.70 | -0.42 | -1.59% | 0.40% | 3.1% |
| 60 | -0.67 | -0.40 | -1.51% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.41 | 0.37 | 0.35 | 0.38 | 0.42 | 0.48 | 0.50 | 0.49 | 0.47 | 0.52 | 0.52 | 0.55 | 0.59 | 0.59 | 0.57 | 0.52 | 0.53 | 0.50 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -0.02 | -0.94 | -0.02 | -0.94 | -0.08 | -0.43 |
| 2013 | 0.36 | 1.19 | 0.30 | 1.19 | 0.30 | 0.26 | -0.09 |
| 2014 | 0.49 | -1.23 | -2.14 | -1.23 | -2.14 | -1.46 | -1.79 |
| 2015 | -0.05 | -1.51 | -2.10 | -1.51 | -2.10 | -1.79 | -2.02 |
| 2016 | -0.42 | 0.78 | 0.10 | 0.78 | 0.10 | 1.25 | 0.97 |
| 2017 | 0.72 | -0.21 | -0.99 | -0.21 | -0.99 | -0.39 | -0.72 |
| 2018 | 0.68 | -0.77 | -1.56 | -0.77 | -1.56 | -0.98 | -1.29 |
| 2019 | 0.99 | 0.75 | -0.05 | 0.75 | -0.05 | 0.99 | 0.73 |
| 2020 | 0.70 | -0.99 | -1.60 | -0.99 | -1.60 | -0.77 | -0.99 |
| 2021 | 0.36 | 0.57 | -0.16 | 0.57 | -0.16 | -0.63 | -0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.18

- Top 1% of name-days: -774% of the gross P&L (34% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.21% against -0.46%).
- Against the market: long side -0.78% a year (Sharpe -0.23), short side 0.30% (Sharpe 0.15; positive = its names lagged the market); long share 163%. Raw: long 7.15%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | 0.39% | 0.24 | 0.36 |
| mid | 147% | -0.68% | -0.41 | 0.32 |
| high | 38% | -0.18% | -0.14 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.147% | -31.9% | 2170 |
| ZONA@2004-01-02 | RPRX | -0.119% | 25.7% | 652 |
| UNT@2004-01-02 | UNT | -0.116% | 25.1% | 1881 |
| MTDR@2012-02-02 | MTDR | 0.114% | -24.7% | 1899 |
| BBBY@2004-01-02 | BBBY | 0.112% | -24.3% | 2391 |
| TEX@2004-01-02 | TEX | -0.103% | 22.3% | 2412 |
| VRX@2004-01-02 | BHC | 0.101% | -21.9% | 2412 |
| VOG@2011-03-01 | EOX | -0.084% | 18.2% | 103 |
| WPXw@2011-12-12 |  | -0.080% | 17.4% | 1919 |
| GMCR@2004-01-02 |  | -0.079% | 17.2% | 1039 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01071 | 62.1% | 0.6654% | -14.5% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.02123 | -27.7% | -0.5888% | 12.8% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01555 | 35.5% | 0.5522% | -12.0% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01195 | -44.1% | -0.5270% | 11.5% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01483 | -34.4% | -0.5106% | 11.1% |  |
| 2019-07-30 | CNX@2004-01-02 | CNX | 0.01846 | 26.3% | 0.4861% | -10.6% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01350 | -36.0% | -0.4859% | 10.6% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02610 | 18.1% | 0.4732% | -10.3% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.01607 | 28.4% | 0.4564% | -9.9% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01247 | 35.7% | 0.4449% | -9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.42 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **31,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
