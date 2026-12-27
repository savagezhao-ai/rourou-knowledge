#!/usr/bin/env python3
"""261227《微生物怎么分类？按大小凑一起，还是按亲缘分家》生成脚本。"""
import pathlib

TPL = pathlib.Path.home() / ".workbuddy/skills/rourou-publisher/assets/article-template.html"
OUT = pathlib.Path(__file__).parent / "index.html"

TITLE = "微生物怎么分类？按大小凑一起，还是按亲缘分家"
SUBTITLE = "2009 年，瓜德罗普岛的红树林里，一根 2 厘米长的白丝被带回实验室。五年后，测序结果揭开了它的身份。"

CH1 = """<h2>第一章 · 一根 2 厘米长的白丝，让分类表出了难题</h2>
<p>2009 年，海洋生物学家奥利维耶·格罗斯在瓜德罗普岛的红树林里，看见一种白色细丝。奇怪的是，它们挂在腐烂树叶上，长约 1 厘米，最长能到 2 厘米。</p>
<p>换算一下，差不多有一枚一元硬币那么宽。肉眼就能看见，根本不用显微镜。</p>
<p>他花了 5 年才弄清它是什么。2022 年，《科学》杂志刊出论文：它属于细菌。细菌就是一类没有细胞核的单细胞生物。</p>
<p>麻烦就出在这里。教科书说，细菌得用显微镜才看得见。所以这根白丝让分类学家为难。</p>
<p>这篇要讲清两件事。一是「微生物」本来就不是按亲戚分的。二是真按亲缘分，科学家用的是一把分子尺子。</p>
<div class="fun-fact"><div class="fun-fact-title">一根白丝里有多少份基因？</div>华丽硫珠菌不是一串细胞。整根 2 厘米长的细丝，只是一个细胞。研究者在里面数出超过 50 万个基因组拷贝，是普通细菌的几千倍。</div>"""

CH2 = """<h2>第二章 · 「微生物」只是按大小凑在一起</h2>
<p>回到「微生物」这个名字，它是怎么凑起来的？1676 年，列文虎克用自制磨片看雨水，给英国皇家学会写信。他看见水里有许多会动的小东西，称它们为「小动物」。</p>
<p>后来显微镜越来越好。人们在一滴水里找到杆菌、酵母菌、草履虫，还有很小的藻类。因为它们个头都小，就一起被叫作微生物。</p>
<p>好比把全班同学按身高编成一组。个子相近，不等于他们是一家人。真实情况是，亲缘要看祖先和后代怎么一路传下来。</p>
<p>草履虫和酵母菌都算微生物。可它们分家的时间，比人和松树分家还早。所以用大小来分亲缘，科学家早就不采用了。</p>
<p>更麻烦的是，个头这条线自己也会断。那根 2 厘米的白丝明明是细菌，一碰上「肉眼看不见」这条界，旧标准就失效了。</p>
<div class="fun-fact pink"><div class="fun-fact-title">列文虎克磨了多少片？</div>他一生磨出 500 多块小镜片，放大约 200 到 300 倍。当时没有工厂能造这种镜头，全靠手工。</div>"""

CH3 = """<h2>第三章 · 一把分子尺子，把生命量成三个域</h2>
<p>接着要问的是：不按个头，按什么分？先说这把尺子。1977 年，卡尔·Woese 和乔治·福克斯选了 16S rRNA。</p>
<p>这把尺子好比一本每个细胞都抄过的家谱。真实情况是，它是核糖体的一部分，约 1500 个碱基长。所有细胞生物都有它，变化又慢，正好拿来比对。</p>
<p>把不同生物的 16S rRNA 排在一起，他们发现一件怪事。产甲烷的那些「古细菌」，和普通细菌差得很远。</p>
<p>1990 年，Woese 正式把有细胞的生命分成三个域。域，就是比「界」更大的分类层级。</p>
<p>于是问题变成：这三个域各住着谁？</p>
<p>第一种是细菌域。这类细胞没有核膜，遗传物质直接漂在细胞里。大肠杆菌属于这一域，身长约 2 微米。微米就是百万分之一米，相当于 500 个排成一行才够 1 毫米。</p>
<p>第二种是古菌域。它们也没有核膜，看上去像细菌。可细胞膜和细胞里的机器更像真核生物。产甲烷菌属于这一域，有的能在 100 ℃ 以上的热泉里活。</p>
<p>第三种是真核域。它们的遗传物质装进细胞核，细胞里还分出专门干活的隔间。酵母菌、草履虫、蘑菇都在这一域，人和松树也在。</p>
<p>三个域排在一条树上，酵母菌挨着人，离大肠杆菌反倒更远。可见「都是小东西」不决定亲缘。决定亲缘的是谁和谁共享更近的祖先。</p>
<div class="fun-fact green"><div class="fun-fact-title">古菌为什么叫「古」？</div>最初研究者以为，古菌只住在滚烫、缺氧的极端环境，像地球早期的老住户。后来在普通土壤和海水里也大量找到它们。名字留了下来，「古老」这个推测却没成立。</div>"""

CH4 = """<h2>第四章 · 真核域里的两支，还有一个进不了表</h2>
<p>显微镜下常见的微生物，大半落在真核域。其中一支是真菌。</p>
<p>酵母菌、青霉都属真菌，细胞壁含几丁质，靠吸收现成的养分过日子。研究者已描述约 15 万种真菌，估计总数还要多得多。</p>
<p>另一支叫原生生物。草履虫、变形虫都在这一支。它们有细胞核，却既不是动物，也不是植物，更不是真菌。</p>
<p>这个「剩下的那一类」的说法，本来就是为了方便。两支吃饭的方式也不一样。</p>
<p>真菌把消化酶排到体外，把食物化开再吸进去。消化酶就是帮着拆解食物的大分子。草履虫则靠纤毛摆动，把食物卷进细胞里。</p>
<p>还有一类常被一起提起，却进不了三域：病毒。病毒没有细胞，只有蛋白质外壳和一段遗传物质。蛋白质就是构成外壳和身体的那类分子。</p>
<p>病毒的直径多在 20 到 300 纳米，相当于把细菌再缩小几十到上百倍。纳米就是十亿分之一米。</p>
<p>病毒自己不能繁殖。它得钻进活细胞，借用里面的机器造出后代。</p>
<p>三域分类的前提是，对象得有细胞。所以病毒不在树上。病毒算不算生命，学界至今没有共识。</p>
<div class="fun-fact orange"><div class="fun-fact-title">一滴海水里有多少病毒？</div>研究者估计，每毫升海水里可能有上千万个病毒颗粒，大约是细菌数量的 10 倍。它们大多感染微生物，悄悄改写着海里的物质循环。</div>"""

CH5 = """<h2>第五章 · 这张表还差得很远</h2>
<p>三域系统听着齐整，可摆在实验室里，能养活的微生物少得可怜。研究者估计，超过 99% 的微生物物种还没被培养出来。这个比例只是估算，不同环境差别不小。</p>
<p>没法养，就难在显微镜下看形态，更没法给它起名字。于是近二十年兴起的宏基因组测序绕开了这一步。它直接从海水或土里提 DNA，一段段读出来，再拼回接近完整的基因组。</p>
<p>读出来的序列里，大量分支和已知生物对不上。研究者把这些叫「微生物暗物质」。真实情况是，它们只是还没被培养、还没归类的类群。</p>
<p>把大小当分类标准，遇到华丽硫珠菌就不成立。它的 DNA 被膜囊包着，这件事过去只见于真核生物。</p>
<p>它为什么能长到 2 厘米，这些膜囊到底怎么帮上忙，目前还没完全弄清。往后要补的，是直接从环境基因组给未知类群定位，以及弄清病毒在生命史上站在哪一侧。想顺着看，可以查细菌基因组数据库 GTDB 怎么给未培养类群排位。</p>
<div class="fun-fact"><div class="fun-fact-title">99% 是怎么估出来的？</div>把环境里直接数出的细胞数，和实验室里能养出的种类对照，再用基因序列聚类推算。三条路子得到的数不完全一样，所以只能说「超过」。</div>"""

ALT1 = "瓜德罗普岛红树林的腐烂落叶上，一根白色细丝状细菌与一枚硬币并列，肉眼可见"
CAP1 = "2022 年发表的华丽硫珠菌，最长 2 厘米，刷新了人们对细菌大小的认知"
ALT2 = "显微镜视野里的一滴水，杆菌、酵母菌与草履虫挤在一起，体型相仿"
CAP2 = "个头相近不代表亲缘相近，微生物只是按大小归在一起"
ALT3 = "生命树分成细菌域、古菌域、真核域三大分枝，真核枝上标出酵母菌与人"
CAP3 = "16S rRNA 这把分子尺子，把有细胞的生命量成三个域"
ALT4 = "一个病毒颗粒贴近细胞并把遗传物质注入，细胞外还有几个病毒悬浮"
CAP4 = "病毒没有细胞，借活细胞繁殖，因此进不了三域生命树"
ALT5 = "土壤与海水中的微生物暗物质，点状发光的不知名形态散布在暗处"
CAP5 = "超过 99% 的微生物尚未被培养，分类表还有大片空白"

CHART = """        <div style="margin:35px 0 10px;padding:22px 20px 16px;background:#fdfdf8;border:2px solid #e6e8e0;border-radius:22px;">
            <div style="text-align:center;font-size:24px;font-weight:bold;color:#2d3436;margin-bottom:6px;">一张图看懂：微生物到底怎么分类</div>
            <div style="text-align:center;font-size:15px;color:#636e72;margin-bottom:14px;">虚线小框里是按大小凑的「微生物」，实色块是按亲缘分出的三个域</div>
            <div style="overflow-x:auto;">
            <svg viewBox="0 0 720 690" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;min-width:560px;height:auto;font-family:'Microsoft YaHei','PingFang SC',sans-serif;" role="img" aria-label="微生物分类关系图：微生物按大小横跨细菌域、古菌域和真核域，病毒在三域生命树之外">
                <rect x="0" y="0" width="720" height="690" fill="#fdfdf8"/>

                <!-- 顶部：「微生物」是按大小凑的标签，横跨三域 -->
                <rect x="24" y="80" width="672" height="48" rx="14" fill="#e8faf7" stroke="#00a896" stroke-width="2.5" stroke-dasharray="8 6"/>
                <text x="360" y="110" text-anchor="middle" font-size="19" font-weight="bold" fill="#007f73">「微生物」＝肉眼看不见的小东西，不是一类亲戚</text>
                <g stroke="#00a896" stroke-width="2" stroke-dasharray="5 5" fill="none">
                    <path d="M130 128 V152"/><path d="M360 128 V152"/><path d="M590 128 V152"/>
                </g>
                <g fill="#00a896">
                    <polygon points="125,150 135,150 130,158"/><polygon points="355,150 365,150 360,158"/><polygon points="585,150 595,150 590,158"/>
                </g>

                <!-- 第一列：细菌域 -->
                <rect x="24" y="160" width="212" height="310" rx="16" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                <path d="M40 160 H220 Q236 160 236 176 V204 H24 V176 Q24 160 40 160 Z" fill="#00a896"/>
                <text x="130" y="190" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">细菌域</text>
                <text x="130" y="230" text-anchor="middle" font-size="15" fill="#2d3436">没有细胞核</text>
                <line x1="42" y1="244" x2="218" y2="244" stroke="#bfe8dc" stroke-width="1.5"/>
                <rect x="40" y="258" width="180" height="44" rx="10" fill="#ffffff" stroke="#00a896" stroke-width="2" stroke-dasharray="5 4"/>
                <text x="130" y="286" text-anchor="middle" font-size="18" font-weight="bold" fill="#2d3436">大肠杆菌</text>
                <rect x="40" y="314" width="180" height="86" rx="10" fill="#fff4e6" stroke="#e67e22" stroke-width="2"/>
                <text x="130" y="340" text-anchor="middle" font-size="18" font-weight="bold" fill="#c65d0e">华丽硫珠菌</text>
                <text x="130" y="366" text-anchor="middle" font-size="14" fill="#8a4b08">最长 2 厘米，肉眼可见</text>
                <text x="130" y="388" text-anchor="middle" font-size="14" fill="#c65d0e">个头这条线的例外</text>
                <text x="130" y="430" text-anchor="middle" font-size="14" fill="#636e72">多数要借助显微镜</text>
                <text x="130" y="450" text-anchor="middle" font-size="14" fill="#636e72">才看得见</text>

                <!-- 第二列：古菌域 -->
                <rect x="254" y="160" width="212" height="310" rx="16" fill="#fff5e6" stroke="#f0932b" stroke-width="2"/>
                <path d="M270 160 H450 Q466 160 466 176 V204 H254 V176 Q254 160 270 160 Z" fill="#f0932b"/>
                <text x="360" y="190" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">古菌域</text>
                <text x="360" y="230" text-anchor="middle" font-size="15" fill="#2d3436">没有细胞核，</text>
                <text x="360" y="252" text-anchor="middle" font-size="15" fill="#2d3436">细胞里的机器却更像真核</text>
                <line x1="272" y1="266" x2="448" y2="266" stroke="#f5d9b0" stroke-width="1.5"/>
                <rect x="270" y="280" width="180" height="44" rx="10" fill="#ffffff" stroke="#00a896" stroke-width="2" stroke-dasharray="5 4"/>
                <text x="360" y="308" text-anchor="middle" font-size="18" font-weight="bold" fill="#2d3436">产甲烷菌</text>
                <text x="360" y="352" text-anchor="middle" font-size="14" fill="#636e72">热泉里能活，</text>
                <text x="360" y="374" text-anchor="middle" font-size="14" fill="#636e72">普通土壤和海水里也有</text>
                <text x="360" y="430" text-anchor="middle" font-size="14" fill="#8a6d3b">看着像细菌，</text>
                <text x="360" y="450" text-anchor="middle" font-size="14" fill="#8a6d3b">内部却不一样</text>

                <!-- 第三列：真核域 -->
                <rect x="484" y="160" width="212" height="310" rx="16" fill="#f3edff" stroke="#8e6bd6" stroke-width="2"/>
                <path d="M500 160 H680 Q696 160 696 176 V204 H484 V176 Q484 160 500 160 Z" fill="#8e6bd6"/>
                <text x="590" y="190" text-anchor="middle" font-size="22" font-weight="bold" fill="#ffffff">真核域</text>
                <text x="590" y="230" text-anchor="middle" font-size="15" fill="#2d3436">有细胞核和专门隔间</text>
                <line x1="502" y1="244" x2="678" y2="244" stroke="#d9cdf5" stroke-width="1.5"/>
                <rect x="500" y="258" width="180" height="70" rx="10" fill="#ffffff" stroke="#00a896" stroke-width="2" stroke-dasharray="5 4"/>
                <text x="590" y="283" text-anchor="middle" font-size="17" font-weight="bold" fill="#2d3436">真菌</text>
                <text x="590" y="310" text-anchor="middle" font-size="15" fill="#636e72">酵母菌、青霉</text>
                <rect x="500" y="338" width="180" height="70" rx="10" fill="#ffffff" stroke="#00a896" stroke-width="2" stroke-dasharray="5 4"/>
                <text x="590" y="363" text-anchor="middle" font-size="17" font-weight="bold" fill="#2d3436">原生生物</text>
                <text x="590" y="390" text-anchor="middle" font-size="15" fill="#636e72">草履虫、变形虫</text>
                <text x="590" y="430" text-anchor="middle" font-size="14" fill="#636e72">动物、植物也在这一域</text>
                <text x="590" y="450" text-anchor="middle" font-size="14" fill="#636e72">例如人、松树</text>

                <!-- 三域的划分依据 -->
                <rect x="24" y="490" width="672" height="48" rx="14" fill="#fff9d6" stroke="#f1c40f" stroke-width="2"/>
                <text x="360" y="520" text-anchor="middle" font-size="18" font-weight="bold" fill="#7d6608">三域按 16S rRNA 比对划出：比的是亲缘，不是个头</text>

                <!-- 树外的病毒 -->
                <rect x="24" y="558" width="672" height="88" rx="16" fill="#eef2f7" stroke="#718093" stroke-width="2" stroke-dasharray="8 5"/>
                <text x="360" y="590" text-anchor="middle" font-size="20" font-weight="bold" fill="#2f3640">病毒 · 在三域生命树之外</text>
                <text x="360" y="620" text-anchor="middle" font-size="15" fill="#57606f">没有细胞，只能借活细胞繁殖；算不算生命，学界还没有共识</text>

                <text x="360" y="676" text-anchor="middle" font-size="14" fill="#636e72">青绿虚线小框＝通常说的微生物　　橙色框＝超出「看不见」这条线的例子</text>
            </svg>
            </div>
            <div style="text-align:center;font-size:15px;color:#636e72;margin-top:12px;line-height:1.7;">读图顺序：先看「微生物」横跨了哪几块，再看三域各住着谁，最后看病毒为什么站在树外。</div>
        </div>"""

QUIZ = """        <div class="quiz-section" data-quiz="2">
            <div class="quiz-title">🎯 互动小测试</div>

            <div class="quiz-question" data-answer="B">
                <p class="q-stem">为什么生物学家说「微生物」不是一个按亲缘划分的类别？</p>
                <ul class="q-opts">
                    <li data-k="A">因为所有微生物都没有细胞核</li>
                    <li data-k="B">按个头归并，成员亲缘差很远</li>
                    <li data-k="C">因为微生物的体积总比病毒大</li>
                    <li data-k="D">因为微生物都只住在土壤和水里</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>B</b>　解析：细菌、酵母菌、草履虫只是都小，祖先相隔很远。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="D">
                <p class="q-stem">1977 年，Woese 凭什么发现古菌和细菌不是同一支？</p>
                <ul class="q-opts">
                    <li data-k="A">比较细胞直径的具体数值</li>
                    <li data-k="B">比较细胞壁所含色素的种类与颜色</li>
                    <li data-k="C">比较能否靠鞭毛自行游动</li>
                    <li data-k="D">比对 16S rRNA 序列</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>D</b>　解析：这段核糖体 RNA 变化慢，适合用来比较亲缘远近。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="A">
                <p class="q-stem">把酵母菌跟人比、再跟大肠杆菌比，哪一对亲缘更近？</p>
                <ul class="q-opts">
                    <li data-k="A">同属真核域，和人的亲缘明显更近</li>
                    <li data-k="B">同是单细胞，和大肠杆菌更近</li>
                    <li data-k="C">都能发酵，三个域一样近</li>
                    <li data-k="D">分属三个域，谈不上谁更近</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>A</b>　解析：酵母菌和人都属真核域，大肠杆菌属细菌域。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="C">
                <p class="q-stem">病毒为什么没有被放进三域生命树里？</p>
                <ul class="q-opts">
                    <li data-k="A">因为病毒比细菌还要小很多</li>
                    <li data-k="B">因为病毒只能在海水里找到</li>
                    <li data-k="C">没有细胞，要借活细胞繁殖</li>
                    <li data-k="D">病毒的遗传物质都不是 DNA</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>C</b>　解析：三域只分有细胞的生命，病毒没有细胞结构。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="B">
                <p class="q-stem">华丽硫珠菌最有力地推翻了哪一条旧认识？</p>
                <ul class="q-opts">
                    <li data-k="A">细菌都需要氧气才能存活</li>
                    <li data-k="B">细菌一定小到肉眼看不见</li>
                    <li data-k="C">细菌不能生活在海水里</li>
                    <li data-k="D">细菌都没有遗传物质</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>B</b>　解析：它最长可达 2 厘米，不用显微镜就能看见。</p>
                </details>
            </div>
        </div>"""

repl = {
    "{{TITLE}}": TITLE, "{{SUBTITLE}}": SUBTITLE,
    "{{CH1}}": CH1, "{{CH2}}": CH2, "{{CH3}}": CH3, "{{CH4}}": CH4, "{{CH5}}": CH5,
    "{{ALT1}}": ALT1, "{{ALT2}}": ALT2, "{{ALT3}}": ALT3, "{{ALT4}}": ALT4, "{{ALT5}}": ALT5,
    "{{CAP1}}": CAP1, "{{CAP2}}": CAP2, "{{CAP3}}": CAP3, "{{CAP4}}": CAP4, "{{CAP5}}": CAP5,
}
html = TPL.read_text(encoding="utf-8")
for k, v in repl.items():
    html = html.replace(k, v)
html = html.replace('        <!-- ⬇⬇ 互动小测试', CHART + '\n' + QUIZ + '\n        <!-- ⬇⬇ 互动小测试', 1)
OUT.write_text(html, encoding="utf-8")
print("written", OUT, len(html))
