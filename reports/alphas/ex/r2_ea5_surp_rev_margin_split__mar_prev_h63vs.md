# r2_ea5_surp_rev_margin_split__mar_prev_h63vs

EA5 margin persistence: z(margin part) of the firm's previous release (at most 126 sessions earlier), placed at this release's known session, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.20 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.22 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 12% / 36% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.22 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | 0.16 |
| residual Sharpe after momentum and reversal | 0.20 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.18 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 1.65 | 1.20 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.50 |
| Sharpe, gross, best-net half-life | 0.27 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.27 | **0.20** | 0.06 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.09 | 0.06 | 0.06 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.09 | -0.04 | 0.06 | 0.05 | 0.18 | -0.00 | -0.13 | 0.12 | -0.04 | 0.02 | 0.09 | 0.06 | -0.03 | 0.13 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.09 | -0.93% | 0.79% | 6.3% |
| 2 | -0.60 | 0.14 | -0.66% | 0.58% | 4.6% |
| 5 | -0.48 | 0.19 | -0.53% | 0.51% | 4.0% |
| 10 | -0.39 | 0.23 | -0.44% | 0.46% | 3.7% |
| 20 | -0.30 | 0.27 | -0.35% | 0.42% | 3.3% |
| 40 | -0.25 | 0.27 | -0.30% | 0.38% | 3.0% |
| 60 | -0.26 | 0.24 | -0.31% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.09 | 0.08 | 0.10 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | -0.54 | -0.80 | -1.45 | -1.95 | -0.54 | -0.80 |
| 2013 | 0.27 | 1.86 | 1.08 | 1.14 | -0.27 | 1.86 | 1.08 |
| 2014 | 0.09 | 1.16 | 0.41 | 0.88 | -0.56 | 1.16 | 0.41 |
| 2015 | 0.10 | 0.86 | 0.22 | 1.10 | -0.15 | 0.86 | 0.22 |
| 2016 | 0.14 | -0.44 | -1.10 | -0.29 | -1.35 | -0.44 | -1.10 |
| 2017 | 0.34 | 1.31 | 0.58 | 1.49 | 0.03 | 1.31 | 0.58 |
| 2018 | 0.17 | -0.35 | -1.04 | 0.77 | -0.44 | -0.35 | -1.04 |
| 2019 | -0.23 | -0.55 | -1.24 | -1.43 | -2.68 | -0.55 | -1.24 |
| 2020 | -0.21 | -0.81 | -1.29 | -0.64 | -1.37 | -0.81 | -1.29 |
| 2021 | 0.40 | 1.09 | 0.76 | 0.74 | 0.10 | 1.09 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.27

- Top 1% of name-days: -90% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.26% against 0.31%).
- Against the market: long side 0.34% a year (Sharpe 0.20), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 110%. Raw: long 7.47%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.30% | 0.37 | 0.30 |
| mid | 85% | 0.27% | 0.38 | 0.31 |
| high | -80% | -0.25% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MIND@2004-01-02 | MIND | 0.161% | 51.1% | 286 |
| HRB@2004-01-02 | HRB | -0.110% | -35.0% | 2341 |
| TITN@2007-12-06 | TITN | -0.038% | -12.1% | 976 |
| STMP@2004-01-02 |  | 0.033% | 10.5% | 2267 |
| HZNP@2011-07-28 | HZNP | 0.032% | 10.2% | 1864 |
| UTHR@2004-01-02 | UTHR | 0.031% | 10.0% | 2307 |
| ATVI@2004-01-02 | ATVI | 0.031% | 9.7% | 2302 |
| NVDA@2004-01-02 | NVDA | 0.030% | 9.6% | 2301 |
| COO@2004-01-02 | COO | -0.029% | -9.2% | 2341 |
| MPWR@2004-11-19 | MPWR | -0.028% | -8.9% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-13 | MIND@2004-01-02 | MIND | -0.15873 | 2.8% | -0.4520% | -14.4% |  |
| 2012-09-14 | MIND@2004-01-02 | MIND | -0.12979 | -3.0% | 0.3946% | 12.6% |  |
| 2012-10-10 | HRB@2004-01-02 | HRB | -0.07299 | -5.4% | 0.3936% | 12.5% |  |
| 2012-09-14 | STEI@2004-01-02 | STEI | 0.21316 | 1.8% | 0.3871% | 12.3% |  |
| 2012-09-25 | STEI@2004-01-02 | STEI | 0.14849 | -2.5% | -0.3704% | -11.8% |  |
| 2012-09-13 | HRB@2004-01-02 | HRB | -0.21720 | 1.7% | -0.3692% | -11.7% |  |
| 2012-09-27 | STEI@2004-01-02 | STEI | 0.12541 | 2.9% | 0.3684% | 11.7% |  |
| 2012-09-17 | MIND@2004-01-02 | MIND | -0.12395 | -2.9% | 0.3539% | 11.3% |  |
| 2012-09-28 | MIND@2004-01-02 | MIND | -0.09076 | -3.9% | 0.3503% | 11.1% |  |
| 2012-09-19 | STEI@2004-01-02 | STEI | 0.19607 | -1.6% | -0.3233% | -10.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -686% of the gross P&L (11% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.07% against 0.10%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 167%. Raw: long 7.29%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 311% | 0.30% | 0.43 | 0.29 |
| mid | -54% | -0.05% | -0.07 | 0.31 |
| high | -157% | -0.15% | -0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MIND@2004-01-02 | MIND | 0.131% | 137.8% | 120 |
| HRB@2004-01-02 | HRB | -0.074% | -77.7% | 664 |
| STEI@2004-01-02 |  | 0.046% | 48.6% | 248 |
| FNSR@2004-01-02 |  | -0.036% | -37.6% | 1658 |
| TITN@2007-12-06 | TITN | -0.034% | -35.3% | 449 |
| FDS@2004-01-02 | FDS | -0.033% | -34.5% | 2234 |
| OXM@2004-01-02 | OXM | -0.030% | -31.6% | 1889 |
| PRU@2004-01-02 | PRU | -0.028% | -29.5% | 2147 |
| GPN@2004-01-02 | GPN | -0.027% | -28.5% | 1949 |
| MWD@2004-01-02 | MS | 0.027% | 28.5% | 2301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-13 | MIND@2004-01-02 | MIND | -0.17541 | 2.8% | -0.4995% | -52.6% |  |
| 2012-09-14 | MIND@2004-01-02 | MIND | -0.13170 | -3.0% | 0.4004% | 42.2% |  |
| 2012-09-14 | STEI@2004-01-02 | STEI | 0.21015 | 1.8% | 0.3816% | 40.2% |  |
| 2012-09-13 | HRB@2004-01-02 | HRB | -0.21905 | 1.7% | -0.3724% | -39.2% |  |
| 2012-09-18 | MIND@2004-01-02 | MIND | -0.14514 | -2.1% | 0.3095% | 32.6% |  |
| 2012-09-19 | STEI@2004-01-02 | STEI | 0.16615 | -1.6% | -0.2740% | -28.8% |  |
| 2012-09-17 | MIND@2004-01-02 | MIND | -0.08990 | -2.9% | 0.2567% | 27.0% |  |
| 2012-09-17 | HRB@2004-01-02 | HRB | -0.18943 | -1.3% | 0.2462% | 25.9% |  |
| 2012-09-19 | MIND@2004-01-02 | MIND | -0.14169 | -1.7% | 0.2420% | 25.5% |  |
| 2012-09-13 | STEI@2004-01-02 | STEI | 0.21905 | 1.1% | 0.2413% | 25.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.17 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **40,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
