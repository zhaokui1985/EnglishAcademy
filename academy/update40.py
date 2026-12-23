"""Refresh release clients without regenerating the question bank or reward pools."""
from pathlib import Path
here=Path(__file__).resolve().parent
for path in (here/'index.html',here.parent/'index.html',here.parent/'开始训练.html'):
    s=path.read_text(encoding='utf8')
    def edit(a,b):
        global s
        assert s.count(a)==1,(path,a)
        s=s.replace(a,b)
    if '// review40:start' not in s:
        edit('function start(a){','// review40:start\n// review40:end\nfunction start(a){')
        edit('l.last=today();day().earned','schedule40(l,first);l.last=today();day().earned')
        edit('if(r.done)$(\'#previous\')', 'if(r.done&&r.n)similar40()\n if(r.done)$(\'#previous\')')
        edit('待巩固 · ${a.length}</h2>', '待巩固 · ${a.length}</h2><button onclick="print40()">打印${d.g}错题卷（最多20题）</button>')
        pos=s.rindex('<div class="row"><h2',0,s.index('选择专项</h2>'))
        s=s[:pos]+'${plan40()}'+s[pos:]
    if 'record41(x,l,first)' not in s:
        edit('schedule40(l,first);','record41(x,l,first);schedule40(l,first);')
        edit('if(first){r.first++;','if(r.reviewing)l.tower41=true\n if(first){r.first++;')
        edit('完成这一组啦！</h1>','完成这一组啦！</h1><button onclick="tower41()">🗼 错题之塔</button>')
    if '${foe41(x)}' not in s:
        edit('<section id="question">','<section id="question">${foe41(x)}')
        edit('i:r.i+1,n:0','i:r.i+1,floor41:r.floor41,n:0')
        edit('if(r.done&&r.n)similar40()', 'if(!r.floor41&&r.done&&r.n)similar40()')
    a=s.index('// review40:start')
    b=s.index('// review40:end',a)
    s=s[:a]+'// review40:start\n'+(here/'review.js').read_text(encoding='utf8')+'\n'+s[b:]
    path.write_text(s,encoding='utf8',newline='\n')
