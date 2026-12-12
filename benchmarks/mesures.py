import time
import tep_core as tep

def main():
    start=time.perf_counter()
    results=[tep.experience(i,100,1000) for i in range(20)]
    print('TEP:',sum(r['exact'] for r in results),'sur 20;',sum(r['tentatives'] for r in results),'tentatives;',time.perf_counter()-start,'s')
    start=time.perf_counter()
    results=[tep.resoudre(lambda x: 2*x+15==125,100,1000) for _ in range(20)]
    print('Adaptateur:',sum(x==55 for x in results),'sur 20;',time.perf_counter()-start,'s')
    start=time.perf_counter()
    results=[(125-15)//2 for _ in range(20)]
    print('Algèbre directe:',len(results),'sur 20;',time.perf_counter()-start,'s')
if __name__=='__main__': main()
