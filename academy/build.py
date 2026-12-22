from pathlib import Path
import json,re,ast,secrets,hashlib,shutil,sys
base=Path(__file__).resolve().parent
root=base.parent
out=root/'英语训练营'
out.mkdir(exist_ok=True)
def read(p):return p.read_text(encoding='utf8')
def js(x):return json.dumps(x,ensure_ascii=False)
src=root/'EnglishAdventure-OpenSource'/'src'
game='\n'.join(read(src/(name+'.js')) for name in ['glossary','dictionary','snow','lessons','study'])
words=json.JSONDecoder().raw_decode(game.split('const schoolGlossary=')[1])[0]
for start in ['for(const entry of `a 一个','for(const pair of `mia 米娅']:
    words.update(line.split(' ',1) for line in game[game.index(start):].split('`')[1].splitlines() if ' ' in line)
for group in re.findall('`([^`]+)`',game.split('const snowPractice=')[1].split('].map')[0]):
    for line in group.splitlines():
        if line.count('|')>=2:
            w,z,*_=line.split('|')
            words[w.lower()]=z
for pair in """afternoon 下午;ai 人工智能;along 沿着;aren't 不是（are not）;badly 糟糕地;betty 贝蒂;bin 垃圾桶;bit 咬（bite 的过去式）;bite 咬;bowl 碗;brought 带来（bring 的过去式）;carton 纸盒;cinderella 灰姑娘;classroom 教室;clearly 清楚地;coffee 咖啡;couldn't 不能（could not）;cream 奶油;drive 驾驶;dumpling 饺子；rice dumpling 粽子;ear 耳朵;emma 艾玛;especially 尤其;far 远的；远地;few 很少；a few 一些;fridge 冰箱;game 游戏；比赛;grandparent 祖父母或外祖父母中的一位;hand 手;isn't 不是（is not）;laugh 笑;li 李;lin 林;longping 隆平;loud 大声的;mountain 山;mustn't 禁止；不可以;nineth 拼写错误，正确为 ninth;oh 哦;pair 一双；一对;peter 彼得;playground 操场;plogging 慢跑捡垃圾;polar 极地的;policeman 男警察;prince 王子;rubber 橡皮;sixth 第六;skate 滑冰;smell 闻起来；气味;snack 零食;student 学生;subway 地铁;symbol 象征;that's 那是;tidily 整齐地;understand 理解;vase 花瓶;wake 醒来;we'll 我们将要;women 妇女（woman 的复数）;zoo 动物园;try 尝试；try on 试穿;take 拿；乘坐；服用;wear 穿着；戴着;get 得到；get on 上车；get off 下车;look 看；看起来；look for 寻找;turn 转弯；轮到;have 有；吃喝；have to 不得不;ice 冰；ice cream 冰激凌;shouldn't 不应该;tomatoes 番茄（复数）;potatoes 土豆（复数）;mushroom 蘑菇;t 正确（判断题）;f 错误（判断题）""".split(';'):
    k,v=pair.split(' ',1)
    words[k]=v
bank=[]
def add(g,t,q,a,opt=[],hint='',source='',passage=''):
    bank.append(dict(g=g,t=t,q=q,a=a,o=opt,h=hint,s=source,p=passage,id=hashlib.sha256((g+t+q+passage).encode()).hexdigest()[:14]))
hints="""回答中有 Because，说明问的是原因。|She 是第三人称单数，选对应的 be 动词。|代词放在 try 和 on 中间。|主语是一个人，注意 have 的三单形式。|girls 是复数，用动词原形。
步行的固定短语是 on foot。|your brother 是第三人称单数，问出行方式用助动词。|这里要填表示职业的名词。|Mike 是一个人，动词用三单形式。|friends 是复数，动词用原形。
在某个路口用介词 at。|get 后接地点名词时要加 to。|到站了，该下车了。|祈使句用动词原形开头。|Let's 后用动词原形。
What's wrong with ...? 用来询问某人怎么了。|should 后接动词原形。|牙疼时不应该吃太多糖。|一只耳朵是单数，动词要变形。|刷牙时要用 tooth 的复数。
Look 提醒我们动作正在发生，Dad 是单数。|twins 是复数，选对应的 be 动词。|help 后用人称代词宾格。|make 去掉词尾 e 再加 ing。|run 双写 n 再加 ing。
soup 不可数，be 动词用单数。|Are you ...? 问一个人时，回答用 I 加对应的 be 动词。|在这里疑问句中的“一些”用 any。|three 提示复数，potato 词尾加 es。|is 后用动词的现在分词。
月份前用 in。|想想吃月饼和赏月的节日。|农历九月初九是敬老的节日。|grandpa 是单数，watch 词尾加 es。|规则名词复数加 s。
具体日期前用 on。|回答是月份，问的是时间。|第九要用序数词，注意去掉 e。|楼层用序数词，two 的序数词不规则。|十二的序数词把 ve 换成 f 再加 th。""".splitlines()
for i,u in enumerate(read(root/'grade5b.py').split('"""')[1].split('\n\n'),1):
    title,*lines,tip=u.splitlines()
    passage=''
    for j,line in enumerate(lines):
        if '|' not in line:passage=line;continue
        q,*o,a=line.split('|')
        if o:
            o=o[0].split('/')
            a=o['ABC'.index(a)]
        if passage:o=['T','F']
        if j<2:
            words[a.split(' / ')[0].lower()]=q
            q='写单词：'+q
        h=hints[i-1].split('|')[j-2] if 2<=j<=6 else '回到短文，对照人物、时间和动作。' if passage else '注意词性和单复数。' if j<2 else title.split('|')[1]+'。'+tip
        add('五下',f'U{i} '+title.split('|')[0],q,a,o,h,'原创同步练习',passage)
topics=ast.literal_eval(game.split('const skyTopics=')[1].splitlines()[0])
tips='留意节日的习俗、日期和序数词。|先看空格前后的数量和词性。|先读问句，判断对方询问什么。|找过去的时间标志，注意 did 后用原形。|回忆动词的过去式，注意不规则变化。|will 后接原形，be going to 表示计划。|结合人物、国家与文化背景判断。|注意介词后的动词形式和固定搭配。|从减少浪费和保护环境的角度理解句意。|What 后常跟名词短语，How 后常跟形容词。|先判断物品的用途，再检查时态。|分开看每一个空，再通读检查搭配。'.split('|')
for t,h,group in zip(topics,tips,re.findall('`([^`]+)`',game.split('const skySets=[')[1].split('].map')[0])):
    for line in group.splitlines():
        n,q,a,*o=line.split('|')
        add('六上',t,q,a,[a,*o],h,'六上专项 '+n)
assert len(bank)==228
notes={}
for sheet in ('03','07'):
    part=game.split('const grammarNotes=')[1].split("'"+sheet+"':{")[1].split('}')[0]
    for num,note in re.findall(r"(\d+):'((?:\\.|[^'\\])*)'",part):
        notes[sheet+'-'+num]=note.replace("\\'","'")
for x in bank:
    if x['g']=='六上':x['note']=notes.get(x['s'].split()[-1],'')
for row in """are many boys in the mountain
is a beautiful garden in our school
isn't any milk in the glass
is some bread on the table
are twenty desks in our classroom
is a bird in the tree
aren't any keys on the desk
is some apple juice in the glass
is a bed and two chairs in Betty's room
isn't any water in the fridge
are some flowers and a vase on the desk
is an ice cream in the boy's hand
is a teacher and many students in our classroom
are many birds and a lion in the forest
is an orange on the table
are some bananas on the plate
isn't any coffee in the cup
are some women over there
are two pencils in the pencil box
is a bed in the bedroom
are some apples on the table
is some rice in the bowl
is a boy and some girls in the office
are two pens and a book in the bag
is lots of soup in the bowl
are a lot of students in the playground
is a pair of shoes near the bed
are two bowls of soup on the table
isn't any soup on the table
is some tea in the glass
are some trees and flowers near the house
is a carton of milk over there
is some hot water in the bottle
are two rubbers and a pen in the pencil case""".splitlines():
    a,q=row.split(' ',1)
    add('五上','There be 专项','There ___ '+q+'.',a,['is','are',"isn't","aren't"],'看离空格最近的名词：单数或不可数用 is，复数用 are。这里 any 提示否定。','苏学精品五上 · PDF 10')
for row in """Let ___ (we) go and have a look.|us|let 后的人称代词用宾格。
There is a party at the ___ (prince) house.|prince's|谁的房子？用名词所有格。
I don't have ___ (some) nice gloves.|any|否定句里 some 通常要换一个词。
The mushroom ___ (look) so nice.|looks|主语是单数，注意动词第三人称单数。
Cinderella ___ (try) on the shoe and it fits well.|tries|辅音字母加 y 结尾，变 y 为 i 再加 es。
He ___ (not understand) my words.|doesn't understand / does not understand|用第三人称单数助动词否定，实义动词保持原形。
Can she ___ (go) to the party?|go|情态动词后用原形。
This new dress fits me ___ (good).|well|修饰 fits 要用副词。
She ___ (不得不) come back before 10 o'clock.|has to|注意 she 要搭配 have 的第三人称单数。
Time ___ (take) off the clothes and go to bed.|to take|Time 后用不定式表示该做某事了。
Don't eat too many ___ (sweet).|sweets|many 后接可数名词复数。
These mushrooms are bad for us. We can't eat ___ (they).|them|动词后用人称代词的宾格。
There ___ (be) a big tree and some mushrooms near the river.|is|看最靠近空格的 a big tree。
Peter and Tom ___ (watch) TV every Sunday.|watch|两个人作主语，一般现在时用原形。
I can skate very ___ (good).|well|修饰 skate 用副词。
I ___ go to the party.（将 can 改为否定）|can't / cannot|情态动词可以直接加 not。
Nancy ___ on the new clothes and shoes.（填 put 的适当形式）|puts|Nancy 是第三人称单数。
I ___ snacks.（将 I have some snacks. 改为否定句）|don't have any / do not have any|主语 I 用 do，否定句注意 some 的变化。""".splitlines():
    q,a,h=row.split('|')
    add('五下','U1 苏学进阶',q,a,[],h,'苏学五下 · PDF 9–10 改编')
for i,group in enumerate("""狮子和老鼠|The mouse ___ the net yesterday.|bit|bite|bites|yesterday 提示过去式。|The lion laughed ___.|loudly|loud|happy|用副词修饰 laughed。
好习惯|He always ___ his teeth before bed.|brushes|brush|brushing|he 作主语，注意第三人称单数。|We should keep our rooms ___.|tidy|tidily|badly|keep + 名词 + 形容词。
健康饮食|There is ___ milk left in the cup.|a little|a few|many|milk 是不可数名词。|I eat a few ___ every day.|apples|rice|bread|a few 后接可数名词复数。
道路安全|You ___ run a red light.|mustn't|must|should|红灯时禁止通行。|We must ___ for a zebra crossing.|look|looks|looking|情态动词后接原形。
聚会|They ___ going to have a party.|are|is|am|根据 They 选择 be 动词。|What will you ___ to the party?|bring|brought|bringing|will 后接动词原形。
有趣的国家|Which animal is a symbol of Australia?|kangaroo|panda|polar bear|想想澳大利亚特有的有袋动物。|I will find out ___ this country.|about|at|to|find out about 表示了解。
暑假计划|How ___ will you stay there? — For a week.|long|many|much|回答是一段时间。|She will ___ to London in July.|go|went|goes|will 后接动词原形。
梦想|My sister wants ___ a dentist.|to be|be|being|want 后用不定式。|A ___ flies a plane.|pilot|cook|dentist|找出负责驾驶飞机的职业。""".splitlines(),1):
    title,*items=group.split('|')
    t=f'U{i} '+title
    for j in [0,5]:
        q,a,b,c,h=items[j:j+5]
        add('六下',t,q,a,[a,b,c],h,'原创专项')
    for pair in ['lion 狮子;mouse 老鼠;net 网;weak 虚弱的','habit 习惯;tidy 整洁的;early 早地;finish 完成','diet 饮食;healthy 健康的;rice 米饭;meat 肉','road 道路;safe 安全的;light 灯;cross 穿过','party 聚会;balloon 气球;clown 小丑;begin 开始','country 国家;kangaroo 袋鼠;Australia 澳大利亚;visitor 游客','plan 计划;travel 旅行;London 伦敦;summer 夏天','dream 梦想;pilot 飞行员;scientist 科学家;dentist 牙医'][i-1].split(';'):
        a,z=pair.split()
        words[a.lower()]=z
        add('六下',t,'写单词：'+z,a,[],'注意字母顺序。','原创专项')
assert len(set(x['id'] for x in bank))==len(bank)
from collections import defaultdict,deque
legacy=defaultdict(deque)
for source,uid,opts in json.loads(read(base/'legacy-six.json')):
    legacy[source].append((uid,opts))
seen={}
for x in json.loads(read(base/'sixbank.json')):
    old=legacy[x['s']].popleft() if legacy[x['s']] else None
    if old and old[0] in seen:
        prior=seen[old[0]]
        assert prior['q']==x['q'] and not prior['o']
        prior['a']=' / '.join(dict.fromkeys((prior['a']+' / '+x['a']).split(' / ')))
        continue
    add(x['g'],x['t'],x['q'],x['a'],x['o'],x['h'],x['s'],x.get('p',''))
    if old:
        bank[-1]['id']=old[0]
        seen[old[0]]=bank[-1]
        if sorted(old[1])!=sorted(x['o']):bank[-1]['oldOpts']=old[1]
assert not any(legacy.values())
from vocabulary import adapt
adapt(bank)
assert len(set(x['id'] for x in bank))==len(bank)
assert all(x['a'].strip() and (not x['o'] or x['a'] in x['o']) for x in bank)
print('bank questions:',len(bank))
catalog=json.loads(read(base/'catalog.json'))
pool=base/'tickets.json'
if not pool.exists():
    pool.write_text(js([[''.join(secrets.choice('ABCDEFGHJKLMNPQRSTUVWXYZ23456789') for _ in range(16)) for j in range(500)] for i in range(3)]))
codes=json.loads(read(pool))
while len(codes)<len(catalog):
    item=catalog[len(codes)]
    size=365*item[6] if item[4] in ('nova','dailyPack') else 100 if item[6] else 10
    codes.append([''.join(secrets.choice('ABCDEFGHJKLMNPQRSTUVWXYZ23456789') for _ in range(16)) for j in range(size)])
pool.write_text(js(codes))
hashes={hashlib.sha256(c.encode()).hexdigest():i for i,l in enumerate(codes) for c in l}
assert len(hashes)==sum(map(len,codes))
rows=[{k:v for k,v in x.items() if k in ('id','g','t','q','a','o','p','context','h') and v} for x in bank]
nova={key:catalog[i][5] for key,i in hashes.items() if catalog[i][4]=='nova'}
generated='const campBank='+js(rows)+'\nconst novaCodes='+js(nova)+'\n'
(src/'academy-bank.js').write_text(generated,encoding='utf8')
if '--bank-only' in sys.argv:
    sys.exit()
game=read(root/'Adventure-V25.html')
if generated not in game:
    raise RuntimeError('Run build-v25.ps1 to sync the game question bank first')
from upgrade import upgrade
g=upgrade(game,base,read,js(catalog),js(hashes))
(out/'冒险联动版.html').write_text(g,encoding='utf8')
for i,f in enumerate(sorted(root.glob('苏*.pdf'))):shutil.copyfile(f,out/['五下.pdf','五上.pdf'][i])
mat6=out/'6年级英语资料'
for i in (3,7):
    src=next(mat6.glob(f'专题{i:02}*.pdf'))
    shutil.copyfile(src,out/f'六上{i}.pdf')
html=read(base/'index.html').replace('/*ARCHIVE*/',read(base/'archive.js'))
clue='function markHints(root){const comic=null,tokens=[];\n'+game[game.index(' for(const container of comic?'):game.index(" if(!picks.length)root.classList.add('redClue')")]+'}\nfunction clueFallback(root){if(!root.querySelector(".redClue"))root.classList.add("redClue")}'
html=html.replace('/*DATA*/',f'const bank={js(bank)},words={js(words)},tickets={js(codes)},catalog={js(catalog)};\n{clue}')
html=html[:html.index('const prizes=')]+read(base/'shop.js')+'\n'+html[html.index('async function copyCode') : html.index('function buy(i)')]+'home()\n</script></html>'
(out/'开始训练.html').write_text(html,encoding='utf8')
print(len(bank),len(words))
