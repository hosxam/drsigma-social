"""load modules of the finished film leakyladder from source, with every path pointed at this folder (nothing of theirs is written to)"""
import sys,types,os
SRC='/home/claude/px/vid/leakyladder/';ME='/home/claude/px/vid/twolegs/'
sys.path[:0]=['/home/claude/px',ME,SRC+'lib','/home/claude/px/mesh']
SUB=[("'/home/claude/px/vid/leakyladder/lib/'","'%s'"%ME),("sys.path.insert(0,'/home/claude/px/vid/leakyladder/lib')","pass"),("sys.path.insert(0,'/home/claude/px/vid/leakyladder')","pass"),('/home/claude/px/vid/leakyladder/',ME)]
def use(n,*sub,sd=''):
    s=open(SRC+sd+n+'.py').read()
    for a,b in list(sub)+SUB:
        if (a,b) in sub:assert a in s,(n,a)
        s=s.replace(a,b)
    m=types.ModuleType(n);m.__file__=ME+n+'.py';sys.modules[n]=m;exec(compile(s,n,'exec'),m.__dict__);return m
