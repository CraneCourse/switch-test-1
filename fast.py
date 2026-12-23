# fast.py BASE MANIFEST : downloads every file over a few reused connections, checks bytes, status, redirects
import sys,json,hashlib,os,subprocess,tempfile,time
U,M=sys.argv[1],json.load(open(sys.argv[2])); d=tempfile.mkdtemp(dir='.'); t=time.time(); K=list(M)
with open(d+'/cfg','w') as f:
    for i,k in enumerate(K): f.write(f'url = "{U}{k}"\noutput = "{d}/{i}"\n')
o=subprocess.run(['curl','-s','--parallel','--parallel-max','15','--retry','3','-w','%{http_code} %{num_redirects} %{content_type}\n','-K',d+'/cfg'],capture_output=True,text=True).stdout
import collections; print(collections.Counter(o.splitlines()))
bad=[k for i,k in enumerate(K) if not os.path.exists(f'{d}/{i}') or hashlib.sha256(open(f'{d}/{i}','rb').read()).hexdigest()!=M[k]]
print(U,'files',len(K),'identical',len(K)-len(bad),'bad',bad[:6],round(time.time()-t),'s')
