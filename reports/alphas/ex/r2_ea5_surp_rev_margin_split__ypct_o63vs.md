# r2_ea5_surp_rev_margin_split__ypct_o63vs

EA5 consensus-free pair in percent (decision 2): year-on-year revenue growth over the std of the firm's previous 8 growths, plus 0.25 x the year-on-year margin change over its own std (year-ago quarter in place of the consensus, street basis; positive EPS and revenue); held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 14% / 13% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.99 |
| IC t-stat (Newey-West, 10 lags) | 5.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 4.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.34 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.55 | 0.34 |
| residual Sharpe after momentum and reversal | 0.36 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.34 |
| rank IC x 100 | 0.65 | 0.67 |
| IC t-stat | 5.48 | 4.92 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.09 |
| Sharpe, gross, best-net half-life | 0.56 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.61 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.36** | 0.33 | 0.03 | 0.49 |
| unsmoothed (h0) | 0.55 | 0.34 | 0.35 | 0.03 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.17 | 0.05 | -0.04 | 0.07 | 0.63 | -0.07 | 0.49 | 0.08 | -0.42 | -0.39 | -0.27 | -0.29 | 0.43 | 0.61 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.55 | 0.28% | 0.68% | 5.4% |
| 2 | 0.19 | 0.51 | 0.40% | 0.46% | 3.7% |
| 5 | 0.23 | 0.51 | 0.49% | 0.39% | 3.1% |
| 10 | 0.25 | 0.51 | 0.53% | 0.35% | 2.8% |
| 20 | 0.28 | 0.53 | 0.60% | 0.32% | 2.6% |
| 40 | 0.32 | 0.56 | 0.69% | 0.30% | 2.4% |
| 60 | 0.33 | 0.56 | 0.71% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.64 | 0.64 | 0.63 | 0.63 | 0.63 | 0.62 | 0.63 | 0.63 | 0.62 | 0.62 | 0.61 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.29 | -0.93 | -1.11 | -1.16 | -1.53 | -0.93 | -1.11 |
| 2014 | 0.21 | 0.97 | 0.49 | 1.22 | 0.26 | 0.97 | 0.49 |
| 2015 | 1.01 | 1.89 | 1.59 | 1.62 | 1.13 | 1.89 | 1.59 |
| 2016 | -0.18 | -1.56 | -1.84 | -1.81 | -2.31 | -1.56 | -1.84 |
| 2017 | 1.23 | 2.51 | 2.15 | 2.96 | 2.30 | 2.51 | 2.15 |
| 2018 | 0.99 | 1.71 | 1.36 | 2.46 | 1.79 | 1.71 | 1.36 |
| 2019 | 0.63 | 0.08 | -0.22 | 0.06 | -0.48 | 0.08 | -0.22 |
| 2020 | 0.79 | 0.58 | 0.42 | 0.22 | -0.03 | 0.58 | 0.42 |
| 2021 | 0.96 | 1.30 | 1.08 | 1.68 | 1.22 | 1.30 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -52% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.23% against 1.21%).
- Against the market: long side 1.39% a year (Sharpe 0.65), short side -0.18% (Sharpe -0.08; positive = its names lagged the market); long share 115%. Raw: long 7.33%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.11% | 0.17 | 0.21 |
| mid | 40% | 0.49% | 0.58 | 0.25 |
| high | 51% | 0.62% | 0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.116% | 9.5% | 2125 |
| TXT@2004-01-02 | TXT | -0.105% | -8.6% | 2126 |
| BIIB@2004-01-02 | BIIB | 0.102% | 8.4% | 2125 |
| MSFT@2004-01-02 | MSFT | -0.091% | -7.5% | 2129 |
| BMY@2004-01-02 | BMY | -0.084% | -6.9% | 2125 |
| BA@2004-01-02 | BA | 0.079% | 6.5% | 2126 |
| CP@2004-01-02 | CP | 0.076% | 6.3% | 2125 |
| SYK@2004-01-02 | SYK | 0.073% | 6.0% | 2129 |
| STX@2004-01-02 | STX | -0.067% | -5.5% | 2126 |
| GOOG@2004-08-19 | GOOG | 0.062% | 5.1% | 595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | GOOG@2004-08-19 | GOOG | 0.03748 | 13.8% | 0.5171% | 4.3% |  |
| 2013-07-26 | SNDK@2004-01-02 | SNDK | 0.07687 | -5.8% | -0.4495% | -3.7% |  |
| 2013-12-20 | TXT@2004-01-02 | TXT | -0.03020 | 14.5% | -0.4376% | -3.6% |  |
| 2013-10-23 | CP@2004-01-02 | CP | 0.03985 | 9.2% | 0.3661% | 3.0% |  |
| 2013-10-01 | CREE@2004-01-02 | CREE | 0.02219 | 15.9% | 0.3528% | 2.9% |  |
| 2013-08-01 | SNDK@2004-01-02 | SNDK | 0.05722 | 6.0% | 0.3426% | 2.8% |  |
| 2013-08-23 | MSFT@2004-01-02 | MSFT | -0.04632 | 7.3% | -0.3375% | -2.8% |  |
| 2013-11-22 | BIIB@2004-01-02 | BIIB | 0.02488 | 13.1% | 0.3271% | 2.7% |  |
| 2013-10-17 | SNDK@2004-01-02 | SNDK | 0.03697 | 8.8% | 0.3266% | 2.7% |  |
| 2014-01-29 | TGI@2004-01-02 | TGI | 0.02687 | -11.7% | -0.3131% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -60% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.19% against 1.17%).
- Against the market: long side 1.17% a year (Sharpe 0.53), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 7.12%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.24% | 0.39 | 0.22 |
| mid | 52% | 0.61% | 0.71 | 0.26 |
| high | 27% | 0.32% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FB@2012-05-18 | FB | 0.104% | 8.9% | 2078 |
| LNN@2004-01-02 | LNN | 0.072% | 6.2% | 1999 |
| ROLL@2005-08-10 | ROLL | -0.061% | -5.2% | 1987 |
| PNC@2004-01-02 | PNC | -0.059% | -5.1% | 1923 |
| BMY@2004-01-02 | BMY | -0.059% | -5.0% | 2098 |
| MSFT@2004-01-02 | MSFT | -0.058% | -5.0% | 2079 |
| NOC@2004-01-02 | NOC | -0.056% | -4.8% | 2036 |
| TXT@2004-01-02 | TXT | -0.052% | -4.4% | 2076 |
| BIIB@2004-01-02 | BIIB | 0.052% | 4.4% | 2089 |
| SYK@2004-01-02 | SYK | 0.049% | 4.2% | 2026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-01 | CREE@2004-01-02 | CREE | 0.02931 | 15.9% | 0.4660% | 4.0% |  |
| 2013-07-26 | SNDK@2004-01-02 | SNDK | 0.06318 | -5.8% | -0.3695% | -3.2% |  |
| 2013-12-20 | TXT@2004-01-02 | TXT | -0.02136 | 14.5% | -0.3095% | -2.6% |  |
| 2013-07-22 | MSFT@2004-01-02 | MSFT | -0.15796 | 1.9% | -0.3069% | -2.6% |  |
| 2013-08-23 | MSFT@2004-01-02 | MSFT | -0.04053 | 7.3% | -0.2953% | -2.5% |  |
| 2013-08-01 | SNDK@2004-01-02 | SNDK | 0.04357 | 6.0% | 0.2608% | 2.2% |  |
| 2013-10-23 | CREE@2004-01-02 | CREE | 0.01535 | -16.9% | -0.2592% | -2.2% |  |
| 2013-10-23 | CP@2004-01-02 | CP | 0.02698 | 9.2% | 0.2478% | 2.1% |  |
| 2013-07-22 | GOOG@2004-08-19 | GOOG | 0.15274 | 1.6% | 0.2402% | 2.1% |  |
| 2013-07-25 | STX@2004-01-02 | STX | -0.05629 | -4.2% | 0.2382% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.71 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **40,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
