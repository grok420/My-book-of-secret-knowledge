# Runs each exercise (set up, answer, check) in an interactive bash on a terminal. usage: runtty.py ROOT BASH chapter...
import re,sys,os,pty,select,time,tempfile
root,sh,*chs=sys.argv[1:]
skip=os.environ.get('SKIP','').split(',')
def run(script,limit=45):
    d=tempfile.mkdtemp(); f=os.path.join(d,'s.sh'); open(f,'w').write(script+'\necho "@@""END"\n')
    pid,fd=pty.fork()
    if pid==0:
        os.environ.update(PS1='',BASH_SILENCE_DEPRECATION_WARNING='1',TERM='xterm'); os.execvp(sh,[sh,'--norc','--noprofile','-i'])
    time.sleep(.3); os.write(fd,f'. {f}\n'.encode()); out=b'';t=time.time()
    while time.time()-t<limit and b'@@END' not in out:
        r,_,_=select.select([fd],[],[],.5)
        if r:
            try: out+=os.read(fd,65536)
            except OSError: break
    ok=b'@@END' in out
    os.write(fd,b'\nexit\nexit\n'); time.sleep(.2); 
    try: os.kill(pid,9)
    except OSError: pass
    os.close(fd); os.waitpid(pid,0)
    return ok,out.decode(errors='replace').replace('\r\n','\n').replace('@@END','')
b=lambda x:'\n'.join(re.findall(r'```bash\n(.*?)```',x,re.S))
bad=0
for c in chs:
    t=open(f'{root}/chapters/{c}.md').read(); t=t[t.index('\n## Exercises'):]
    for s in re.split(r'\n(?=### \d)',t)[1:]:
        ttl=s.split('\n')[0]
        if any(k and k in ttl for k in skip): print('SKIP',ttl); continue
        pre,rest0=s.split('<details>'); ans=rest0.split('</details>')[0]
        setup,rest=pre.split('**Try it:**'); tr,chk=rest.split('**Check yourself')
        A=re.findall(r'```bash\n(.*?)```',ans,re.S); py=re.findall(r'```python\n(.*?)```',ans,re.S)
        sc=b(setup)+'\n'
        if 'Spot the changed' in ttl: sc+=A[0]+b(tr)+A[1]
        elif py:
            f=tempfile.mktemp(); open(f,'w').write(py[0])
            sc+=f"python3 - <<'X'\ns=open('server.py').read();s=s.replace('    # Your answer goes here.\\n',open('{f}').read());open('server.py','w').write(s)\nX\npython3 server.py >/dev/null & sleep 1\n"
        elif 'Leave a job' in ttl: sc+="tmux new -d -s lab; tmux send-keys -t lab 'bash slow.sh' Enter; sleep 1\n"
        else: sc+='\n'.join(A)
        kl=re.search(r'Before you (?:clean up|clean)[^`]*`([^`]+)`',s)
        sc+='\necho "== check"\n'+b(chk)+'\n'+(kl[1]+'\n' if kl and 'Ctrl' not in kl[1] else '')+'kill $(jobs -p) 2>/dev/null\ncd ~ && rm -rf -- "${LAB:?}"\n'
        exp=re.findall(r'```text\n(.*?)```',chk,re.S)
        ok,o=run(sc)
        o=re.sub(r'\x1b\[[?0-9;]*[A-Za-z]','',o); clean='\n'.join(l for l in o.split('\n') if not re.match(r'\[\d+\]',l))
        good=ok and all(e.strip() in clean for e in exp)
        bad+=not good
        print('PASS' if good else 'FAIL',('' if exp else '(read output)'),c,ttl)
        if not good or not exp or os.environ.get('V'): print('   | '+'\n   | '.join(o.strip().split('\n')))
print('failures:',bad)
