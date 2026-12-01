import json, os, random, statistics, time, zlib
from pathlib import Path
LEVELS=(1,3,6,9); SIZE=8_000_000; REPEATS=7; TOL=1.03
ROOT=Path(__file__).resolve().parent

def data_set(seed, repetitive_text):
 r=random.Random(seed); a=b'abcdefghijklmnopqrstuvwxyz0123456789 \n'
 return {'repetitive':(repetitive_text*(SIZE//len(repetitive_text)+1))[:SIZE], 'mixed':bytes(a[r.randrange(len(a))] for _ in range(SIZE)), 'incompressible':r.randbytes(SIZE)}
def measure(data, level):
 ts=[]; n=0
 for _ in range(REPEATS):
  t=time.perf_counter_ns(); out=zlib.compress(data,level); ts.append((time.perf_counter_ns()-t)/1e9); n=len(out)
 return statistics.median(ts),n
def main():
 print(f'HAMI LEARNING PROOF | host={os.uname().sysname}/{os.uname().machine} python={os.sys.version.split()[0]} zlib={zlib.ZLIB_VERSION}')
 training={}
 for kind,b in data_set(20261201,b'Hami observes the machine, measures outcomes, and learns.\n').items():
  base_t,base_n=measure(b,6); trials={}
  for level in LEVELS:
   t,n=measure(b,level); trials[str(level)]={'seconds':t,'bytes':n}
  allowed=[(v['seconds'],int(k)) for k,v in trials.items() if v['bytes']<=base_n*TOL]
  training[kind]={'level':min(allowed)[1],'baseline_seconds':base_t,'baseline_bytes':base_n,'trials':trials}
  print(f'LEARNED {kind}: level={training[kind]["level"]}; measured {len(LEVELS)} alternatives')
 print('HELD-OUT EVALUATION: new independently generated input; fixed L6 vs learned choice')
 results={}
 for kind,b in data_set(20261202,b'Hami measures before changing a machine operation.\n').items():
  bt,bn=measure(b,6); level=training[kind]['level']; lt,ln=measure(b,level)
  results[kind]={'baseline_seconds':bt,'learned_seconds':lt,'baseline_bytes':bn,'learned_bytes':ln,'learned_level':level,'speedup':bt/lt,'time_reduction_percent':(1-lt/bt)*100,'size_change_percent':(ln/bn-1)*100,'constraint_passed':ln<=bn*TOL}
  x=results[kind]; print(f'{kind:16} L6={bt:.4f}s | learned L{level}={lt:.4f}s | {x["speedup"]:.3f}x | time {x["time_reduction_percent"]:+.1f}% | size {x["size_change_percent"]:+.2f}% | bound={x["constraint_passed"]}')
 report={'evidence_label':'LOCAL_EXPERIMENT_NOT_PRODUCTION_EVIDENCE','learning':'online measured policy selection; no pretrained dataset; held-out input','training':training,'heldout':results,'median_speedup':statistics.median(x['speedup'] for x in results.values()),'improved':sum(x['learned_seconds']<x['baseline_seconds'] for x in results.values()),'total':len(results),'all_constraints_passed':all(x['constraint_passed'] for x in results.values())}
 out=ROOT/'latest_result.json'; out.write_text(json.dumps(report,indent=2)+'\n'); print(f'RESULT median_speedup={report["median_speedup"]:.3f}x improved={report["improved"]}/{report["total"]} constraints={report["all_constraints_passed"]}'); print(f'evidence={out}')
if __name__=='__main__': main()