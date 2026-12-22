"""Import the six-grade term practice series and extra banks into sixbank.json."""
from pathlib import Path
import pymupdf, re, json
from itertools import product

root = Path(__file__).resolve().parents[1]
mat = root / '英语训练营/6年级英语资料'
base = Path(__file__).resolve().parent
out = []
warnings = []

def add(t, q, a, o=[], h='', s=''):
    out.append(dict(g='六上', t=t, q=q, a=a, o=o, h=h, s=s))

def pdf(name):
    p = next(mat.glob(name + '*.pdf'))
    with pymupdf.open(p) as doc:
        return ''.join(pg.get_text() for pg in doc)

def strip_pages(t):
    return re.sub(r'学科网（北京）股份有限公司\s*第\s*\d+\s*页共\s*\d+\s*页', '', t)

def clean(t):
    return re.sub(r'_{3,}', '___', re.sub(r'\s+', ' ', t)).strip()

def blank(s):
    """Convert '__________(word)' hints to a single '___'; drop Chinese annotations."""
    s = re.sub(r'\([^)]*[\u4e00-\u9fff][^)]*\)', '', s)
    s = re.sub(r'\([^)]*/[^)]*\)', ' ', s)
    s = re.sub(r'\)(?=[a-zA-Z_])', ') ', s)
    s = clean(s)
    s = re.sub(r'___(?=[A-Za-z])', '___ ', s)
    return s

def seg_answer(seg):
    seg = seg.split('解析')[0].replace('\n', ' ').strip().strip('.').strip()
    toks = []
    for w in seg.split():
        if re.match(r'^[A-Za-z]', w):
            toks.append(w)
        elif toks:
            break
    return ' '.join(toks)

def keymap(key):
    entries = {}
    pos = [(int(m.group(1)), m.start(), m.end()) for m in re.finditer(r'(?<!\d)(\d{1,3})\.\s*', key)]
    for i, (n, start, end) in enumerate(pos):
        stop = pos[i + 1][1] if i + 1 < len(pos) else len(key)
        ans = seg_answer(key[end:stop])
        if ans:
            entries[n] = ans
    return entries

def expand_word(w):
    if w.endswith('(s)'):
        return [w[:-3], w[:-3] + 's']
    return [w]

def expand_phrase(ans):
    """Word-level slash expansion for dictation phrases, with paren removal."""
    variants = set()
    for alt in re.split(r'\s*/\s*', ans.strip()):
        cols = [[x for x in w.split('/') if x] if '/' in w else [w] for w in alt.split()]
        for combo in product(*cols):
            v = ' '.join(x for x in combo if x).strip()
            if v:
                variants.add(v)
                if '(' in v:
                    variants.add(re.sub(r'\([^)]*\)\s*', '', v).strip())
    return variants

def answer_variants(ans, blanks=None):
    """Expand answers: ';' and ',' split blanks, '/' is alternatives.
    When the part count matches the question's blank count, each part is one blank."""
    ans = ans.replace('；', ';').replace('，', ',').replace('／', '/').replace('、', ',')
    ans = re.sub(r'\s+', ' ', ans).strip()
    parts = [p.strip() for p in re.split(r'[;,]', ans) if p.strip()]
    if blanks and len(parts) == blanks:
        cols = []
        for b in parts:
            alts = set()
            for alt in re.split(r'\s*/\s*', b):
                words = [[x for x in w.split('/') if x] if '/' in w else expand_word(w) for w in alt.split()]
                if not words:
                    continue
                for combo in product(*words):
                    v = ' '.join(x for x in combo if x)
                    if v:
                        alts.add(v)
            cols.append(sorted(alts))
        return [' '.join(c) for c in product(*cols)]
    variants = set()
    for alt in re.split(r'\s*/\s*', ans):
        cols = [expand_word(w.strip(',;')) for w in alt.split() if w.strip(',;')]
        for combo in product(*cols):
            v = ' '.join(x for x in combo if x)
            if v:
                variants.add(v)
    return sorted(variants)

def add_typed(t, q, ans, h='', s=''):
    blanks = q.count('___')
    add(t, q, ' / '.join(answer_variants(ans, blanks)), [], h, s)

def mcq(t, q, opts, answer, h='', s=''):
    a = answer if answer in opts else next((o for o in opts if o.lower() == answer.lower()), None)
    if a is None:
        warnings.append(f'mcq mismatch {answer} in {opts}')
        return
    add(t, q, a, [a] + [o for o in opts if o != a], h, s)

def qnum_split(text):
    parts = re.split(r'(?<!\d)(\d{1,3})\.\s*', text)
    res = {}
    for i in range(1, len(parts) - 1, 2):
        n = int(parts[i])
        if n not in res:
            res[n] = parts[i + 1]
    return res

def typed_pairs(topic, body_text, km, source, maxn=100, transform=None):
    qs = qnum_split(body_text)
    count = 0
    for n in sorted(qs):
        if n > maxn or n not in km:
            if n <= maxn and n in qs:
                warnings.append(f'{source} missing answer {n}')
            continue
        q = transform(qs[n]) if transform else qs[n]
        add_typed(topic, q, km[n], '', f'{source}-{n}')
        count += 1
    return count

# ================= 专题08 首字母填词 (100) =================
t = strip_pages(pdf('专题08首字母填词'))
body = t.split('专项训练')[2].split('参考答案')[0]
body = body.split('一、根据所给首字母')[1]
key = t.split('参考答案')[1]
print('08:', typed_pairs('首字母填词', body, keymap(key), '六上专题08', transform=blank))

def ksection(key, a, z=None):
    """Answer keymap between heading a and heading z."""
    i = key.find(a)
    if i < 0:
        return {}
    seg = key[i + len(a):]
    if z:
        j = seg.find(z)
        if j >= 0:
            seg = seg[:j]
    return keymap(seg)

def ksecs(key, parts):
    """Split the answer key by section headings and keymap each."""
    res = {}
    marks = sorted({key.find(p) for p in parts if key.find(p) >= 0})
    for i, pos in enumerate(marks):
        start = pos
        stop = marks[i + 1] if i + 1 < len(marks) else len(key)
        res[key[start:start + 2]] = keymap(key[start:stop])
    return res

# ================= 专题05 选词填空 =================
t = strip_pages(pdf('专题05选词或短语'))
body, key = t.split('参考答案')
km1 = ksection(key, '一、', '二、')
km2 = ksection(key, '二、', '三、')
flat = re.sub(r'\s+', ' ', body)
sec1 = flat[flat.find('一、选词填空'):flat.find('二、选择合适')]
for n, text in sorted(qnum_split(sec1).items()):
    if n > 45 or n not in km1:
        if n <= 45:
            warnings.append(f'05 missing {n}')
        continue
    pairs = [p.strip() for p in re.findall(r'_{3,}\(([^)]+)\)', text)]
    q = blank(text)
    if len(pairs) == 1:
        a, b = [p.strip() for p in pairs[0].split('/')]
        ans = km1[n]
        other = b if a.lower() == ans.lower() else a
        mcq('选词填空', q, [ans, other], ans, '', f'六上专题05-{n}')
    else:
        add_typed('选词填空', q, km1[n], '', f'六上专题05-{n}')
sec2 = flat[flat.find('二、选择合适'):flat.find('三、从方框')]
for n, text in sorted(qnum_split(sec2).items()):
    if n in (49,50):
        add_typed('选词填空',blank(text) if n==49 else 'Wang Zhiqin is a Chinese ___ ___. She helps China lead in mobile technology.','watch away from' if n==49 else 'woman scientist',
                  '按顺序填写两个空，用空格隔开。',f'六上专题05-{n}')
        continue
    if n not in km2 or km2[n] not in ('A', 'B'):
        continue
    m = re.search(r'\(A\.([^/]+)/B\.([^)]+)\)', text)
    if not m:
        continue
    opts = [m.group(1).strip(), m.group(2).strip()]
    q = blank(text)
    mcq('选词填空', q, opts, opts[0] if km2[n] == 'A' else opts[1], '', f'六上专题05-{n}')
for part, tag in [('（一）', '四1'), ('（二）', '四2'), ('（三）', '四3')]:
    kb = key.split(part)[1]
    kb = kb[:kb.find('（二）')] if part == '（一）' else kb[:kb.find('（三）')] if part == '（二）' else kb
    bb = flat.split(part)[1]
    bb = bb[:bb.find('（二）')] if part == '（一）' else bb[:bb.find('（三）')] if part == '（二）' else bb[:bb.find('参考答案')]
    kp, qp = keymap(kb), qnum_split(bb)
    for n in sorted(qp):
        if n <= 10 and n in kp:
            add_typed('选词填空', blank(qp[n]), kp[n], '', f'六上专题05-{tag}-{n}')
print('05 done, bank size', len(out))

# ================= 专题04 语法 =================
t = strip_pages(pdf('专题04语法'))
body, key = t.split('参考答案')

def kpart(section, part):
    k = key.split(section)[1]
    m = re.search(r'\[语法\d+\]', k[2:])
    k = k[:k.find(m.group(0), 2)] if m else k
    i = k.find(part + '、')
    if i < 0:
        return {}
    kk = k[i + 2:]
    m2 = re.search(r'\n[二三四五六七八九十]、', kk)
    if m2:
        kk = kk[:m2.start()]
    return keymap(kk)

def bpart(section, part):
    b = body.split(section)[1]
    m = re.search(r'\[语法\d+\]', b[2:])
    b = b[:b.find(m.group(0), 2)] if m else b
    i = b.find(part + '、')
    if i < 0:
        return ''
    bb = b[i + 2:]
    m2 = re.search(r'\n[二三四五六七八九十]、', bb)
    return bb[:m2.start()] if m2 else bb

def mcq_part(section, part, topic):
    b, k = bpart(section, part), kpart(section, part)
    parts = re.split(r'\(\s*\)(\d+)\.\s*', b)
    n = 0
    for i in range(1, len(parts) - 1, 2):
        num = int(parts[i])
        chunk = parts[i + 1]
        j = chunk.find('\nA.')
        if j < 0:
            continue
        q = clean(chunk[:j])
        opts = [(letter, clean(text)) for letter, text in re.findall(r'([A-D])\.\s*(.*?)(?=\s+[A-D]\.|$)', chunk[j:], re.S)]
        if num not in k or not opts:
            continue
        letters = [o[0] for o in opts]
        idx = letters.index(k[num]) if k[num] in letters else -1
        if idx < 0:
            warnings.append(f'04 {section}{part} #{num}={k[num]}')
            continue
        mcq(topic, q, [o[1] for o in opts], opts[idx][1], '', f'六上专题04-{num}')
        n += 1
    return n

def fill_part(section, part, topic):
    b, k = bpart(section, part), kpart(section, part)
    qs = qnum_split(b)
    n = 0
    for num in sorted(qs):
        if num in k:
            add_typed(topic, blank(qs[num]), k[num], '', f'六上专题04-{num}')
            n += 1
    return n

bv = bpart('[语法01]', '一')
verbs = re.findall(r'(\w+)→_{3,}', bv)
kv = [v.strip() for v in key.split('[语法01]')[1].split('一、')[1].split('二、')[0].split(',')]
assert len(verbs)==len(kv)==6
for w, a in zip(verbs, kv):
    add('语法专项', f'写出 {w} 的过去式：___', a, [], '', '六上专题04')
print('04 verbs', len(verbs))
print('04 01二', fill_part('[语法01]', '二', '语法专项'))
print('04 01三', mcq_part('[语法01]', '三', '语法专项'))
print('04 02一', mcq_part('[语法02]', '一', '语法专项'))
b3, k3 = bpart('[语法03]', '一'), kpart('[语法03]', '一')
for n in sorted(qnum_split(b3)):
    if n in k3:
        add_typed('语法专项', blank(qnum_split(b3)[n]), k3[n], '', f'六上专题04-{n}')
print('04 03一', len(qnum_split(b3)))
for sec, prt in [('[语法05]', '一'), ('[语法05]', '二'), ('[语法06]', '一'), ('[语法06]', '二'),
                 ('[语法07]', '一'), ('[语法07]', '二'), ('[语法08]', '一'), ('[语法09]', '一'),
                 ('[语法10]', '一'), ('[语法10]', '二'), ('[语法11]', '一'), ('[语法11]', '二'),
                 ('[语法12]', '一'), ('[语法12]', '二')]:
    count = mcq_part(sec, prt, '语法专项') if re.search(r'单项选择', bpart(sec, prt)) else fill_part(sec, prt, '语法专项')
    print('04', sec, prt, count)
print('04 done, bank size', len(out))

# ================= 专题03 补漏 =================
t = strip_pages(pdf('专题03用所给词的适当形式填空'))
body, key = t.split('参考答案')
sec = body.split('一、用所给词的适当形式填空。')[1]
km = keymap(key)
km[24]='are going to buy / will buy'
already = {1, 3, 6, 7, 8, 9, 11, 12, 13, 15, 16, 19, 21, 22, 23, 27, 29, 34, 35, 36, 37,
           43, 45, 49, 50, 51, 53, 55, 62, 64, 67, 70, 74, 75, 79, 83}
qs = qnum_split(sec)
missing = sorted(set(range(1, 101)) - already)
for n in missing:
    if n not in qs or n not in km:
        warnings.append(f'03 missing {n}')
        continue
    add_typed('词形填空 · 补漏', blank(qs[n]), km[n], '看时间标志和固定搭配，注意词形变化。', f'六上专题03-{n}')
print('03 added', len(missing))

# ================= 专题07 补漏 (3) =================
mcq('单项选择 · 补漏', 'We can use ___ bags instead of plastic bags to protect the Earth.',
    ['paper', 'cloth', 'glass'], 'cloth', '', '六上专题07-17')
mcq('单项选择 · 补漏', "When I was five, I ___ read or write.",
    ['can', 'could', "couldn't"], "couldn't", '', '六上专题07-23')
mcq('单项选择 · 补漏', '—What do you do to take care of the Earth? —Every time I order takeaway, I always choose "No chopsticks（筷子）." It\'s a way to save ___.',
    ['water', 'wood', 'plastic', 'cloth'], 'wood', '', '六上专题07-81')

# ================= 专题06 词汇 =================
t = strip_pages(pdf('专题06词汇'))
body, key = t.split('参考答案')
kms = {}
for a, z in [('一、', '二、'), ('二、', '三、'), ('三、', '四、'), ('四、', '五、'), ('五、', '六、'),
             ('六、', '七、'), ('八、', '九、')]:
    kms[a[0]] = ksection(key.split('解析：')[0], a, z)
flat = re.sub(r'\s+', ' ', body)
secs = {}
for a, z in [('一、', '二、'), ('二、', '三、'), ('三、', '四、'), ('四、', '五、'), ('五、', '用所给词'), ('六、', '七、'), ('七、', '选词填空'), ('八、', '九、')]:
    i = flat.find(a)
    j = flat.find(z, i)
    secs[a] = flat[i:j]
for tag in '一二三四五':
    km = kms[tag]
    for n, text in sorted(qnum_split(secs[tag + '、']).items()):
        if n <= 5 and n in km:
            add_typed('词汇运用', blank(text), km[n], '', f'六上专题06-{tag}{n}')
km = kms['六']
for n, text in sorted(qnum_split(secs['六、']).items()):
    if n <= 21 and n in km:
        add_typed('词汇运用', blank(text), km[n], '', f'六上专题06-六{n}')
# 七 has (A) and (B) sub-banks
k7 = key[key.find('七、'):key.find('八、')]
b7 = flat[flat.find('七、'):flat.find('八、')]
iA, iB = k7.find('(A)'), k7.find('(B)')
jA, jB = b7.find('(A)'), b7.find('(B)')
if iA >= 0 and iB >= 0 and jA >= 0 and jB >= 0:
    kp, qp = keymap(k7[iA + 3:iB]), qnum_split(b7[jA + 3:jB])
    for n in sorted(qp):
        if n <= 8 and n in kp:
            add_typed('词汇运用', blank(qp[n]), kp[n], '', f'六上专题06-七A{n}')
    kp, qp = keymap(k7[iB + 3:]), qnum_split(b7[jB + 3:])
    for n in sorted(qp):
        if n <= 8 and n in kp:
            add_typed('词汇运用', blank(qp[n]), kp[n], '', f'六上专题06-七B{n}')
km = kms['八']
for n, text in sorted(qnum_split(secs['八、']).items()):
    if n <= 5 and n in km:
        pairs = [p.strip() for p in re.findall(r'\(([^)]+)\)', text)]
        if len(pairs) == 1 and '/' in pairs[0]:
            a, b = [p.strip() for p in pairs[0].split('/')]
            ans = km[n]
            other = b if a.lower() == ans.lower() else a
            mcq('词汇运用', blank(text), [ans, other], ans, '', f'六上专题06-八{n}')
        else:
            add_typed('词汇运用', blank(text), km[n], '', f'六上专题06-八{n}')
print('06 done, bank size', len(out))

# ================= 专题09 情景题 =================
t = strip_pages(pdf('专题09情景题'))
body = t.split('参考答案')[0]
flat = re.sub(r'\s+', ' ', body)
# 四: I-column questions with II options
opts4 = ['Yes, we can. It\'s a useful material.', 'We learn them in Labour lessons.',
         'I make a flowerpot with it.', 'Yes! There are a lot.',
         'No, we shouldn\'t. It can be reused.']
qs4 = ['Can we turn plastic into new things?', 'What do you make with the old can?',
       'Should we throw away the milk carton?', 'Are there any useful old things at home?',
       'How do you know the ways to recycle paper?']
for q, letter in zip(qs4, 'ACEDB'):
    mcq('情景对话', q, opts4, opts4['ABCDE'.index(letter)], '', '六上专题09-四')
# 六: dialogue completion
opts6 = ['We must do something to help them.', 'Did you see the film Sea of Shadows?',
         'How was your weekend?',
         'I want to make one about Yangtze finless porpoises（长江江豚）.',
         'Would you like to come to my home this weekend?']
qs6 = ['Betty: ___ —Lucy: It was fun. I stayed at home and watched a film.',
       'Lucy: ___ —Betty: No, I didn\'t. What is it about?',
       'Lucy: It\'s about animals in danger. I feel sorry for them ___',
       'Lucy: Good idea! ___ —Betty: I think we can find some information on the internet.',
       'Lucy: You\'re right. ___ We can work on the posters together.']
for q, letter in zip(qs6, 'CBADE'):
    mcq('情景对话', q, opts6, opts6['ABCDE'.index(letter)], '', '六上专题09-六')
# 十三: story matching with Chinese summaries
opts13 = ['丑小鸭最后变成了美丽的天鹅。', '狐狸吃不到葡萄，就说葡萄是酸的。',
          '孔融把大梨让给哥哥，他是个好孩子。', '《白雪公主》来自《格林童话》，讲一位美丽公主的故事。',
          '鲁班是位大工匠，发明了世界上第一把锯子。']
qs13 = ['安徒生写了《丑小鸭》。这个故事讲的是什么？', '《狐狸和葡萄》来自《伊索寓言》。这个故事讲的是什么？',
        '孔融让梨讲的是哪个故事？', '《白雪公主》讲的是什么？', '鲁班发明了什么？']
for q, letter in zip(qs13, 'ABCDE'):
    mcq('情景对话', q, opts13, opts13['ABCDE'.index(letter)], '', '六上专题09-十三')
print('09 done, bank size', len(out))

# ================= 语法专项（过去式2） =================
with pymupdf.open(next(mat.glob('语法专项练习（过去式2）*.pdf'))) as doc:
    p2 = ''.join(pg.get_text() for pg in doc)
p2 = re.sub(r'\s+', ' ', p2)
m1 = [('The principal ___ to see you earlier.', ['want', 'wanting', 'wanted'], 'wanted'),
      ('Miss Lawson ___ a bath before she went to bed.', ['take', 'took', 'takes'], 'took'),
      ('The housekeeper ___ the table just now.', ['cleared', 'clears', 'clear'], 'cleared'),
      ('A snake ___ him yesterday.', ['bites', 'bit', 'bitten'], 'bit'),
      ('My brother ___ a pair of shoes last week.', ['buy', 'buys', 'bought'], 'bought'),
      ('The villagers ___ the thief and handed him over to the police.', ['caught', 'catches', 'catch'], 'caught'),
      ('My car ___ down when I was on my way to work.', ['breaks', 'broke', 'broken'], 'broke'),
      ('Mr Dass ___ for New York late last night.', ['leave', 'leaves', 'left'], 'left'),
      ('Peter ___ up late this morning.', ['woke', 'woken', 'wakes'], 'woke'),
      ('The architect ___ the plan of the building.', ['drawn', 'drawing', 'drew'], 'drew')]
for q, opts, ans in m1:
    mcq('过去式训练', q, opts, ans, '', '六上过去式2')
f2 = [('The pirates ___ the treasure on a deserted island. (hide)', 'hid'),
      ('The boys ___ in the pool for more than an hour. (swim)', 'swam'),
      ('The rider accidentally ___ off his motorcycle. (fall)', 'fell'),
      ('The children ___ a surprise birthday party for their father. (plan)', 'planned'),
      ('I ___ a letter to my pen friend last week. (write)', 'wrote'),
      ('He was stopped by the traffic police when he ___ without fastening his seat belt. (drive)', 'drove'),
      ('Linus ___ his homework before he went to sleep. (do)', 'did'),
      ('The student looked nervous when the principal ___ to him. (speak)', 'spoke'),
      ('We ___ an old friend of ours at the restaurant. (meet)', 'met'),
      ('The captain ___ the order to his men to attack. (give)', 'gave')]
for q, a in f2:
    add_typed('过去式训练', blank(q), a, '', '六上过去式2')
f3 = [('Space exploration ___ in the 1950s. (begin)', 'began'),
      ('It ___ on 4 October 1957 when Russia launched her first satellite. (start)', 'started'),
      ('Russia ___ her first satellite on 4 October 1957. (launch)', 'launched'),
      ('The Russians and the Americans ___ people into space. (send)', 'sent'),
      ('Astronauts ___ off in their rocket for the moon on 16 July 1969. (take)', 'took'),
      ('Neil Armstrong ___ the rocket four days later. (leave)', 'left'),
      ('Neil Armstrong ___ the first man to walk on the moon. (become)', 'became'),
      ('It ___ indeed a historic occasion. (be)', 'was')]
for q, a in f3:
    add_typed('过去式训练', blank(q), a, '', '六上过去式2')
print('past2 done', len(m1) + len(f2) + len(f3))

# ================= 每日默写预告（课文默写） =================
with pymupdf.open(next(mat.glob('每日默写预告*.pdf'))) as doc:
    dict_t = ''.join(pg.get_text() for pg in doc)
blocks = re.split(r'默写预告\s*', dict_t)[1:]
has_cjk = lambda s: bool(re.search(r'[\u4e00-\u9fff]', s))
for block in blocks:
    date = block.split('\n')[0].strip()
    lines = [x.strip() for x in block.split('\n')[1:] if x.strip()]
    cn, en = {}, {}
    bare = None
    prev = None
    for line in lines:
        m = re.match(r'^(\d+)\.\s*(.*)$', line)
        if m and has_cjk(m.group(2)):
            n = int(m.group(1))
            cn[n] = m.group(2)
            prev = n
            continue
        if m and re.match(r'^[A-Za-z]', m.group(2)):
            n = int(m.group(1))
            en[n] = m.group(2)
            prev = None
            continue
        if re.match(r'^\d+\.\s*$', line):
            bare = int(line.rstrip('.').strip())
            prev = None
            continue
        if re.match(r'^[A-Za-z(]', line):
            if bare is not None:
                en[bare] = (en.get(bare, '') + ' ' + line).strip()
            elif prev is not None:
                en[prev] = (en.get(prev, '') + ' ' + line).strip()
            else:
                warnings.append(f'默写 {date} orphan EN {line}')
    for n in sorted(cn):
        if n not in en:
            warnings.append(f'默写 {date} missing EN {n}')
            continue
        zh, eng = cn[n], en[n].strip()
        if not eng:
            continue
        bare = re.sub(r'\([^)]*\)', '', eng).strip()
        alternatives={
            'want to play/act Mulan':'want to play Mulan / want to act Mulan',
            'be afraid of acting/be afraid to act':'be afraid of acting / be afraid to act',
            '(it is) time for the play':'it is time for the play / time for the play',
            'act/play well':'act well / play well',
            'at/from the top of the tree':'at the top of the tree / from the top of the tree',
            'on cloudy/windy/rainy days':'on cloudy days / on windy days / on rainy days',
            'play/act the Monkey King':'play the Monkey King / act the Monkey King',
            'be not good at acting/playing':'be not good at acting / be not good at playing / not good at acting / not good at playing',
            'begin/start to sing':'begin to sing / start to sing',
        }
        long = bare.count(' ') >= 5 or re.search(r'[.!?]', bare)
        if eng in alternatives:
            add('课文默写', ('翻译：' if long else '写单词：')+zh,alternatives[eng],[], '',f'六上默写-{date}-{n}')
            continue
        if long:
            add('课文默写', f'翻译：{zh}', eng, [], '', f'六上默写-{date}-{n}')
        else:
            variants = set(expand_phrase(eng))
            variants |= {v.replace('be ', '') for v in variants if v.startswith('be ')}
            add('课文默写', f'写单词：{zh}', ' / '.join(sorted(variants)), [], '', f'六上默写-{date}-{n}')
print('dictation done')

json.dump(out, (base / 'sixbank.json').open('w', encoding='utf8'), ensure_ascii=False, indent=0)
print('warnings:', len(warnings))
for w in warnings[:50]:
    print('WARN', w)
print('total questions:', len(out))
