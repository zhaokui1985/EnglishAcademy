"""Answer | context | two distractors | feedback. Applied after legacy ID mapping."""
import re

ROWS = """e-book|她在平板上读一本电子书。|e-mail|article|e- 表示电子的，book 指书。
office|爸爸在写字楼的办公室办公。|island|airport|留意 works 和 tenth floor，办公室以 o 开头。
fifty|每天收到十封，连续五天。|fifteen|five|先算 10 × 5，再区分 -ty 和 -teen。
from home|她现在居家办公。|at school|by bus|work from home 表示居家办公。
email|确认信息会发到你的电子邮箱。|letter|ticket|电子邮箱收到的是电子邮件。
tenth November|生日是 11 月 10 日。|twelfth November|tenth December|日期用序数词，十一月是 November。
emails|他正在电脑上写好几封电子邮件。|email|letters|好几封要用复数，注意电子邮件和纸质信的区别。
storybook top|故事书在架子最上面。|storybook bottom|dictionary top|先找故事书，再区分顶部和底部。
gate|约在校门口见。|library|garden|校门是校园的出入口。
vegetables|对方递来一些胡萝卜和青菜。|fruit|bread|胡萝卜和青菜共同属于哪一类？
top|蜗牛爬到了树的最高处。|foot|bottom|最高处与 bottom 意思相反。
crying storybook|男孩丢了故事书，正在流泪。|laughing storybook|crying pencil|第一空填正在做的动作，第二空填丢失的物品。
twenty-fourth November|生日是 11 月 24 日。|twenty-first November|twenty-fourth October|24 的序数词只变化个位，注意月份。
turn off lights|出门前把所有的灯都关掉。|turn on lights|turn off taps|关掉用 turn off，多盏灯要用复数。
vegetables|多吃青菜和胡萝卜。|sweets|sausages|想一想应该多吃哪类植物性食物。
sort|先把垃圾分类。|sell|save|按类别分开是 sort，let's 后用原形。
hat|看我头上戴的新帽子。|hand|house|找一个戴在头上的物品。
clever|他很聪明，数学很好。|cold|careless|找一个形容头脑灵活的词。
truck|用货车把菜运到市场。|train|taxi|这里要选专门运货的卡车。
buttons|用衣服上的纽扣做玩具的眼睛。|beans|boxes|想一想衬衫上用来扣紧衣服的东西。
photo|这是用相机拍下的。|painting|story|相机拍出来的是照片。
candles|要买能插在生日蛋糕上点燃的东西。|balloons|plates|过生日许完愿会吹灭什么？
the twelfth March|中国植树节是 3 月 12 日。|the twentieth March|the twelfth May|十二的序数词是 twelfth，三月是 March。
kids|对方说有一儿一女。|keys|kites|找 children 的口语近义词。
love|他们热爱中国文化。|luck|life|their 后面要用名词，love for 表示对……的热爱。
tried||tries|try|just now 表示刚才，try 变过去式时把 y 改成 i 再加 ed。
forgot||forgets|forget|后面的 remembered 表明故事发生在过去。
began||begin|begun|ago 表示过去，begin 的一般过去式中间用 a。
saw||see|seen|yesterday 提示一般过去时，see 的过去式是不规则变化。
enjoyed||enjoy|enjoys|the day before yesterday 指前天，动词后加 ed。
drew||draw|drawn|last birthday 指上一次生日，draw 的过去式是 drew。
brings||bring|bringing|often 表示经常，主语是一个人，动词用第三人称单数。
spent||spend|spends|yesterday evening 是昨天晚上，spend 的过去式以 t 结尾。
smartphones||smartphone|smartphone's|two 后面要接可数名词复数。
candles||candle|candle's|ten 后面用复数，直接加 s。
birthday|礼物是为了庆祝生日。|birth|born|birth 加 day 组成生日，生日礼物是 birthday present。
cleaning||clean|cleans|do some 后接动名词，表示做些清洁工作。
sitting|使用动名词形式。|sit|sits|like 后可以接动名词，sit 要双写 t 再加 ing；to sit 也合语法。
bins||bin|bin's|不同类别放在不同的桶里，这里要用复数。
jogging||jog|joging|go 后接运动的 ing 形式，jog 要双写 g。
will make|用 will 表示将来。|made|will makes|tomorrow 表示将来，will 后接动词原形。
did||do|does|two weeks ago 指两周前，do 要变成过去式。
pays||pay|paying|often 表示习惯，单个人名作主语，pay 直接加 s。
clean||cleans|cleaning|情态动词 can 后接动词原形。
get swimming||gets swimming|get swim|主语 I 用 get，介词 after 后接动名词，swim 双写 m。
walked|描述爷爷过去的习惯，用一般过去时。|walks|walking|规则动词 walk 的过去式加 ed。
Forty years ago|四十年前。|Four years ago|In forty years|40 是 forty，时间段后加 ago 表示以前。
shopping online|在网上购物。|shopping locally|going jogging|online 指在网上，like 后可接动名词。
in the office|办公室里一个人也没有。|at the gate|on the bus|找表示在办公室里的短语。
wrote letters to|古人通过书信联系。|sent emails to|write letters to|看问句中的 did，写信用 write 的过去式。
online meeting|周五全班将通过视频开会。|art lesson|English test|online 表示在线，meeting 表示会议。
at an early age|他很小就离家工作了。|at noon|at the age of sixty|early 表示早，age 表示年龄。
made friends with|童话里，纸盒昨天和塑料瓶交了朋友。|makes friends with|said goodbye to|交朋友用 make friends with，yesterday 提示过去时。
visit interesting places|旅行时游览有趣的地方。|visits interesting places|stay at home|and 连接两个并列动作，visit 和 go 形式一致。
read|说的是三十年前读纸质书。|reads|reading|read 的过去式拼写不变，读音和 red 相同。
to make||making|made|use something to do 表示用某物去做某事。
is cleaning the house|妈妈现在正在打扫房子。|cleaned the house|is cooking dinner|now 提示正在做，单数主语用 is 加动词 ing。
to recycle things|海报号召同学回收物品。|recycle things|to waste paper|tell someone to do 表示告诉某人做某事。
plans|讨论各自的儿童节计划。|plants|plates|plan 表示计划，注意区分 plan 和 plant。
countries|世界上有许多美丽的国家。|country|country's|many 后接复数，country 去 y 加 ies。
pictures|看看我们教室的这些图片。|picture|picture's|下句的 They 指代多张图片。
to keep||keep|kept|用不定式表示目的：为了保持地球清洁。
cloth|我们可以用布袋。|clothes|clothing|布料是 cloth，衣服是 clothes。
lights|我打坏了两盏灯。|light|light's|two 后接复数，表示两盏灯。"""


def adapt(bank):
    items = [x for x in bank if x['t'] == '词汇运用']
    rows = ROWS.splitlines()
    assert len(items) == len(rows) == 64
    for x, row in zip(items, rows):
        answer, context, b, c, hint = row.strip().split('|')
        assert answer in x['a'].split(' / '), x
        x['oldOpts'] = x['o']
        x.update(a=answer, o=[answer, b, c], h=hint, context=context)
        x['q'] = x['q'].replace(' 选词填空', '').replace('I___', 'I ___').replace('meat.You', 'meat. You')
        x['q'] = re.sub(r'\b[a-z]___', '___', x['q'])
        if answer == 'shopping online':
            x['q'] = 'Young people like ___ rather than shopping in the supermarket.'
        if answer == 'walked':
            x['q'] = 'My grandpa ___ (walk) to work every day last year.'
        if answer == 'get swimming':
            x['q'] = 'I always ___ tired after ___.'
        assert len(set(x['o'])) == 3
