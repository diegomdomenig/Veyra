# r2_ea2_surp_in_surprise__own63_vs

EA2 on releases with their own history (at least 4 previous surprises), held 63 sessions, inverse-volatility sizing (EA1's three levers).

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.48** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.48 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.50 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 169% / 11% / 46% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.52 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.76% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.48 | -0.32 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.48 | -0.34 |
| residual Sharpe after momentum and reversal | -0.48 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.50 | -0.32 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.63 | 1.11 |
| P&L t-stat, gross, unsmoothed | -1.40 | -1.00 |
| Sharpe, gross, best-net half-life | -0.49 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.48 | **-0.48** | 0.02 | -0.02 | 0.02 |
| unsmoothed (h0) | -0.48 | -0.48 | 0.02 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.10 | -0.02 | 0.00 | -0.08 | 0.22 | 0.07 | -0.15 | 0.16 | -0.03 | -0.03 | 0.06 | 0.06 | 0.03 | 0.16 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | -0.48 | -1.39% | 0.73% | 5.8% |
| 2 | -1.49 | -0.67 | -1.37% | 0.54% | 4.3% |
| 5 | -1.43 | -0.71 | -1.37% | 0.48% | 3.8% |
| 10 | -1.32 | -0.66 | -1.31% | 0.44% | 3.5% |
| 20 | -1.16 | -0.56 | -1.20% | 0.40% | 3.2% |
| 40 | -1.03 | -0.49 | -1.11% | 0.37% | 2.9% |
| 60 | -1.00 | -0.49 | -1.09% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | 0.01 | -0.01 | -0.03 | -0.01 | -0.02 | -0.03 | -0.04 | -0.04 | -0.02 | -0.03 | -0.02 | -0.01 | -0.01 | -0.01 | 0.00 | 0.00 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.02 | -0.08 | -0.91 | -0.08 | -0.91 | -1.25 | -1.66 |
| 2014 | -0.06 | -1.90 | -3.37 | -1.90 | -3.37 | -0.62 | -1.48 |
| 2015 | 0.28 | 1.04 | -0.39 | 1.04 | -0.39 | -0.71 | -1.45 |
| 2016 | 0.29 | -0.33 | -1.78 | -0.33 | -1.78 | -1.50 | -2.19 |
| 2017 | 0.18 | 0.46 | -1.06 | 0.46 | -1.06 | -0.18 | -0.94 |
| 2018 | -0.16 | -1.57 | -2.71 | -1.57 | -2.71 | -1.56 | -2.24 |
| 2019 | -0.68 | -2.46 | -3.71 | -2.46 | -3.71 | -1.37 | -2.04 |
| 2020 | 0.05 | -1.56 | -2.38 | -1.56 | -2.38 | -0.10 | -0.52 |
| 2021 | 0.46 | 1.61 | 0.69 | 1.61 | 0.69 | 1.20 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.48

- Top 1% of name-days: 169% of the gross P&L (11% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -0.45% against -0.44%).
- Against the market: long side 0.21% a year (Sharpe 0.16), short side -0.67% (Sharpe -0.53; positive = its names lagged the market); long share -45%. Raw: long 6.50%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | -0.30% | -0.56 | 0.25 |
| mid | 27% | -0.12% | -0.21 | 0.28 |
| high | 5% | -0.02% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATU@2004-01-02 | EPAC | -0.041% | 9.4% | 1773 |
| TTWO@2004-01-02 | TTWO | -0.036% | 8.1% | 2010 |
| PKE@2004-01-02 | PKE | -0.035% | 7.9% | 64 |
| JOYG@2004-01-02 |  | -0.034% | 7.7% | 932 |
| THO@2004-01-02 | THO | 0.034% | -7.7% | 2011 |
| ADM@2004-01-02 | ADM | -0.033% | 7.4% | 2125 |
| ESL@2004-01-02 |  | -0.031% | 7.1% | 1301 |
| SJM@2004-01-02 | SJM | 0.028% | -6.3% | 2068 |
| FDS@2004-01-02 | FDS | -0.027% | 6.1% | 2053 |
| UNF@2004-01-02 | UNF | -0.027% | 6.0% | 1879 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | -0.04270 | -11.2% | 0.4780% | -10.9% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.05211 | -8.6% | -0.4464% | 10.1% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06378 | 5.7% | 0.3631% | -8.2% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.07973 | -3.5% | -0.2759% | 6.3% |  |
| 2013-06-11 | VRNT@2004-01-02 | VRNT | -0.14697 | -1.8% | 0.2598% | -5.9% |  |
| 2013-06-20 | COO@2004-01-02 | COO | 0.09077 | -2.8% | -0.2586% | 5.9% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | 0.09707 | 2.6% | 0.2532% | -5.8% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | 0.07318 | 3.2% | 0.2345% | -5.3% |  |
| 2013-07-01 | BKS@2004-01-02 | BKS | -0.02487 | 9.0% | -0.2228% | 5.1% |  |
| 2013-06-10 | COO@2004-01-02 | COO | 0.15735 | 1.4% | 0.2137% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.05 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **21,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
