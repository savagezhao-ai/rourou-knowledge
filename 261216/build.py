# -*- coding: utf-8 -*-
"""生成《去火星旅游》文章 HTML。内容只存在这里，改文案重跑本脚本。"""
from pathlib import Path

TPL = Path.home() / ".workbuddy/skills/rourou-publisher/assets/article-template.html"
OUT = Path.home() / "rourou/261216/index.html"

TITLE = "去火星旅游，最难的不是飞得远"
SUBTITLE = "1962年，苏联火星1号飞向火星。飞到一半，通信就断了。六十年后，这道坎还在。"

CH1 = """
<h2>第一章 · 一亿公里外的第一次失联</h2>
<p>1962年11月，苏联的拜科努尔发射场，一枚火箭升空。它送走了人类第一艘飞向火星的探测器，火星1号。</p>
<p>这艘探测器飞了约1亿公里，然后通信中断。其实这种失联，在早期火星探测里并不罕见。</p>
<p>六十年过去，去火星仍不是一件说走就走的事。最难的从来不是距离。真正卡住人的，是四道关卡。</p>
<p>地球到月球约38万公里。换算一下，飞1亿公里相当于在两地之间来回一百多趟。</p>
<p>这四道关卡是：选时机、挡射线、落得下、回得来。这一篇讲清前两道怎么过。再讲第三道有多险，最后说第四道为什么还没解决。</p>
<div class="fun-fact"><div class="fun-fact-title">🪐 距离一直在变</div><p>火星和地球的距离一直在变。最近约5500万公里，最远约4亿公里。两者相差超过七倍。</p></div>
"""

CH2 = """
<h2>第二章 · 为什么每两年多才有一次机会</h2>
<p>回到第一道关卡：什么时候出发。去火星不能想走就走，因为地球和火星都绕着太阳跑，速度并不一样。地球一年绕一圈，火星要接近两年。</p>
<p>把两颗行星想成操场上的两名跑者。你在内圈，他在外圈。只有跑到特定角度，你扔出的球他才接得到。</p>
<p>真实情况是，探测器也得提前算好落点。这个能出发的日子叫发射窗口。就是两颗行星排到合适位置的那几天。</p>
<p>航天工程师按行星轨道算出这个周期。窗口大约每26个月开一次，每次只有几周。具体日期每次略有差别。错过就要再等两年多。</p>
<p>省力的路线叫霍曼转移。就是顺着太阳的引力走一条弧线。这样飞之所以省燃料，是因为借了太阳的力，但单程常要七个月左右。</p>
<div class="fun-fact"><div class="fun-fact-title">🛰 三台探测器同窗出发</div><p>2020年夏天，窗口打开。中国天问一号、美国毅力号、阿联酋希望号，三台探测器先后升空。</p></div>
"""

CH3 = """
<h2>第三章 · 七个月里，身体在悄悄受损</h2>
<p>飞往火星常要七个月。这段路上，身体一直在受损。第一种伤害来自失重，就是没有重力压着身体。</p>
<p>在国际空间站，宇航员每天要锻炼约两小时。这样才能减缓肌肉和骨头变弱。</p>
<p>第二种伤害来自辐射，就是高能粒子。它会打断细胞里的DNA。地球上，大气和磁场替我们挡掉大部分。</p>
<p>飞出地球，这层保护就没了。有研究估算过往返一趟的辐射量。结果相当于在地球上做几十次胸部CT。</p>
<p>不过这个数字差别不小。不同模型算出来差很多，学界还有争议。第三种伤害来自封闭环境带来的心理压力。</p>
<p>这些防护方案目前都只在无人探测器上验证过。载人飞行的效果，还没有实测数据。</p>
<div class="fun-fact"><div class="fun-fact-title">🌬 空气薄到几乎喘不上气</div><p>火星表面气压只有地球海平面的约0.6%。相当于站在地球三十多公里的高空。</p></div>
"""

CH4 = """
<h2>第四章 · 落地那七分钟，靠一把伞远远不够</h2>
<p>探测器到火星，最难的一步是减速。火星有大气，但太薄。表面气压只有地球海平面的约0.6%。</p>
<p>像从高处往下跳，下面的垫子却薄得没用。真实情况是降落伞能打开，但减速有限。</p>
<p>从进入大气到落地，只有约七分钟。工程团队把它叫恐怖七分钟。2021年毅力号着陆时，重约一吨。</p>
<p>降落伞之后，还得靠反推火箭继续减速。更重的载人飞船，一张伞更不够。</p>
<p>一种办法叫大气制动。就是拿稀薄大气反复摩擦，一点点降速。代价是要绕很多圈，多花不少时间。</p>
<div class="fun-fact"><div class="fun-fact-title">⚖️ 体重只剩三分之一</div><p>火星重力只有地球的约38%。在地球重60公斤的人，到火星称起来约23公斤。</p></div>
"""

CH5 = """
<h2>第五章 · 回得来吗，目前还没有人做到</h2>
<p>接着说第四道关卡：怎么回来。到目前为止，还没有人从火星返回。载人任务要么带够返程燃料，要么在火星就地造。</p>
<p>火星大气约95%是二氧化碳。有实验尝试从中提取氧气，但规模还很小。</p>
<p>代价很明显。带得越多，飞船越重，也越费燃料。一旦出发，中途几乎没有回头路。</p>
<p>还没解决的是长期生命维持。空气、水和食物要在舱里循环。目前只能维持较短时间。</p>
<p>想继续了解，可以看各国航天机构的载人火星路线图。也可以查正在测试的氧气提取实验。</p>
<div class="fun-fact"><div class="fun-fact-title">❄️ 水多数时候是冰</div><p>火星表面的平均温度约零下63摄氏度。水在多数时候是冰，不是液态。</p></div>
"""

QUIZ = """
<div class="quiz-section" data-quiz="2">
    <div class="quiz-title">🎯 互动小测试</div>

    <div class="quiz-question" data-answer="C">
        <p class="q-stem">为什么去火星不能想什么时候走就走？</p>
        <ul class="q-opts">
            <li data-k="A">火箭每年都要重新造一遍</li>
            <li data-k="B">火星上没有足够的空气</li>
            <li data-k="C">两颗行星得排成合适角度</li>
            <li data-k="D">宇航员要训练好几年时间</li>
        </ul>
        <details class="q-ans"><summary>看答案</summary>
            <p><b>C</b>　解析：地球和火星速度不同，只有位置合适时出发才能相遇。</p>
        </details>
    </div>

    <div class="quiz-question" data-answer="A">
        <p class="q-stem">去火星的单程常要七个月，主要是为了什么？</p>
        <ul class="q-opts">
            <li data-k="A">走省燃料的弧线，速度就慢</li>
            <li data-k="B">火箭要花七个月把油加满</li>
            <li data-k="C">信号传一趟需要七个月</li>
            <li data-k="D">宇航员要先睡够七个月</li>
        </ul>
        <details class="q-ans"><summary>看答案</summary>
            <p><b>A</b>　解析：省燃料的霍曼转移轨道更慢，单程通常要七个月左右。</p>
        </details>
    </div>

    <div class="quiz-question" data-answer="D">
        <p class="q-stem">在火星着陆时，为什么降落伞减速不够用？</p>
        <ul class="q-opts">
            <li data-k="A">火星离太阳太远又太冷</li>
            <li data-k="B">降落伞的材料不够结实</li>
            <li data-k="C">工程师故意放慢了降落</li>
            <li data-k="D">火星大气薄，减速不够</li>
        </ul>
        <details class="q-ans"><summary>看答案</summary>
            <p><b>D</b>　解析：火星气压只有地球约0.6%，伞撑得开却拦不住速度。</p>
        </details>
    </div>

    <div class="quiz-question" data-answer="B">
        <p class="q-stem">太空飞行中，哪种伤害会打断细胞里的DNA？</p>
        <ul class="q-opts">
            <li data-k="A">失重会让人整夜睡不着</li>
            <li data-k="B">辐射会打断细胞DNA</li>
            <li data-k="C">火星的夜晚太黑又太冷</li>
            <li data-k="D">食物在半路上会变质</li>
        </ul>
        <details class="q-ans"><summary>看答案</summary>
            <p><b>B</b>　解析：高能粒子形成的辐射会损伤DNA，地球靠大气和磁场替我们挡着。</p>
        </details>
    </div>

    <div class="quiz-question" data-answer="C">
        <p class="q-stem">关于从火星返回，下面哪句话符合目前的事实？</p>
        <ul class="q-opts">
            <li data-k="A">火星上没有可以住的房子</li>
            <li data-k="B">从火星回来只需要三天</li>
            <li data-k="C">目前还没有人从火星返回</li>
            <li data-k="D">火星上的水全是液态的</li>
        </ul>
        <details class="q-ans"><summary>看答案</summary>
            <p><b>C</b>　解析：迄今没有载人火星任务，返程燃料和长期维生都还没解决。</p>
        </details>
    </div>
</div>
"""

META = {
    "{{TITLE}}": TITLE,
    "{{SUBTITLE}}": SUBTITLE,
    "{{CH1}}": CH1,
    "{{CH2}}": CH2,
    "{{CH3}}": CH3,
    "{{CH4}}": CH4,
    "{{CH5}}": CH5,
    "{{ALT1}}": "一枚火箭从地面升空，远方悬着一颗红色星球",
    "{{ALT2}}": "两颗行星沿各自轨道运行，只有特定角度适合出发",
    "{{ALT3}}": "飞船舱内宇航员用弹力带锻炼，对抗失重",
    "{{ALT4}}": "着陆器张开降落伞，反推火箭向下喷火减速",
    "{{ALT5}}": "火星表面的基地，一艘返程飞船等待点火升空",
    "{{CAP1}}": "1962年，第一艘探测器飞向火星，中途通信中断",
    "{{CAP2}}": "出发时机由两颗行星的相对位置决定",
    "{{CAP3}}": "七个月航程里，失重和辐射一直在损伤身体",
    "{{CAP4}}": "落地最后七分钟，减速靠伞也靠反推火箭",
    "{{CAP5}}": "返程燃料和长期生命维持，是目前最难的两件事",
}

s = TPL.read_text(encoding="utf-8")
for k, v in META.items():
    s = s.replace(k, v.strip())
# 题目块插到第5章收尾图之后、ending 之前
marker = "        <div class=\"ending\">"
s = s.replace(marker, QUIZ.strip() + "\n\n" + marker)
OUT.write_text(s, encoding="utf-8")
print("written:", OUT, len(s), "chars")
