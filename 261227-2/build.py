#!/usr/bin/env python3
"""261227-2《石油到底从哪里来：是远古生物变的，还是地幔自己生的？》生成脚本。"""
import pathlib

TPL = pathlib.Path.home() / ".workbuddy/skills/rourou-publisher/assets/article-template.html"
OUT = pathlib.Path(__file__).parent / "index.html"

TITLE = "石油到底从哪里来：是远古生物变的，还是地幔自己生的？"
SUBTITLE = "有人说石油其实是地幔造的，还搬出了土卫六和一笔数量账。把两方的证据摆上桌，看哪一套经得住检查。"

CH1 = """<h2>第一章 · 一道看起来很简单的题，为什么吵了上百年</h2>
<p>在加油站，司机把汽油灌进车里。这些汽油来自地下的石油。</p>
<p>课本说，石油是几亿年前的生物变的。可其实，很多人以为石油是恐龙变的，也有人说是地幔自己造的。所以这两种说法，到底该信哪个？</p>
<p>不服气的人搬出两条理由。一条是别的星球上没有生物，也找到了甲烷海洋；另一条是算了一笔账，说地球上的生物根本凑不出这么多石油。</p>
<p>前面那两条质疑都不是胡搅蛮缠。要回答石油到底从哪里来，不能只背一句课本结论，得把双方手里的证据摊开，一条条验。</p>
<p>先说今天的主流判断。商业油田里的石油绝大部分来自生物，不靠生物的烃类也确实存在，只是规模有限。</p>
<p>下面先看生物这条路径怎么走通，再逐条验那几项质疑。</p>
<div class="fun-fact"><div class="fun-fact-title">「石油」到底是一种东西吗？</div>不是。它是几百种烃类混在一起的液体。烃就是只由碳和氢组成的化合物；原油里还夹着少量含硫、含氮的物质，所以不同油田的油颜色和稠度差得很远。</div>"""

CH2 = """<h2>第二章 · 从微小生物到油田，要闯过五道关</h2>
<p>第一关是原料。海洋里的浮游生物（漂在水里、自己不会游的微小生物）和藻类死后，遗体沉到海底。它们个头极小，但一代接一代，数量大得惊人。</p>
<p>第二关是保存。遗体得落在缺氧的水底，才不会被彻底氧化烂掉。</p>
<p>只有在氧气很少的地方，有机质才留得下来。氧一多，碳就变成二氧化碳散回水里。</p>
<p>第三关是变成干酪根。沉积物一层层压上来，遗体被埋进岩石。</p>
<p>在微生物和化学作用下，遗体变成干酪根——一种溶不进水和普通溶剂的有机质。含足够干酪根、能生油的细粒沉积岩，叫烃源岩。</p>
<p>第四关是加热。埋得越深，岩石越热，每深 1000 米大约升高 25 摄氏度。所以到 60 至 120 摄氏度，干酪根会大量裂解出液态油。这一段温度区间叫生油窗。</p>
<p>再热下去，油就会被拆成甲烷和焦炭。法国地质研究所的研究者蒂索在巴黎盆地测到一个转折点。换算成深度，约 1500 米处烃含量突然明显上升，干酪根同步减少。</p>
<p>第五关是搬家。刚生成的油混在细粒烃源岩里，得先被挤出来，这叫排烃；再沿着岩石孔隙往别处走，这叫运移。</p>
<p>最后还得遇上一个上面有不透水岩层盖住、油跑不掉的构造，叫圈闭。五关缺一关，都成不了能开采的油田。</p>
<div class="fun-fact pink"><div class="fun-fact-title">那石油是恐龙变的吗？</div>不是。大型动物尸体在海底很快被吃光或腐烂，很难大量埋进缺氧沉积层。真正撑起石油原料的，是数量以万亿计的浮游生物和藻类。「恐龙变石油」只是方便记忆的误会。</div>"""

CH3 = """<h2>第三章 · 凭什么信这套？四条彼此独立的证据</h2>
<p>光把过程讲通还不算数，得看证据。下面四条证据来自完全不同的路子，却指向同一个结论：商业石油主要来自生物。</p>
<p>第一种证据是生物标志化合物。原油里有卟啉、甾烷这类带特殊环结构的分子。它们对应叶绿素、血红素和微小生物外层的壁。科学家把它们叫分子化石。简单的无机反应很难凭空拼出这么复杂的结构。</p>
<p>第二种证据是碳的同位素。同一种碳元素有轻重不同的版本，生物制造脂肪时偏好较轻的那种。石油地球化学论文测量过碳同位素。石油的比例更接近生物有机质，不像典型的无机碳。这一条把「石头自己长油」的猜想挡在了外面。</p>
<p>第三种证据是实验室复现，石油地质报告里记录过一次实验。把烃源岩里分离出的干酪根放进密闭容器加热。温度升到生油窗区间，真的会产出类似原油的烃类。实验里不需要活生物参与，却复现了地下漫长时间才走完的一步。因此干酪根变油不是空想。</p>
<p>第四种证据是分布与油源对比。全球 99% 以上的油气田都落在富含有机质的沉积岩区。比对原油和附近岩石里有机质的分子指纹，就能看出谁生了谁，这叫油源对比。在也门、利比亚等盆地的论文里，这套比对都对得上。</p>
<p>四条证据因此各走各的路：分子化石、同位素、实验复现、野外分布。</p>
<p>四条证据同时指向生物成因，还能告诉钻探队该去哪类岩石里找油。这正是科学理论最硬的地方——不只解释过去，还能预测未来。</p>
<div class="fun-fact green"><div class="fun-fact-title">分子指纹怎么比？</div>原油和烃源岩里都有一类带特殊环结构的分子，像一串不会被轻易抹掉的指纹。两边指纹对得上，就能判断这桶油是从哪一层岩石里生出来的。</div>"""

CH4 = """<h2>第四章 · 三条质疑，一条条拿出来验</h2>
<p>第一条质疑是数量账：地球上的生物哪有那么多，凑得出这么大的油田？所以这个算法的前提不成立——它把石油的原料当成了恐龙和大动物。</p>
<p>真正的原料是每几天就死一批的浮游生物和藻类。</p>
<p>今天活着的生物约 1 万亿吨碳。岩石里累积的干酪根，估算约 3000 万亿吨碳。</p>
<p>干酪根的总量差不多是全球油气资源总量估算值的 3000 倍。拿现存生物量，去除以几亿年慢慢攒下的沉积量，这笔账当然算不平。</p>
<p>第二条质疑搬出了土卫六。</p>
<p>美国航天局的卡西尼号探测报告显示，这颗土星卫星表面有大片液体湖泊。那些液体的总量，相当于地球化石燃料储量的约 35 倍。那里还没有已证实的生命。</p>
<p>有人据此说：没生物也能有这么多「石油」。</p>
<p>可土卫六表面约 −179 ℃，湖里主要装的是甲烷和乙烷。</p>
<p>甲烷是最简单的烃，在地球常温下是气体，到了土卫六才冻成液体。它和地球上几百种烃混成的原油不是一回事。</p>
<p>土卫六甲烷和乙烷的来源尚无定论。一种可能是大气里的光照反应，另一种是内部岩石与水的反应。土卫六证明了「没有生命也能造出有机分子」，但没证明地球油田来自地幔。</p>
<p>第三条质疑最直接：石油会不会是地幔自己生出来的？</p>
<p>天体物理学家托马斯·戈尔德提出过「深部气体说」。他说甲烷从地幔往上冒，到了地壳浅处再变成更重的烃。</p>
<p>戈尔德的说法给出了能验的预测：往花岗岩深部钻，应该能打出商业规模的油气。</p>
<p>瑞典锡利扬陨石坑的钻探记录显示，研究者按这个思路钻了两口深井。两口井都超过 6.5 公里。前后只得到约 80 桶来源存疑的油。</p>
<p>实验室里，在极高温度和压力下，确实能让碳氢无机物合成少量较重烃类。但「能造出一点」和「地下大油田是这么攒出来的」是两回事。商业油田该有的分布规律和分子指纹，这套说法至今解释不了。</p>
<div class="fun-fact orange"><div class="fun-fact-title">80 桶有多少？</div>一个中等油田一天就能出几万桶。花很大代价钻穿 6 公里花岗岩，只收回约 80 桶连来源都有争议的油，在石油勘探里相当于没通过关键考试。</div>"""

CH5 = """<h2>第五章 · 话说回来，哪些是真的，哪些还没定</h2>
<p>上面三条质疑验完，是不是就该把非生物成因一棍子打死？也不严谨。</p>
<p>还有一条老证据得收回来用。过去常说，石油有旋光性，所以一定来自生物。</p>
<p>理由是很多生物分子只挑左旋或右旋中的一种。光穿过时会朝一个方向偏转，这叫旋光性。而人们原以为，无机反应造出的两种旋向总是一半一半。</p>
<p>2026 年诺贝尔化学奖给了这个前提一记反问。亨利·卡甘和皂才英司发现，不对称反应能把很小的旋向偏差不断放大。</p>
<p>皂才英司的反应从没有旋向偏好的原料出发。全程不额外加能推动反应的现成物质。反应自己就能选出几乎纯粹的一种镜像。</p>
<p>圆偏振光也能提供最初那一点偏差。这种光的振动方向会慢慢转。矿物晶体表面也能做到。</p>
<p>所以「单一旋向只有生命能做」，已经不成立。旋光性仍是值得记录的线索，却不能单独拿来给石油定案。</p>
<p>研究者在海底热液区、蛇纹石化岩层里确实测到过少量非生物甲烷。蛇纹石化，就是海水渗进地下岩层、和岩石反应放出氢气的过程。有了氢气，无机碳就可能变成甲烷。</p>
<p>不过规模差得很远。多数油气田里的甲烷，非生物成因的部分远不到 1%。</p>
<p>到今天为止，还没有一个油气田被确证为纯无机成因的商业油田。</p>
<p>更麻烦的是，单看碳同位素已经分不清所有情况。实验里非生物甲烷的同位素比例也能做得很轻。</p>
<p>还有一条正在研究的中间路线：深部热液带来的氢气，可能给有机质补上氢，让干酪根多出点油。这类「以有机为主、无机帮忙」的过程，学界仍在用氢同位素和模拟实验检验。</p>
<p>因此判断一条新说法靠不靠得住，要看三件事：能不能解释已有的细节，能不能提出可被检验的预测，检验没过时认不认账。</p>
<p>石油主要来自远古微小生物。不是因为它听起来顺，而是四条独立证据和一次次钻探都站在它这边。</p>
<div class="fun-fact"><div class="fun-fact-title">碳同位素不是唯一判据</div>过去以为「碳轻＝生物、碳重＝无机」，后来发现蛇纹石化产生的甲烷碳也可以很轻。所以科学家改成同时看碳氢同位素、氦同位素和烷烃分布，再结合地质环境一起判断。</div>"""

ALT1 = "浅海阳光透进水面，无数微小浮游生物和藻类死亡后缓缓下沉，落到深色的海底沉积层上"
CAP1 = "石油的主要原料不是恐龙，而是亿万年里一批批沉到海底的浮游生物与藻类"
ALT2 = "地层剖面示意：深色富含有机质的页岩被层层埋深，在中部温热区变成细小油滴并向上渗出"
CAP2 = "遗体在缺氧水底保存成干酪根，埋深加热到 60 至 120 摄氏度的生油窗才大量出油"
ALT3 = "洁净实验室科普插画：左侧玻璃器皿盛着金褐色原油，旁边放大展示带复杂多环结构的青绿色分子；右侧并排展示原油与深灰色烃源岩的两条指纹状色谱条带，峰位一一对应，冷白实验台光，无文字"
CAP3 = "卟啉、甾烷这类分子化石，与碳同位素、加热实验、油源对比共同指向生物成因"
ALT4 = "左侧是极寒土星卫星上平静的甲烷湖，右侧是地球地下深井钻入花岗岩，井旁只有零星油迹"
CAP4 = "土卫六的甲烷乙烷湖不是地球原油；地幔生油说在深钻检验中也没有打出商业油流"
ALT5 = "地下剖面里同时画着青绿色的沉积油田与远处岩缝中少量上升的甲烷气泡，层次分明"
CAP5 = "商业油田主体来自生物成因，非生物甲烷确实存在，但规模有限、尚无纯无机商业油田被确证"

CHART = """        <div style="margin:35px 0 10px;padding:22px 20px 16px;background:#fdfdf8;border:2px solid #e6e8e0;border-radius:22px;">
            <div style="text-align:center;font-size:24px;font-weight:bold;color:#2d3436;margin-bottom:6px;">一张图看懂：石油到底从哪里来</div>
            <div style="text-align:center;font-size:15px;color:#636e72;margin-bottom:14px;">图例、四条证据和三条质疑的对账都写在图里，不依赖正文</div>
            <div style="overflow-x:auto;">
            <svg viewBox="0 0 720 900" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;min-width:560px;height:auto;font-family:'Microsoft YaHei','PingFang SC',sans-serif;" role="img" aria-label="石油成因对账图：左侧是生物成因五关与四条独立证据，中部是少量非生物甲烷与未通过检验的地幔生油说，底部是三条常见质疑的对账">
                <rect x="0" y="0" width="720" height="900" fill="#fdfdf8"/>

                <!-- 图内前置图例 -->
                <rect x="24" y="64" width="672" height="106" rx="14" fill="#f4f6f3" stroke="#cfd6cd" stroke-width="1.5"/>
                <text x="40" y="88" font-size="16" font-weight="bold" fill="#2d3436">怎么读这张图：先看四条约定，再看左侧主路径与证据，然后看中下两框，最后看质疑对账</text>
                <text x="40" y="114" font-size="15" fill="#007f73">青绿实色框＋实线箭头＝有四条独立证据支持的主路径（生物成因）</text>
                <text x="40" y="138" font-size="15" fill="#c65d0e">橙色虚线框＝真实存在但规模有限；灰色虚线框＝关键检验未通过</text>
                <text x="40" y="162" font-size="15" fill="#7d6608">黄色小框＝对常见质疑的对账，也是收回旧证据的提醒</text>

                <!-- 左侧：生物成因五关 -->
                <text x="24" y="202" font-size="18" font-weight="bold" fill="#007f73">主流路径：五关走完，才成得了油田</text>
                <g font-family="'Microsoft YaHei','PingFang SC',sans-serif">
                    <rect x="24" y="214" width="410" height="56" rx="12" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                    <text x="40" y="238" font-size="16" font-weight="bold" fill="#2d3436">① 浮游生物与藻类死亡</text>
                    <text x="40" y="259" font-size="13" fill="#636e72">沉到海底，一代接一代累积</text>

                    <path d="M229 270 V284" stroke="#00a896" stroke-width="2"/><polygon points="224,282 234,282 229,289" fill="#00a896"/>
                    <rect x="24" y="290" width="410" height="56" rx="12" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                    <text x="40" y="314" font-size="16" font-weight="bold" fill="#2d3436">② 缺氧水底保存</text>
                    <text x="40" y="335" font-size="13" fill="#636e72">不被氧气彻底分解成二氧化碳</text>

                    <path d="M229 346 V360" stroke="#00a896" stroke-width="2"/><polygon points="224,358 234,358 229,365" fill="#00a896"/>
                    <rect x="24" y="366" width="410" height="56" rx="12" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                    <text x="40" y="390" font-size="16" font-weight="bold" fill="#2d3436">③ 埋藏变成干酪根</text>
                    <text x="40" y="411" font-size="13" fill="#636e72">含足够干酪根、能生油的岩石叫烃源岩</text>

                    <path d="M229 422 V436" stroke="#00a896" stroke-width="2"/><polygon points="224,434 234,434 229,441" fill="#00a896"/>
                    <rect x="24" y="442" width="410" height="56" rx="12" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                    <text x="40" y="466" font-size="16" font-weight="bold" fill="#2d3436">④ 加热到 60 至 120 摄氏度</text>
                    <text x="40" y="487" font-size="13" fill="#636e72">这一段叫生油窗，干酪根大量裂解出油</text>

                    <path d="M229 498 V512" stroke="#00a896" stroke-width="2"/><polygon points="224,510 234,510 229,517" fill="#00a896"/>
                    <rect x="24" y="518" width="410" height="56" rx="12" fill="#eafaf5" stroke="#00a896" stroke-width="2"/>
                    <text x="40" y="542" font-size="16" font-weight="bold" fill="#2d3436">⑤ 排烃、运移、圈闭</text>
                    <text x="40" y="563" font-size="13" fill="#636e72">油被挤出并聚到不透水盖层下，成为油田</text>
                </g>

                <!-- 右侧：四条独立证据 -->
                <text x="456" y="202" font-size="18" font-weight="bold" fill="#007f73">四条独立证据</text>
                <rect x="456" y="214" width="240" height="58" rx="12" fill="#ffffff" stroke="#00a896" stroke-width="1.8"/>
                <text x="470" y="238" font-size="16" font-weight="bold" fill="#2d3436">生物标志化合物</text>
                <text x="470" y="259" font-size="13" fill="#636e72">卟啉、甾烷对应生物前体</text>
                <rect x="456" y="282" width="240" height="58" rx="12" fill="#ffffff" stroke="#00a896" stroke-width="1.8"/>
                <text x="470" y="306" font-size="16" font-weight="bold" fill="#2d3436">碳同位素</text>
                <text x="470" y="327" font-size="13" fill="#636e72">石油偏向生物偏好的轻碳</text>
                <rect x="456" y="350" width="240" height="58" rx="12" fill="#ffffff" stroke="#00a896" stroke-width="1.8"/>
                <text x="470" y="374" font-size="16" font-weight="bold" fill="#2d3436">加热实验</text>
                <text x="470" y="395" font-size="13" fill="#636e72">干酪根受热真的产出油</text>
                <rect x="456" y="418" width="240" height="58" rx="12" fill="#ffffff" stroke="#00a896" stroke-width="1.8"/>
                <text x="470" y="442" font-size="16" font-weight="bold" fill="#2d3436">分布与油源对比</text>
                <text x="470" y="463" font-size="13" fill="#636e72">99% 油气田贴着烃源岩</text>
                <rect x="456" y="486" width="240" height="88" rx="10" fill="#fff9d6" stroke="#f1c40f" stroke-width="1.5"/>
                <text x="468" y="506" font-size="13" font-weight="bold" fill="#7d6608">旧证据要收回来：旋光性</text>
                <text x="468" y="526" font-size="12" fill="#7d6608">2026 年诺贝尔化学奖证明，</text>
                <text x="468" y="546" font-size="12" fill="#7d6608">非生物反应也能选出单一旋向，</text>
                <text x="468" y="566" font-size="12" fill="#7d6608">不能凭它单独给石油定案</text>

                <!-- 真实但规模有限 -->
                <rect x="24" y="590" width="672" height="66" rx="14" fill="#fff4e6" stroke="#e67e22" stroke-width="2" stroke-dasharray="8 5"/>
                <text x="40" y="616" font-size="17" font-weight="bold" fill="#c65d0e">真实但规模有限：少量非生物甲烷</text>
                <text x="40" y="640" font-size="14" fill="#8a4b08">海底热液与蛇纹石化能造出甲烷；商业油气田里这部分远不到 1%</text>

                <!-- 关键检验未通过 -->
                <rect x="24" y="668" width="672" height="76" rx="14" fill="#eef2f7" stroke="#718093" stroke-width="2" stroke-dasharray="8 5"/>
                <text x="40" y="694" font-size="17" font-weight="bold" fill="#2f3640">关键检验未通过：地幔生油说</text>
                <text x="40" y="718" font-size="14" fill="#57606f">瑞典锡利扬钻了两口 6.5 公里以上的深井，只得到约 80 桶来源存疑的油</text>
                <text x="40" y="737" font-size="14" fill="#57606f">至今没有一个油气田被确证为纯无机成因的商业油田</text>

                <!-- 三条质疑对账 -->
                <rect x="24" y="758" width="672" height="38" rx="10" fill="#fff9d6" stroke="#f1c40f" stroke-width="1.5"/>
                <text x="40" y="782" font-size="14" fill="#7d6608">数量账：原料是浮游生物，干酪根约为油气资源总量的 3000 倍</text>
                <rect x="24" y="802" width="672" height="38" rx="10" fill="#fff9d6" stroke="#f1c40f" stroke-width="1.5"/>
                <text x="40" y="826" font-size="14" fill="#7d6608">土卫六：约 −179 ℃ 下的甲烷乙烷湖，不是地球意义上的原油</text>
                <rect x="24" y="846" width="672" height="38" rx="10" fill="#fff9d6" stroke="#f1c40f" stroke-width="1.5"/>
                <text x="40" y="870" font-size="14" fill="#7d6608">地幔自生：能造出少量烃，却解释不了商业油田的分布与指纹</text>

                <text x="360" y="897" text-anchor="middle" font-size="14" font-weight="bold" fill="#2d3436">一句话总结：生物成因有多条独立证据且能预测勘探；非生物烃类真实存在，但规模有限</text>
            </svg>
            </div>
        </div>"""

QUIZ = """        <div class="quiz-section" data-quiz="2">
            <div class="quiz-title">🎯 互动小测试</div>

            <div class="quiz-question" data-answer="B">
                <p class="q-stem">形成商业石油的主要原料是什么？</p>
                <ul class="q-opts">
                    <li data-k="A">恐龙和其它大型动物的尸体</li>
                    <li data-k="B">浮游生物和藻类等微小生物</li>
                    <li data-k="C">地幔里冒出来的纯甲烷</li>
                    <li data-k="D">地表岩石被阳光晒出的油</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>B</b>　解析：微小生物一代代沉积，才攒出足够的有机质；大型动物很难大量保存。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="C">
                <p class="q-stem">干酪根大量裂解出液态油的温度区间大约是多少？</p>
                <ul class="q-opts">
                    <li data-k="A">0 至 20 ℃</li>
                    <li data-k="B">30 至 50 ℃</li>
                    <li data-k="C">60 至 120 摄氏度</li>
                    <li data-k="D">600 至 1200 ℃</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>C</b>　解析：这一段叫生油窗；再热，油会被拆成甲烷和焦炭。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="A">
                <p class="q-stem">石油有旋光性（分子只挑一种旋向），还能当成「一定来自生物」的铁证吗？</p>
                <ul class="q-opts">
                    <li data-k="A">不能，非生物反应也能选出单一旋向</li>
                    <li data-k="B">能，无机化学反应无论怎样都造不出单一旋向</li>
                    <li data-k="C">能，只要偏振光向右偏转就一定是生物</li>
                    <li data-k="D">不能，因为石油其实完全没有旋光性</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>A</b>　解析：2026 年诺贝尔化学奖获奖的化学反应证明，非生物过程也能选出并放大单一旋向；旋光性只能当线索，不能单独定案。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="D">
                <p class="q-stem">「地球生物数量凑不出这么多石油」这个算法，错在哪里？</p>
                <ul class="q-opts">
                    <li data-k="A">把石油全当成地幔冒出的纯甲烷</li>
                    <li data-k="B">把油层埋深估计得太浅了</li>
                    <li data-k="C">忽略了老油田储量会随开采增长</li>
                    <li data-k="D">把现存生物量当成几亿年沉积量</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>D</b>　解析：岩石里累积的干酪根约为油气资源总量的 3000 倍，数量其实对得上。</p>
                </details>
            </div>

            <div class="quiz-question" data-answer="B">
                <p class="q-stem">关于「非生物成因的烃类」，哪一个说法最符合目前的证据？</p>
                <ul class="q-opts">
                    <li data-k="A">完全不存在，所有碳氢化合物都来自生命</li>
                    <li data-k="B">非生物甲烷存在，但无确证商业油田</li>
                    <li data-k="C">土卫六的甲烷湖证明地球大油田都来自地幔</li>
                    <li data-k="D">只要高温高压，就能在浅处造出大油田</li>
                </ul>
                <details class="q-ans"><summary>看答案</summary>
                    <p><b>B</b>　解析：热液与蛇纹石化会造出少量非生物甲烷，但商业油田的主体仍是生物成因。</p>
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
