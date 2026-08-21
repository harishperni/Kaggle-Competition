# main_v6 + one C94 feature experiment slate

Each zip contains a top-level `main.py` and can be uploaded directly to Kaggle.

| Zip | Strategy note for `--agent-note` |
| --- | --- |
| 000_main_v6_baseline.zip | Unmodified main_v6 baseline from Downloads/main_v6.py. |
| 101_feed_guard_on.zip | Baseline main_v6, with its existing V17 late-day animal feed rescue enabled. |
| 102_opening_feed5.zip | Baseline main_v6, plus C94-style opening purchase of 5 wheat as an animal-feed buffer. |
| 103_opening_bridge14.zip | Baseline main_v6, plus a larger opening wheat bridge to test whether early animal feed scarcity is the issue. |
| 104_wheat_fert_split.zip | Baseline main_v6, plus C94-style early pulling forward of future wheat/fertilizer sales in small capped batches. |
| 105_early_cashout_680.zip | Baseline main_v6, plus C94-style earlier inventory liquidation pressure starting at step 680. |
| 106_clone_front_run_light.zip | Baseline main_v6, using its built-in validated clone preempt system in a lighter C94-style configuration. |
| 109_clone_front_run_light_repay.zip | Baseline main_v6, plus clone front-run premium selling with debt repayment so future replay sells are reduced safely. |
| 107_shed_pressure_sell.zip | Baseline main_v6, plus C94-style midgame shed overflow prevention by selling valuable inventory before storage jams. |
| 108_final_harvest_controller.zip | Baseline main_v6, plus C94-style final-turn override that prioritizes harvest/drop/sell instead of replay movement. |
| 110_preempt_d1_b8.zip | 106 family: same strict clone distance as 106, but doubles early premium batch cap from 4 to 8. |
| 111_preempt_d2_b4.zip | 106 family: keeps batch cap 4, but allows near-clones within distance 2. |
| 112_preempt_d2_b8.zip | 106 family: wider clone distance 2 and stronger batch cap 8. |
| 113_preempt_d1_b12.zip | 106 family: strict clone distance 1, stronger batch cap 12. |
| 114_preempt_d3_b6.zip | 106 family: allows broader clone distance 3 with modest batch cap 6. |
| 115_preempt_d1_b4_feed5.zip | 106 family plus 102: fixed built-in preempt settings plus opening 5-wheat feed buffer. |
| 116_preempt_d2_b4_feed5.zip | 106 family plus 102: near-clone distance 2, batch cap 4, and opening 5-wheat feed buffer. |
| 117_preempt_d1_b4_feedguard.zip | 106 family plus animal safety: fixed built-in preempt settings with late-day feed rescue enabled. |
| 118_preempt_d1_b4_start96.zip | 106 timing variant: same settings as 106, but preempt starts earlier at step 96. |
| 119_preempt_d1_b4_start144.zip | 106 timing variant: same settings as 106, but preempt starts later at step 144. |
| 120_preempt_d1_b4_stop640.zip | 106 timing variant: same settings as 106, but stops preempt earlier at step 640. |
| 121_preempt_d1_b4_stop700.zip | 106 timing variant: same settings as 106, but allows preempt later until step 700. |
| 122_preempt_d1_b4_minfuture2.zip | 106 selectivity variant: same settings as 106, but requires at least 2 future units before preempting. |
| 123_preempt_d1_b4_pricefloor80.zip | 106 selectivity variant: same settings as 106, but only preempts when current price is at least 80% of base. |

Example local test:

```bash
cd /Users/yeswanthperni/Desktop/Kagriculture
source .venv/bin/activate
python quick_local_test.py --agent submission_slate/main_v6_c94_feature_variants/101_feed_guard_on.zip --opponent /Users/yeswanthperni/Downloads/main_v6.py --seeds 1-3 --episode-steps 720 --csv-out analysis/live_local_results.csv --html-out analysis/live_local_results.html --xlsx-out analysis/live_local_results.xlsx --agent-note "main_v6 + C94 feature: feed guard on" --opponent-note "main_v6 baseline"
```
