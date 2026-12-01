# Hami machine-learning proof: operation selection

## What this proves

A small Hami experiment learned a better zlib compression setting from measurements made during the run, persisted that choice, and reused it on fresh inputs. It used no pretrained dataset or third-party Python package. The workload was generated locally and held-out inputs were not reused from training.

## Reproduce

```bash
python3 experiments/machine_learning_proof/compression_policy_proof.py
```

The run measures levels 1, 3, 6 and 9, selects the fastest setting whose compressed output is no more than 3% larger than fixed level 6, saves `experience.json`, then compares fixed level 6 with the learned setting on five fresh 8 MB inputs. `compression_result.json` records the measurements.

## Observed result (2026-12-01)

- Environment: Vercel Linux sandbox, x86_64, 2 vCPUs, Python 3.14.4, zlib 1.3.1.
- Learned choice: zlib level 3 for high-entropy input.
- Five held-out cases: learned choice was faster in 5/5.
- Median speedup: 1.099x (about 9.0% less compression time).
- Output size change: approximately 0% in all five cases; the 3% size constraint passed.
- Separate process replay loaded the saved policy without retraining and was faster on five additional fresh cases: median 1.086x (5.6%–11.2% less time). See `replay_result.json`.

## Limits

This is evidence for one narrow operation and one workload class, on a cloud Linux sandbox. It is not proof of neural-weight learning, general intelligence, always-on monitoring, better FFmpeg/WebRTC performance, Mac hardware performance, or universal optimization. Timing varies with host load. The current result is an experimental artifact, not wired into Hami's production action engine and not integrated into Hami's production action engine.