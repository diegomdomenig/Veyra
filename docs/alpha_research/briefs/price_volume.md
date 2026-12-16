# Cluster brief: daily prices and volume

*Price and volume is the richest source and the most worked-over, so it is split across **four ideation agents**. They share the data card and this brief; each takes one focus below and writes its own file. Read the shared instructions and the data card first.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| PX-S | Short horizon: reversal, liquidity and microstructure from daily bars (1-10 days) | `docs/alpha_research/ideas/px_short.md` | `PS` |
| PX-M | Trends and momentum (1-12 months) | `docs/alpha_research/ideas/px_momentum.md` | `PM` |
| PX-R | Risk, volatility and the shape of returns | `docs/alpha_research/ideas/px_risk.md` | `PR` |
| PX-A | Relative value and statistical arbitrage: pairs, residuals, lead-lag, clusters | `docs/alpha_research/ideas/px_stat_arb.md` | `PA` |

Stay in your focus. If an idea clearly belongs to another focus, list it briefly at the end under **"For another price agent"** instead of developing it. Seasonality and calendar ideas can go in any focus; place them by horizon.

## What this data is good for

Prices and volume are the fastest, cleanest and longest data we have: daily from 2004 for every stock. The edge rarely comes from the data being new. It comes from how it is cut:

- overnight against intraday;
- VWAP against close;
- within an industry against across the market;
- conditional on volume or volatility;
- relative to the right peers.

The two halves of the universe behave differently. Ranks 1,001-2,000 are newly added; expect stronger short-horizon effects there, but at a higher cost.

## Questions to start from, per focus

These are starting points, not a checklist.

**PX-S: short horizon (1-10 days)**
- Which part of a short-term move reverts and which continues? Look at:
  - overnight versus intraday;
  - moves on high versus low volume;
  - moves with the market or sector versus idiosyncratic ones;
  - where the close sits in the day's range;
  - close versus VWAP.
- Liquidity provision: are reversals stronger when liquidity is thin, spreads are likely wide, or volume dried up?
- Patterns by weekday, turn of the month, before holidays and around option expiry, using price data alone.
- Gaps, trading halts (`gap_cal_days`), extreme days, limit-like moves.
- Volume shocks: abnormal volume with and without a price move; changes in average trade size (`dollar_volume / transactions`).

**PX-M: trends and momentum (1-12 months)**
- Which kinds of past return continue?
  - residual against raw;
  - industry against firm;
  - smooth against jumpy ("frog in the pan");
  - overnight against intraday;
  - the 52-week high;
  - momentum within versus across industries.
- When does momentum fail? Crashes after market rebounds, high-volatility regimes. Conditioners matter here.
- Seasonal momentum: the same calendar month in past years. Long-term reversal: 3-5 years.
- Acceleration and curvature of the price path; trend quality; time since the high or the low.

**PX-R: risk, volatility and the shape of returns**
- The low-risk family: beta, total and idiosyncratic volatility, maximum daily returns (lottery stocks), skewness, downside beta, tail risk, co-skewness.
- Changes in risk rather than levels: rising idiosyncratic volatility, volatility of volume, illiquidity shocks (Amihud).
- Liquidity as a risk: exposure to market-wide liquidity, and how costs differ between the two size halves.
- Which of these predict returns and which only predict risk? Say so in your predictions.

**PX-A: relative value and statistical arbitrage**
- Residual reversion: deviations from what statistical factors (PCA), industry or the stock's own sector ETF would imply.
- Pairs and baskets: cointegration and correlation clusters within the universe. **Share-class pairs** (two lines of one company, via `cik`) are a natural case.
- Lead-lag:
  - large to small;
  - liquid to illiquid;
  - industry leaders to followers;
  - between stocks that historically co-move but trade at different speeds.
- Group structure learned from returns: clusters, networks of co-movement, and stocks that move away from their usual group.
- Say how each group or pair is formed point in time (estimation window, rebuild frequency), and how the idea guards against a broken relationship, e.g. after mergers or a change of business.

## Pitfalls specific to this data

- **Split adjustment.** Raw prices across days are not comparable; use `ret` and `logp`.
- **Bad prints.** Use `close_clean` and drop `ret_suspect` returns.
- **Microcaps at the bottom of the universe** produce extreme returns from small trades. Winsorise or rank, and say how.
- **Bid-ask bounce.** One-day reversal on closing prices partly measures the bounce, not mispricing. VWAP-based versions are cleaner; say which you mean.
- **Known factors are everywhere here.** Name the closest one (short-term reversal, momentum, low volatility, MAX, size) and say what is new.
- **Day *t* is cut at 15:30** ([decision 1](../decisions.md)). A one-day idea on day *t* uses the 15:30 snapshot (price, range, volume and VWAP over 09:30-15:30; [intraday card](../cards/intraday.md)), not the daily bar of *t*. The open of *t* and the overnight return are usable. "Where the close sits in the range" becomes where the 15:30 price sits in the 09:30-15:30 range, and partial-day volume is compared with the same window on earlier days.
- **Low-risk ideas and neutralisation** ([decision 5](../decisions.md)). The default neutralisation removes beta, volatility and size, so a low-risk *level* can't show up there. Style theses are judged on the industry-only version.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map, not a target.

**Timing of the old results.** They were decided and filled at the same close, using the whole of day *t*. One-day ideas (reversal, lead-lag, close location, close against VWAP, the `rx_stat_lagbeta_*` family that multiplies by *today's* market, industry or peer return) were measured with information not available at 15:30, so they overstate what is possible now.

- **Strongest: short-horizon ideas.** Continuation of daily factor moves, where the close sits in the range, gated reversals, weekday seasonality, close-to-VWAP reversal, PCA residual reversion, lagged-beta lead-lag. Best variants reached about 1.0-2.0.
- **Weak:** classic 12-1 momentum, residual momentum and industry momentum (about 0.5), and the low-risk family (betting against beta 0.4, MAX 0.7).
- **Negative:** long-horizon price ideas such as the 52-week high, prospect value and 12-month tug-of-war were near zero or negative.

The larger universe and the 2020-2023 years may change this: small caps are where momentum and low-risk effects are usually stronger.

### The 104 old ideas that used price data (including ones mainly built on other data)

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_factor_daily_continuation` | yesterday's factor move, today |  | 1-3d | 2.04 | 1.50 | 6 |
| `clv_5d` | Minus the 5-session mean close location in the day's range (CLV) |  | 1-3d | 1.53 | 1.53 | 1 |
| `dx_rumor_fade` | takeover rumours that go nowhere | News, SEC filings & text | 2w | 1.49 | 1.42 | 6 |
| `dx_ac_gated_rev` | The stock's own recent autocorrelation regime |  | 1-5d | 1.47 | 1.00 | 6 |
| `rx_stat_lagbeta_ind` | Attention-gap catch-up |  | 1d | 1.45 | 1.45 | 1 |
| `dx_weekday_seasonality` | the same weekday, year after year |  | 1d | 1.40 | 1.25 | 6 |
| `dx_weekday_seasonality_d_demean` | the same weekday, year after year |  | 1d | 1.30 | 1.30 | 1 |
| `seasonality` | Return seasonality |  | 1m | 1.30 | 1.30 | 1 |
| `rev_close_vwap` | Close-vs-VWAP end-of-day pressure |  | 1d | 1.28 | 1.28 | 1 |
| `rx_stat_coint` | Lead-lag and information propagation |  | 2w | 1.28 | 1.28 | 1 |
| `rx_stat_pcpeer_rev1` | Lead-lag and information propagation |  | 1d | 1.27 | 1.27 | 1 |
| `tug_21d` | Overnight/intraday tug-of-war intensity |  | 1m | 1.19 | 1.19 | 1 |
| `dx_news_price_divergence` | news the price ignored | News, LLM scores | 2w | 1.13 | 1.01 | 6 |
| `dx_factor_seasonality` | seasonality at the industry and style level |  | 1m | 1.11 | 0.95 | 6 |
| `pca_s` | Better residual engines |  | 1-2w | 1.09 | 1.09 | 1 |
| `pca_s_id` | Intraday-only, VWAP-based residual reversal |  | 1-2w | 1.04 | 1.04 | 1 |
| `rev_1d` | Minus today's return (baseline daily reversal) |  | 1d | 1.04 | 1.04 | 1 |
| `rx_stat_ll_sic` | Price-learned lead-lag graph |  | 1w | 1.02 | 1.02 | 1 |
| `rev_id_21d` | Intraday-only, VWAP-based residual reversal |  | 1m | 0.99 | 0.99 | 1 |
| `rx_stat_lagbeta_peer` | Attention-gap catch-up |  | 1d | 0.99 | 0.99 | 1 |
| `dx_ea_resid_reaction` | the reaction the numbers do not explain | Earnings calendar & estimates | 1m | 0.95 | 0.66 | 6 |
| `rx_stat_attn_rev1` | Attention-gap catch-up |  | 1d | 0.95 | 0.95 | 1 |
| `dx_insider_sell_cluster` | discretionary selling by several officers | Insider trades | 2m | 0.94 | 0.65 | 6 |
| `ivol` | Idiosyncratic volatility (−) |  | 1m | 0.94 | 0.94 | 1 |
| `rev_21d` | Minus the 21-session return (classic 1-month reversal) |  | 1m | 0.94 | 0.94 | 1 |
| `rx_stat_pcpeer_ou` | Lead-lag and information propagation |  | 1w | 0.94 | 0.94 | 1 |
| `rx_event_eanewsz_newsbz_63` | Earnings-announcement spillovers | Peer & link graphs, News | 1-3m | 0.90 | 0.90 | 1 |
| `pca_s_vwap` | Intraday-only, VWAP-based residual reversal |  | 1-2w | 0.89 | 0.89 | 1 |
| `dx_analyst_down_drift` | unprompted downgrades | Analyst actions, Earnings calendar & estimates | 2w | 0.87 | 0.78 | 6 |
| `pca_s_fast` | Better residual engines |  | 1w | 0.87 | 0.87 | 1 |
| `rev_id_5d` | Intraday-only, VWAP-based residual reversal |  | 1w | 0.87 | 0.87 | 1 |
| `rx_event_eanews_newsbz25_252` | Earnings-announcement spillovers | Peer & link graphs, News | 1-3m | 0.85 | 0.85 | 1 |
| `dx_jev_mat_reversal` | fade moves without material news, follow moves with it | News, LLM scores, SEC filings & text | 1w | 0.84 | 0.25 | 6 |
| `dx_onvar_gated_rev` | Informed-trading gate |  | 1-5d | 0.83 | 0.62 | 6 |
| `dx_auction_horizon_rev` | Passive share and index membership | Intraday bars & trades | 1-5d | 0.81 | 0.67 | 6 |
| `dx_pt_rev_mom` | price-target revision momentum | Analyst actions | 1m | 0.81 | 0.60 | 6 |
| `rev_resid_5d` | Standardised residual reversal (weekly/monthly) |  | 1w | 0.81 | 0.81 | 1 |
| `rx_sim_pc_other126` | Pseudo-conglomerates (complicated firms) | Peer & link graphs | 1-3m | 0.81 | 0.81 | 1 |
| `dx_dom_seasonality` | the same trading day of the month |  | 1d | 0.80 | 0.62 | 6 |
| `dx_spec_weekday_tilt` | speculative stocks on Mondays and Fridays |  | 1d | 0.80 | 0.67 | 6 |
| `dx_aday_beta_gate` | beta is paid on announcement days | Macro, rates & ETFs | 1d | 0.79 | 0.76 | 6 |
| `dx_auction_horizon_rev_d_plain` | Passive share and index membership |  | 1-5d | 0.79 | 0.79 | 1 |
| `rev_volume_5d` | Volume-conditioned reversal |  | 1w | 0.79 | 0.79 | 1 |
| `rx_stat_peer_mom` | Correlation-peer momentum leg |  | 1m | 0.79 | 0.79 | 1 |
| `mom_id_12m` | Overnight vs intraday momentum ("tug of war") |  | 1-12m | 0.78 | 0.78 | 1 |
| `strev_turnover` | Turnover-conditioned reversal / short-term momentum |  | 1m | 0.77 | 0.77 | 1 |
| `rev_5d` | Weekly Lehmann reversal, five staggered tranches |  | 1w | 0.74 | 0.74 | 1 |
| `rx_event_shock_own13f_5` | Event-conditioned propagation | Peer & link graphs, Institutional ownership | 1-5d | 0.74 | 0.74 | 1 |
| `dx_ea_return_busy` | consensus surprise from the announcement + Drift x attention | SEC filings & text, Earnings calendar & estimates | 1-3m | 0.72 | 0.69 | 6 |
| `ea_return` | SUE + revenue surprise + announcement return | SEC filings & text | 1-3m | 0.70 | 0.70 | 1 |
| `rev_ind_hedged_21d` | Reversal with industry and factor momentum hedged out |  | 1m | 0.70 | 0.70 | 1 |
| `dx_qend_window_dressing` | reported holdings and the turn of the quarter | Institutional ownership | 1-2w | 0.69 | 0.45 | 6 |
| `max5` | MAX / lottery demand (−) |  | 1m | 0.67 | 0.67 | 1 |
| `dx_hi52_cross_event` | the first cross of a 52-week extreme |  | 1-4w | 0.66 | 0.28 | 6 |
| `dx_ea_surprise_high` | consensus surprise from the announcement + Surprise x 52-week high | Earnings calendar & estimates | 1m | 0.63 | 0.40 | 6 |
| `rev_vwap_5d` | Intraday-only, VWAP-based residual reversal |  | 1w | 0.63 | 0.63 | 1 |
| `rx_stat_peer_mom_xown` | Correlation-peer momentum leg |  | 1m | 0.63 | 0.63 | 1 |
| `dx_downside_tail_beta` | downside beta, tail beta and coskewness |  | 3-12m | 0.62 | 0.38 | 6 |
| `rx_event_eanews_tnic3_42` | Earnings-announcement spillovers | Peer & link graphs, Earnings calendar & estimates | 1-4w | 0.62 | 0.62 | 1 |
| `dx_left_tail_mom` | persistence of left-tail losses |  | 1m | 0.61 | 0.52 | 6 |
| `rx_stat_lagbeta_mkt` | Attention-gap catch-up |  | 1d | 0.61 | 0.61 | 1 |
| `frog` | Frog-in-the-pan (information discreteness) |  | 3-12m | 0.60 | 0.60 | 1 |
| `rx_event_shock_newsbz_1` | Event-conditioned propagation | Peer & link graphs, News | 1d | 0.54 | 0.54 | 1 |
| `dx_latent_factor_mom` | momentum in the factors the book is not neutral to |  | 1m | 0.53 | 0.29 | 6 |
| `dx_delay_gated_catchup_d_plain` | Slow followers | Macro, rates & ETFs | 1-5d | 0.52 | 0.52 | 1 |
| `mom_12_1` | Risk-managed 12-1 momentum (benchmark) |  | 1-3m | 0.52 | 0.52 | 1 |
| `mom_ind_12_1` | Industry momentum |  | 1-6m | 0.51 | 0.51 | 1 |
| `mom_resid` | Residual momentum |  | 1-3m | 0.47 | 0.47 | 1 |
| `dx_short_report_drift` | public short theses | News | 1m | 0.46 | −0.11 | 6 |
| `dx_jev_stale_fade` | reaction to old news | News, LLM scores | 1w | 0.45 | 0.18 | 6 |
| `bab` | Betting against beta |  | 1m | 0.43 | 0.43 | 1 |
| `dx_legal_shock_drift` | investigations and litigation | News, LLM scores | 1m | 0.43 | 0.30 | 6 |
| `dx_salience_tk` | salient past returns and prospect-theory value |  | 1m | 0.41 | 0.21 | 6 |
| `dx_dom_seasonality_d_demean` | the same trading day of the month |  | 1d | 0.39 | 0.39 | 1 |
| `dx_info_day_momentum` | momentum from the days that carried information |  | 1-3m | 0.39 | 0.22 | 6 |
| `dx_exp_idio_skew` | expected idiosyncratic skewness |  | 1-12m | 0.38 | 0.23 | 6 |
| `dx_ma_distance` | distance between short and long moving averages |  | 1-3m | 0.37 | 0.16 | 6 |
| `dx_seasonal_reversal` | the other months |  | 1m | 0.37 | 0.18 | 6 |
| `dx_fomc_cycle_xs` | the cross-section over the FOMC cycle | Macro, rates & ETFs | 1w | 0.32 | 0.24 | 6 |
| `dx_buyback_announce_cond` | announcements, conditioned | News | 1-12m | 0.28 | −0.15 | 6 |
| `dx_pt_implied_ret` | target-implied return within industry, and target dispersion | Analyst actions | 2m | 0.28 | −0.06 | 6 |
| `rx_event_shock_tnic3_gap1` | Event-conditioned propagation | Peer & link graphs | 1d | 0.28 | 0.28 | 1 |
| `dx_mood_beta` | sensitivity to recurring mood swings |  | 1d | 0.24 | −0.07 | 6 |
| `dx_tax_loss_owner_calendar` | tax-loss selling by owner type | Institutional ownership | 1-4w | 0.23 | −0.01 | 6 |
| `dx_bac_smax` | betting against correlation and scaled MAX |  | 1-3m | 0.22 | 0.16 | 6 |
| `dx_overnight_var_share` | where a stock's variance arrives |  | 3-12m | 0.18 | 0.04 | 6 |
| `dx_unfilled_gap_drift` | overnight gaps that hold |  | 1-4w | 0.14 | −0.24 | 6 |
| `abn_trades` | Trade-size and trade-count attention |  | 1-4w | 0.11 | 0.11 | 1 |
| `trade_size` | Trade-size and trade-count attention |  | 1-4w | 0.11 | 0.11 | 1 |
| `dx_ea_winner_runup` | past winners around earnings | Earnings calendar & estimates | 1w | 0.09 | 0.09 | 6 |
| `hi52` | 52-week-high proximity |  | 6-12m | 0.08 | 0.08 | 1 |
| `abn_volume` | High-volume return premium (+) |  | 1-4w | 0.07 | 0.07 | 1 |
| `dx_vshape_overhang` | unrealised gains and losses of the holders |  | 1m | 0.02 | −0.19 | 6 |
| `dx_tenk_filing_drift` | the reaction to the 10-K itself | SEC filings & text | 2m | 0.01 | −0.13 | 6 |
| `dx_secondary_supply_recovery` | after a block of new supply | SEC filings & text | 3-10d | −0.06 | −0.22 | 6 |
| `mom_on_12m` | Overnight vs intraday momentum ("tug of war") |  | 1-12m | −0.09 | −0.09 | 1 |
| `value_composite` | Composite value, industry-neutral | Financial statements | 6-12m | −0.10 | −0.10 | 1 |
| `ebit_ev` | Composite value, industry-neutral | Financial statements | 6-12m | −0.12 | −0.12 | 1 |
| `mom_ind_1m` | Industry momentum |  | 1m | −0.12 | −0.12 | 1 |
| `rev_on_5d` | Intraday-only, VWAP-based residual reversal |  | 1w | −0.16 | −0.16 | 1 |
| `amihud_chg` | Illiquidity change and liquidity beta |  | 1m | −0.24 | −0.24 | 1 |
| `dx_overnight_beta` | betas on jumps and on the overnight return |  | 1-3m | −0.32 | −0.46 | 6 |
| `dx_prospect_value` | salient past returns and prospect-theory value |  | 1-12m | −0.34 | −0.60 | 6 |
| `tug_12m` | Overnight vs intraday momentum ("tug of war") |  | 1-12m | −1.03 | −1.03 | 1 |

**Notes on the table** (checked against the code after the ideation round):
- **`rx_stat_*` are price-only.** Their graphs (correlation peers, PCA-residual peers, within-SIC lead-lag, cointegrated pairs, lag betas) are learned from returns, SIC codes and trade counts alone. They used to be tagged "Peer & link graphs"; they need no link data.
- **`clv_5d`** is minus the 5-session mean close location value, ((close − low) − (high − close)) / (high − low). It has no VWAP or candle-body term.
- **Missing from the table: `dx_vol_of_vol`** (V3 in `px_vol.py`): minus the standard deviation of log daily realised variance, from 5-minute bars to 15:30, over 32, 63 or 126 sessions, ranked or z-scored; horizon 1 month; 6 variants. It is tagged as intraday data, so it was left out above. Its old result is not listed here.
