import json, random, statistics, time, zlib
from pathlib import Path
SIZE=8_000_000; LEVELS=(1,3,6,9); REPEATS=7; TOL=1.03
ROOT=Path(__file__).resolve().parent

def bench(b, level):
 t=[]; n=0
 for _ in range(REPEATS):
  start=time.perf_counter_ns(); out=zlib.compress(b,level); t.append((time.perf_counter_ns()-start)/1e9); n=len(out)
 return statistics.median(t),n

def random_bytes(seed): return random.Random(seed).randbytes(SIZE)

def main():
 print('HAMI EXPERIMENT: learn a faster compression setting for high-entropy input')
 train=random_bytes(20261201); base_t,base_n=bench(train,6); trials={}
 for level in LEVELS:
  t,n=bench(train,level); trials[str(level)]={'median_seconds':t,'output_bytes':n}
 eligible=[(v['median_seconds'],int(k)) for k,v in trials.items() if v['output_bytes']<=base_n*TOL]
 chosen=min(eligible)[1]
 memory={'task':'zlib compression','input_class':'high-entropy bytes','baseline_level':6,'learned_level':chosen,'size_tolerance':TOL,'training_trials':trials}
 (ROOT/'experience.json').write_text(json.dumps(memory,indent=2)+'\n')
 print(f'LEARNED: level {chosen}; training trials={trials}')
 print('HELD-OUT: five fresh 8 MB inputs, never used during learning')
 rows=[]
 for seed in range(20261210,20261215):
  b=random_bytes(seed); bt,bn=bench(b,6); lt,ln=bench(b,chosen)
  row={'baseline_seconds':bt,'learned_seconds':lt,'speedup':bt/lt,'time_reduction_percent':(1-lt/bt)*100,'size_change_percent':(ln/bn-1)*100,'constraint_passed':ln<=bn*TOL}; rows.append(row)
  print(f'case {seed}: fixed L6 {bt:.4f}s -> learned L{chosen} {lt:.4f}s | {row["speedup"]:.3f}x | {row["time_reduction_percent"]:+.1f}% time | {row["size_change_percent"]:+.3f}% size | bound={row["constraint_passed"]}')
 median=statistics.median(x['speedup'] for x in rows); improved=sum(x['learned_seconds']<x['baseline_seconds'] for x in rows)
 report={'evidence_label':'LOCAL_SANDBOX_EXPERIMENT','training':memory,'heldout':rows,'median_speedup':median,'improved_cases':improved,'total_cases':len(rows),'all_constraints_passed':all(x['constraint_passed'] for x in rows)}
 (ROOT/'compression_result.json').write_text(json.dumps(report,indent=2)+'\n')
 print(f'FINAL median speedup={median:.3f}x; improved={improved}/5; size constraint passed={report["all_constraints_passed"]}')
 print('Saved persistent policy: experience.json; saved measurements: compression_result.json')
if __name__=='__main__': main()