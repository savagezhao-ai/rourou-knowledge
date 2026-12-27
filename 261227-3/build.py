#!/usr/bin/env python3
"""261227-3《石油能人工造出来吗？算算成本、产量和环境账》生成脚本。"""
import pathlib

TPL = pathlib.Path.home() / ".workbuddy/skills/rourou-publisher/assets/article-template.html"
OUT = pathlib.Path(__file__).parent / "index.html"

TITLE = "石油能人工造出来吗？算算成本、产量和环境账"
SUBTITLE = "煤、天然气、二氧化碳加绿氢都能造出液体燃料。把成本、产量、环境三笔账摊开，看人造油为什么还不是地下石油的对手。"

CH1 = """<h2>第一章 · 加油站里的油，其实也能在工厂里造</h2>
<p>1955 年 8 月，南非一家工厂从煤里炼出了第一滴合成油。此后五十年，这家公司用约 8 亿吨煤，造出近 15 亿桶液体燃料。石油行业用「桶」计量。一桶约 159 升，相当于七到八桶 20 升的家用饮用水。</p>
<p>听着像新闻，其实这门手艺已经满一百岁。1923 年，两位德国化学家发明了费托合成，一种把气体变成汽柴油的化学反应。它要用到催化剂，也就是帮反应跑得更快、自己不被消耗的物质。反应原料是一氧化碳和氢气。一氧化碳由一个碳原子和一个氧原子组成，缺氧燃烧时会产生。</p>
<p>所以问题不是「石油能不能人工造」。答案是能，而且早就建成了大工厂。</p>
<p>真正难的是另外三笔账：成本账算钱，产量账算量，环境账算从原料到燃烧的全过程排放。</p>
<p>成本账、产量账和环境账互相拉扯。这正是人造油至今没取代地下石油的原因。</p>
<div class="fun-fact"><div class="fun-fact-title">「人造油」和地下的油一样吗？</div>主要成分都是碳和氢接成的长链分子，所以能直接进现有的发动机和油库。差别在原料和代价：地下石油是几亿年自然攒出来的，人造油要花设备、电、水和氢气现造。</div>"""

CH2 = """<h2>第二章 · 三条路子，都在给碳和氢重新排队</h2>
<p>石油的本质，是碳和氢手拉手排成的长链分子。人工造油要做的，就是把别的原料拆开，再让碳和氢重新接成类似的链。</p>
<p>按最初投入的碳和氢来自哪里，已经工业化的路线主要分三条。</p>
<p>第一条路是煤制油。煤里碳多氢少，得补氢。直接液化是把煤磨成浆，高温高压下直接加氢出油。间接液化先把煤做成合成气，也就是一氧化碳和氢气的混合气体，再用费托合成接成长链。</p>
<p>第二条路是天然气制油。天然气的主要成分是甲烷，氢比煤多。先变成合成气再走费托合成，出的油含硫极少。卡塔尔的珍珠气制油厂日产约 14 万桶，是世界最大的同类装置。</p>
<p>第三条路是电制油。先用风电、光伏等可再生电力电解水做出绿氢，也就是用绿电把水拆出的氢气；再抓来二氧化碳，让氢和碳在催化剂上合成液体。</p>
<p>三条路做出来的液体，分子和地下石油炼出的汽柴油差不多。老发动机和油库都能直接用。</p>
<p>差别不在「造不造得出」，而在原料账、能量账和水账差得很远。</p>
<div class="fun-fact green"><div class="fun-fact-title">为什么煤要「补氢」？</div>烧一吨煤得到的液体油，比同样重量的天然气少。因为煤的碳原子多、氢原子少，要凑成汽油柴油那样的长链，就得额外把氢加进去，这一步既花钱也耗能。</div>"""

CH3 = """<h2>第三章 · 成本账：油价到多少，工厂才不亏本</h2>
<p>煤制油和天然气制油的成本，主要看原料有多便宜，以及国际油价有多高。行业里把「卖油收入刚好抵掉造油成本、不赚也不赔」的油价，叫盈亏平衡油价。</p>
<p>不同机构的测算并不一样。中国煤制油的盈亏平衡油价大致落在每桶 55 至 75 美元之间。直接液化约 63 美元，间接液化约 69 美元，煤价低的地区还能再往下压。</p>
<p>税费也是个大变量。成品油税负重的时候，盈亏点会明显抬高。所以有调研给到每桶 110 至 130 美元，学界对税费口径仍有争议。</p>
<p>建厂钱更吓人。内蒙古伊泰伊犁一套年产 100 万吨的装置，总投资约 210 亿元。折算下来，每吨年产能要投一万多元。</p>
<p>天然气制油靠的是便宜的伴生气，也就是采油时一同冒出的天然气。卡塔尔那座大厂当年估算，油价超过每桶 40 美元就能划算。可建厂花了约 180 亿美元以上。</p>
<p>电制油目前最贵。牛津能源研究所做过模型测算。用可再生电力做的合成航油，成本约为常规路线三到四倍。氢气一项就占去一半以上。</p>
<p>所以成本账没有一句标准答案。它随煤价、气价、电价、油价和碳价一起浮动。</p>
<div class="fun-fact pink"><div class="fun-fact-title">为什么油价一跌，煤制油就难受？</div>工厂的煤价和设备折旧是提前定下的，卖出去的油却跟着国际油价走。油价高时价差大，工厂赚钱；油价跌破成本线，同样一套装置就得减产或亏本运行。</div>"""

CH4 = """<h2>第四章 · 产量账：造出来的油，在全球盘子里有多小</h2>
<p>国际能源署估算，2026 年全球每天要消耗约 1.045 亿桶石油。把这个数当分母，人造油的份量就清楚了。</p>
<p>中国是目前全球最大的煤制油国家。2025 年建成产能约 931 万吨一年。全年产量约 746 万至 941 万吨，不同统计口径略有出入。</p>
<p>把 1000 万吨一年换算成每天，约 20 万桶。放到 1.045 亿桶的日需求里，只占约 0.2%。</p>
<p>全球所有费托合成装置加在一起，总量大约 50 多万桶一天。南非约 16 万桶一天，卡塔尔约 17 万桶一天，其余在中国和尼日利亚。这仍不到全球石油消费的百分之一。</p>
<p>电制油的规模更小。2025 年 6 月投产的欧洲首座商业电制油厂，年产只有 2500 吨。换算下来，相当于一天几十桶。</p>
<p>中国「十五五」规划把煤制油产能天花板定在约 1000 万吨一年。定位也从「石油补充」改成了「战略储备」。</p>
<p>把产能天花板定在约 1000 万吨一年，说透了产量账。人造油不是来替代地下石油的，而是极端情况下保证供应的底牌。</p>
<div class="fun-fact orange"><div class="fun-fact-title">0.2% 有多小？</div>假如全世界每天加满约 1 亿辆车的油箱，煤制油能顾上的大约只有其中两百辆。它能在断供时顶一小块关键用量，却撑不起整个世界的交通燃料。</div>"""

CH5 = """<h2>第五章 · 环境账：尾气干净，不等于总账干净</h2>
<p>看环保最容易看错一步：只盯着排气管。煤制柴油含硫极少，烧起来确实比普通柴油干净；可把挖煤、气化、合成、运输和燃烧全算进去，账就变了。</p>
<p>研究者把这种「从原料到烧完」的全过程叫生命周期。按生命周期算，煤制油每造 1 吨油要排约 6 至 10 吨二氧化碳。普通炼油约 3 吨上下，高出两三倍。</p>
<p>耗水差得更远。一项生命周期研究测出，煤制油每吨油约耗水 13 吨，相当于普通炼油的十倍。常规炼油约 1.2 吨。宁夏、内蒙古的煤制油项目，因此把「以水定产」写成硬门槛。</p>
<p>把工厂排出的二氧化碳抓起来、压进地下岩层存住，这叫碳捕集与封存。耦合这套设备后，排放可降约四到五成。但设备贵、耗能高，还得有合适的封存地层。</p>
<p>电制油若真用绿电和工业废气里的二氧化碳，生命周期排放能降八成以上。代价是前面算过的三到四倍成本和极小产量。如果电来自燃煤电厂，这点减排优势就会被抵消。</p>
<p>秸秆等生物质也能造油。论文测算它的生命周期碳排可降九成以上。但耗水和废水会上升，成本也不便宜，至今没有大规模商业化。</p>
<p>所以环境账没有完美答案，只有取舍：便宜的路线高碳耗水，干净的路线又贵又小。</p>
<p>还没解决的是两件事。碳能不能长期稳妥地封在地下，学界还没有共识。绿电和绿氢什么时候能便宜到让电制油扩大规模，也还不确定。</p>
<div class="fun-fact"><div class="fun-fact-title">一句话记住三笔账</div>煤制油：相对便宜、能上量、但碳和水都费得厉害。天然气制油：油更干净、碳排低些、受气价和气源限制。电制油：最干净、最贵、目前最小。</div>"""

ALT1 = "南非煤制油工厂的精炼塔与储油罐，煤堆与管道交错，展示从煤到液体燃料的工业化场景"
CAP1 = "人造油不是实验室里的想法：南非从 1955 年起就靠煤大规模造油，累计已接近 15 亿桶"
ALT2 = "一条从煤、天然气、绿电加二氧化碳分别通向同一种液体燃料的干净流程插画"
CAP2 = "三条工业化路线都在重新排列碳和氢，得到的液体与地下石油炼出的汽柴油相近"
ALT3 = "油价与人造油成本线交错的示意图，旁边是大型化工厂与输油管道"
CAP3 = "煤制油价差随国际油价起伏，建厂投资巨大，成本账没有固定答案"
ALT4 = "一艘巨大油轮与旁边一只小小的合成油储罐并列，背景是绵延的油田"
CAP4 = "全球每天约 1.045 亿桶石油需求，中国煤制油折算约 20 万桶一天，只占约 0.2%"
ALT5 = "左半是清澈的蓝色水流与白色氢气管道，右半是深灰色煤烟囱与二氧化碳管线，形成对比"
CAP5 = "环境账要算全过程：煤制油尾气含硫少，但碳排和耗水都高于常规炼油"

CHART = """<div class="chart-box" style="margin:26px 0;padding:18px 14px;background:#fffdf5;border:2px solid #f0d98c;border-radius:18px;overflow-x:auto;">
<div style="font-size:21px;font-weight:bold;color:#2d3436;text-align:center;margin-bottom:12px;">一张图看懂：人造石油的三笔账</div>
<svg viewBox="0 0 720 950" xmlns="http://www.w3.org/2000/svg" style="width:100%;min-width:620px;display:block;font-family:'Microsoft YaHei','PingFang SC',sans-serif;">
  <rect x="0" y="0" width="720" height="950" fill="#fffdf5"/>

  <!-- 读图顺序与图例：全部前置，先约定后使用 -->
  <text x="24" y="36" font-size="16" font-weight="bold" fill="#2d3436">怎么读这张图：先看四条符号约定，再看左侧三条路线，然后看右侧三笔账，最后看底部总结</text>
  <text x="24" y="66" font-size="15" fill="#007f73">青绿实色框＝已经工业化、在合适油价或气价下能赚钱的路线（煤制油、天然气制油）</text>
  <text x="24" y="92" font-size="15" fill="#c65d0e">橙色虚线框＝已经能造油、但规模很小的路线（电制油）</text>
  <text x="24" y="118" font-size="15" fill="#636e72">灰色虚线框＝还没跨过的约束（地下封存二氧化碳、清洁电力成本）</text>
  <text x="24" y="144" font-size="15" fill="#7d6608">黄色框＝成本、产量、环境三笔账的对账数字与结论</text>
  <text x="24" y="170" font-size="14" fill="#57606f">文字里的 → ＝原料变成液体的加工顺序，不表示路线优劣排名</text>
  <line x1="24" y1="186" x2="696" y2="186" stroke="#dcd6c0" stroke-width="2"/>

  <!-- 左侧：三条路线 -->
  <text x="24" y="218" font-size="19" font-weight="bold" fill="#2d3436">三条路线：碳和氢从哪来</text>

  <rect x="24" y="236" width="400" height="112" rx="14" fill="#e0f5f0" stroke="#00a896" stroke-width="2"/>
  <text x="40" y="262" font-size="18" font-weight="bold" fill="#007f73">煤制油（青绿实色框）</text>
  <text x="40" y="288" font-size="14" fill="#2d3436">煤＋氢气 → 高温高压直接变油，或煤气化后接成长链</text>
  <text x="40" y="312" font-size="14" fill="#2d3436">代表装置：宁夏 400 万吨/年、鄂尔多斯 108 万吨/年</text>
  <text x="40" y="336" font-size="14" fill="#007f73">已工业化，中国产能约 931 万吨/年</text>

  <rect x="24" y="362" width="400" height="112" rx="14" fill="#e0f5f0" stroke="#00a896" stroke-width="2"/>
  <text x="40" y="388" font-size="18" font-weight="bold" fill="#007f73">天然气制油（青绿实色框）</text>
  <text x="40" y="414" font-size="14" fill="#2d3436">天然气 → 一氧化碳＋氢气 → 接成长链 → 柴油、轻质油</text>
  <text x="40" y="438" font-size="14" fill="#2d3436">代表装置：卡塔尔珍珠厂约 14 万桶/天</text>
  <text x="40" y="462" font-size="14" fill="#007f73">已工业化，油品含硫极少</text>

  <rect x="24" y="488" width="400" height="112" rx="14" fill="#fff1e6" stroke="#e67e22" stroke-width="2" stroke-dasharray="9 6"/>
  <text x="40" y="514" font-size="18" font-weight="bold" fill="#c65d0e">电制油（橙色虚线框）</text>
  <text x="40" y="540" font-size="14" fill="#2d3436">风电光伏电解水 → 氢气＋二氧化碳 → 合成液体</text>
  <text x="40" y="564" font-size="14" fill="#2d3436">代表装置：欧洲首座商业厂年产 2500 吨</text>
  <text x="40" y="588" font-size="14" fill="#c65d0e">已能造油，但规模只有几千吨级</text>

  <!-- 右侧：三笔账 -->
  <text x="448" y="218" font-size="19" font-weight="bold" fill="#2d3436">三笔账怎么算</text>

  <rect x="448" y="236" width="248" height="112" rx="14" fill="#fff9d6" stroke="#f1c40f" stroke-width="2"/>
  <text x="464" y="262" font-size="17" font-weight="bold" fill="#7d6608">钱：油价比成本线高才赚</text>
  <text x="464" y="288" font-size="14" fill="#2d3436">煤制油不赚不赔的油价约 55–75 美元/桶</text>
  <text x="464" y="312" font-size="14" fill="#2d3436">建一座 100 万吨厂约投 210 亿元</text>
  <text x="464" y="336" font-size="14" fill="#7d6608">电制油成本约是常规油 3–4 倍</text>

  <rect x="448" y="362" width="248" height="112" rx="14" fill="#fff9d6" stroke="#f1c40f" stroke-width="2"/>
  <text x="464" y="388" font-size="17" font-weight="bold" fill="#7d6608">量：只占全球盘子一小块</text>
  <text x="464" y="414" font-size="14" fill="#2d3436">全球石油需求约 1.045 亿桶/天</text>
  <text x="464" y="438" font-size="14" fill="#2d3436">中国煤制油约 20 万桶/天，占 0.2%</text>
  <text x="464" y="462" font-size="14" fill="#7d6608">全部人造油不到全球消费 1%</text>

  <rect x="448" y="488" width="248" height="112" rx="14" fill="#fff9d6" stroke="#f1c40f" stroke-width="2"/>
  <text x="464" y="514" font-size="17" font-weight="bold" fill="#7d6608">环境：从原料到烧完算总账</text>
  <text x="464" y="540" font-size="14" fill="#2d3436">煤制油每吨排约 6–10 吨二氧化碳</text>
  <text x="464" y="564" font-size="14" fill="#2d3436">每吨耗水约 13 吨，炼油约 1.2 吨</text>
  <text x="464" y="588" font-size="14" fill="#7d6608">用风电光伏制油可减排八成以上</text>

  <!-- 约束与总结 -->
  <rect x="24" y="624" width="672" height="104" rx="16" fill="#f1f2f6" stroke="#718093" stroke-width="2" stroke-dasharray="9 6"/>
  <text x="40" y="650" font-size="17" font-weight="bold" fill="#2f3640">灰色虚线框：还没跨过的两道约束</text>
  <text x="40" y="678" font-size="15" fill="#57606f">一、二氧化碳抓起来压进地下岩层（碳捕集与封存）能减碳四到五成，但贵、耗能、要有封存地层</text>
  <text x="40" y="706" font-size="15" fill="#57606f">二、电制油用风电光伏的电才干净，可这样的电和氢气还贵；若用煤电，减排优势会被抵消</text>

  <rect x="24" y="750" width="672" height="176" rx="16" fill="#fef5dc" stroke="#f1c40f" stroke-width="2"/>
  <text x="40" y="778" font-size="17" font-weight="bold" fill="#7d6608">三笔账对在一起看（黄色框）</text>
  <text x="40" y="808" font-size="15" fill="#2d3436">· 煤制油：相对便宜、能上量，但碳排与耗水都高，油价跌破成本线就不划算</text>
  <text x="40" y="838" font-size="15" fill="#2d3436">· 天然气制油：油品干净、碳排低些，但依赖便宜气源，建厂投资巨大</text>
  <text x="40" y="868" font-size="15" fill="#2d3436">· 电制油：最干净，却最贵、最小，还要看电从哪来</text>
  <text x="360" y="908" text-anchor="middle" font-size="15" font-weight="bold" fill="#2d3436">一句话总结：人造油能造得出，却难同时做到便宜、干净、大规模；它是战略备胎，不是替代品</text>
</svg>
</div>"""

QUIZ = """        <div class="quiz-section" data-quiz="2">
            <div class="quiz-question" data-answer="C">
                <p class="q-stem">1923 年发明的费托合成，主要把哪两种气体接成液体燃料？</p>
                <ul class="q-opts">
                    <li data-k="A">氧气和氮气</li>
                    <li data-k="B">氢气和氧气</li>
                    <li data-k="C">一氧化碳和氢气</li>
                    <li data-k="D">二氧化碳和氮气</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>C</b>　解析：费托合成让一氧化碳和氢气在催化剂上接成长链分子，变成汽柴油。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="A">
                <p class="q-stem">煤制油为什么要额外「补氢」？</p>
                <ul class="q-opts">
                    <li data-k="A">煤里碳多氢少，成链需要氢</li>
                    <li data-k="B">煤里全是水，得先把水蒸干才能炼</li>
                    <li data-k="C">加氢能让油的颜色变浅</li>
                    <li data-k="D">氢气比煤便宜得多</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>A</b>　解析：煤的碳多氢少，要凑成汽油柴油那样的长链，必须额外加氢，这一步既花钱也耗能。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="D">
                <p class="q-stem">为什么说人造油目前只是「战略备胎」，还不能替代地下石油？</p>
                <ul class="q-opts">
                    <li data-k="A">化学上还造不出和汽油相近的分子</li>
                    <li data-k="B">现有发动机不能直接用人造油</li>
                    <li data-k="C">全世界到现在还没建过一座人造油厂</li>
                    <li data-k="D">产量不到 1%，三笔账互相牵制</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>D</b>　解析：全部费托油不到全球消费 1%，便宜的路线高碳耗水，干净的路线又贵又小。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="B">
                <p class="q-stem">煤制柴油含硫极少，为什么仍不能说它「环保」？</p>
                <ul class="q-opts">
                    <li data-k="A">含硫少的柴油烧不起来</li>
                    <li data-k="B">全生命周期碳排和耗水更高</li>
                    <li data-k="C">煤制油一定比普通柴油贵很多倍</li>
                    <li data-k="D">它只能用在飞机上</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>B</b>　解析：尾气干净只看燃烧端；把挖煤、气化、合成、运输全算进去，碳排高出两三倍，耗水约十倍。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="C">
                <p class="q-stem">要让电制油真的更低碳，最关键的前提是什么？</p>
                <ul class="q-opts">
                    <li data-k="A">把工厂建在海边方便运油</li>
                    <li data-k="B">提高炼油厂的反应温度</li>
                    <li data-k="C">电解水的电来自风电光伏</li>
                    <li data-k="D">把捕集到的二氧化碳直接排进大气</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>C</b>　解析：用绿电做绿氢，生命周期排放才能降八成以上；若电来自燃煤电厂，减排优势会被抵消。</p>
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
