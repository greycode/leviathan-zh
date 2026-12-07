# 第一册新增译名（译者在翻译中自定、已裁定统一）

由各分块 meta 文件的 new_terms 汇总而来（scripts/collect_meta.py terms），按首次出现顺序排列。
“首见 chunkNNN”指第一册的分块编号。原先有分歧的 12 个词已按下表裁定，并同步写进 variants.json。

| 原文 | 裁定译法 | 第一册中出现过的其他译法 |
|---|---|---|
| servants' gate | 仆役门 | 仆役进出的那道门 |
| bathing closet | 浴间 | 浴室 |
| dispensation | 饷单 | 津贴、发饷凭单 |
| post station | 驿站 | 邮站 |
| breach / the breach | 决口 | 破口、缺口（作普通描述时可用） |
| earthworks | 土垒 | 土方工事 |
| spyglass | 望远镜 | 单筒望远镜 |
| wall pass | 城墙通行证 | — |
| coterie (Fayazi's) | 随从 | 一行人 |
| mistress（仆从对法娅齐的称呼） | 小姐 | 主人 |
| twitch / twitches | 瞬动者 | 瞬击者 |

第二册起，make_prompts.py 会从本表里挑出某一块原文中出现过的词，生成该块的 terms 表交给译者（见 config 里的 glossary.filtered）。

## 新增译名

| 原文 | 译文 | 说明 |
|---|---|---|
| Advance praise for | 出版前好评 | 推荐语页标题（首见 chunk001） |
| Publishers Weekly | 《出版人周刊》 | 书评刊物（首见 chunk001） |
| Library Journal | 《图书馆杂志》 | 书评刊物（首见 chunk001） |
| Booklist | 《书单》 | 书评刊物（首见 chunk001） |
| starred review | 星级书评 | 书评刊物的重点推荐标记（首见 chunk001） |
| Nero Wolfe | 尼禄·沃尔夫 | 推理小说中的侦探（首见 chunk001） |
| Hannibal Lecter | 汉尼拔·莱克特 | 小说人物（首见 chunk001） |
| Holmes and Watson | 福尔摩斯和华生 | 侦探搭档（首见 chunk001） |
| Django Wexler | 姜戈·韦克斯勒 | 推荐人，《暗影战役》系列（Shadow Campaigns）作者（首见 chunk001） |
| James L. Sutter | 詹姆斯·L.萨特 | 推荐人，《开拓者》（Pathfinder）角色扮演游戏联合创作者（首见 chunk001） |
| Wesley Chu | 韦斯利·朱 | 推荐人，《战艺传奇》系列（War Arts Saga）作者（首见 chunk001） |
| Max Gladstone | 马克斯·格拉德斯通 | 推荐人，《输掉时间战争的方法》（This Is How You Lose the Time War）合著者（首见 chunk001） |
| Fonda Lee | 方达·李 | 推荐人，《翠骨传奇》系列（Green Bone Saga）作者（首见 chunk001） |
| Meg Gardiner | 梅格·加德纳 | 推荐人，《不明嫌犯》系列（UNSUB series）作者（首见 chunk001） |
| Del Rey | 德尔雷出版社 / 德尔雷 | 出版品牌（首见 chunk001） |
| Penguin Random House LLC | 企鹅兰登书屋有限责任公司 | 出版集团（首见 chunk001） |
| Random House | 兰登书屋 | 出版社（首见 chunk001） |
| David Lindroth Inc. | 戴维·林德罗斯公司 | 地图与等级表的版权方（首见 chunk001） |
| ranking list chart | 等级表 | 书中附带的等级图表（首见 chunk001） |
| Edwin A. Vazquez | 埃德温·A.巴斯克斯 | 图书设计（首见 chunk001） |
| Will Staehle/Unusual Co. | 威尔·斯泰勒／Unusual Co. | 封面设计及插画，工作室名保留英文（首见 chunk001） |
| David G. Stevenson | 戴维·G.史蒂文森 | 艺术指导（首见 chunk001） |
| servants' gate | 仆役门 | 庄园围墙上供仆人进出的门，门内挂着经改造、需试剂“钥匙”才会退开的藤蔓（首见 chunk002） |
| bathing closet | 浴间 | 室内浴室，外缘少见（首见 chunk002） |
| dining couches | 餐榻 | 富人宅中的用餐卧榻（首见 chunk002） |
| controlled and contained | 要克制，要守住自己 | 迪恩反复自我提醒的口头禅，本块出现两次；c001-0043 的尿意笑话用“守得住/守不住”呼应，后文出现时宜保持一致（首见 chunk002） |
| reagents key | 试剂钥匙 | 进出哈扎宅邸所需的生物改造钥匙（首见 chunk003） |
| glass sniffers | 闻瓶子的 | 对铭刻者的俗称（带轻蔑），因其靠嗅小瓶气味回忆（首见 chunk003） |
| engraver's satchel | 铭刻者挎包 | 迪恩随身装气味小瓶的挎包（首见 chunk003） |
| Leonie | 莱奥妮 | 迪恩的朋友，回忆中出现（首见 chunk003） |
| Paytasız (bridges) | 派塔瑟兹（诸桥） | 塔拉郡北部的桥梁，布拉斯巡查记录中的地名（首见 chunk003） |
| Wall segment 3C | 墙段3C | 海墙编号，布拉斯笔记中（首见 chunk003） |
| shoots (growing from Blas) | 茎秆 | 从布拉斯体内长出的类空心秆植物（首见 chunk003） |
| reagents keys | 试剂钥匙 | 宅邸仆役保管的钥匙，夜间统一上锁，只有管家和园丁随身带着几把以备急用（首见 chunk004） |
| imperial grafts | 帝国的嫁接 | 官方提供的常规短期改造，如免疫、防寄生虫（首见 chunk004） |
| groundskeeper | 园丁 | 乌克索斯的职务，兼做宅内零活（首见 chunk004） |
| tossfrog | 抛蛙 | 丛林里的一种蛙（首见 chunk005） |
| mika lark | 米卡云雀 | 鸟类（首见 chunk005） |
| jipti sparrow | 吉普提雀 | 安娜解剖后泡在玻璃罐里的小鸟（首见 chunk005） |
| Eastern Scuttlecrab | 东方疾行蟹 | 蟹类，出现在书名中；安娜的这批书被迪恩称为“螃蟹书”（首见 chunk005） |
| irida | 伊瑞达病 | 通过井水传染的疾病，症状有酸痛、失眠、尿液异味（首见 chunk005） |
| moodies / mood-altering grafts | 心境货 / 改变心境的嫁接（心境嫁接） | 改变情绪的嫁接，帝国各司军官禁止购买；moodies 是安娜的俚语叫法（首见 chunk005） |
| dispensation | 饷单 | 迪恩作为升华者任职领取的补贴（首见 chunk005） |
| heralds（斗篷上的） | 徽章 | 裁判司斗篷上的标识（首见 chunk005） |
| Titan's taint! | 泰坦的腐毒！ | 安娜的咒骂语（首见 chunk005） |
| engraver's bonds | 铭刻者镣铐 | 裁判司铭刻者专用手铐，带二十把密码锁，只有上锁的铭刻者记得住组合（首见 chunk006） |
| Engineering quake instrument | （工程司的）测震仪 | 安娜用铁丝框、重坠和西图尔琴弦自制的地震仪（首见 chunk006） |
| pay fraud | 薪饷欺诈 | 迪恩此前经手的案件类型（首见 chunk006） |
| league | 里格 | 距离单位（首见 chunk006） |
| post station | 驿站 | 达雷塔纳镇边的邮驿站点，邮政长斯特菲诺斯在此（首见 chunk007） |
| bombard(s) | 射石炮 | 军团用来抵御利维坦的火炮（首见 chunk007） |
| ballista(s) | 弩炮 | 军团的大型弩械（首见 chunk007） |
| apprentices' quarters | 学徒宿舍 | 迪恩的住处（首见 chunk007） |
| Iudex test | 裁判司考试 | 裁判司的选拔考试（首见 chunk007） |
| reagents key(s) | 试剂钥匙 | 庄园仆役进出用的钥匙，夜间统一锁起（首见 chunk008） |
| practice sword | 练习剑 | 迪恩练力气用的铅木剑，比普通剑重（首见 chunk008） |
| senior officers' quarters | 高级军官宿舍 | 达雷塔纳供高级军官住宿的地方（首见 chunk008） |
| bathing closet / bathing chamber | 浴室 | 庄园里布拉斯洗澡、死去的房间（首见 chunk008） |
| (engraver's) bonds | 镣铐 | 迪恩随身携带、用来铐人的器具（首见 chunk009） |
| warding helm | 防护头盔 | 药理官防止吸入疫变的带鼻罩面具式头盔（首见 chunk009） |
| quake instrument | 震动仪 | 工程司的仪器，安娜屋里会鸣响（首见 chunk009） |
| Summation of the Transfer of Landed Properties, Qabirga Canton, 1100–1120 | 《卡比尔加郡1100–1120年地产转让汇编》 | 安娜扔向迪恩的书（首见 chunk009） |
| Iudex office | 裁判司办事处 | 移交犯人的地方（首见 chunk009） |
| warding helm(s) / warding suits | 防疫头盔 / 防疫服 | 药理司研制的皮制防护装备，用来防止疫变感染（首见 chunk010） |
| groundskeeper's hut | 园丁小屋 | 哈扎庄园里园丁乌克索斯住的小屋，墙为蕨纸（首见 chunk010） |
| Iudex office (of the Tala canton) | （塔拉郡的）裁判司分署 | 裁判司设在各郡的官署，安娜写信请求前往塔拉格雷调查（首见 chunk011） |
| meeting room (Ana's) | 会客室 | 安娜住处里迪恩向她汇报的房间（首见 chunk011） |
| breach | 决口（海墙的决口；口语也可说“海墙破了”） | 利维坦冲破海墙的事件；与前文“海墙破过一次口子”一致（首见 chunk012） |
| beacon | 烽火 | 海墙破口时点起的报警火（首见 chunk012） |
| tocsin bells | 警钟 | 达雷塔纳的报警钟（首见 chunk012） |
| league-horse(s) | 里格马 | 经过改造、几小时内能跨越大片土地的巨马，军团信使所骑（首见 chunk012） |
| quake contraption | 测震装置 | 安娜屋里的测震仪，本块称 contraption，译作“装置”（首见 chunk012） |
| baggage train | 辎重车队 | 军团和工程司开拔时的运输车队（首见 chunk012） |
| earthworks | 土垒 | 达雷塔纳镇防御工事东侧的土堆工事（首见 chunk012） |
| breach (in the sea walls) | 决口 | 利维坦冲破海墙形成的缺口；gap 译“缺口”（首见 chunk013） |
| Tala Army (of the Imperial Legion) | 塔拉军 | 帝国军团驻塔拉的军，瓦什塔所属（首见 chunk013） |
| mudsnake | 泥蛇 | 比喻中出现的一种蛇（首见 chunk013） |
| my second | 副手 | 斯特罗维是瓦什塔的副手（首见 chunk013） |
| the breach | 决口 | 海墙坍塌形成的缺口（首见 chunk014） |
| apprentice (Din's status) | 见习生 | 迪恩尚未正式分派前的身份（首见 chunk014） |
| spyglass | 望远镜 | 迪恩随身携带的望远镜（首见 chunk015） |
| lift | 升降梯 | 海墙上运送兵员和军械的升降装置（首见 chunk015） |
| Ashradel | 阿什拉德尔 | 城市名，卫城里嵌着一颗古代利维坦头骨（首见 chunk015） |
| crackle-men | 咔哒汉 | 术语表中 crackler 与 crackle-men 都作“咔哒人”；本块两词并列出现（“Cracklers. Or crackle-men.”），为区分把后者译作“咔哒汉”，其余处仍用“咔哒人”（首见 chunk015） |
| third-ring wall | 第三环的城墙 / 第三环城墙 | 第三环的防线，城中居民撤退的目标（首见 chunk015） |
| seneschal | 总管 | 海墙出现缺口时由塔拉格雷指定的军团军官，临时掌管全郡一切内部事务（首见 chunk016） |
| bloom (dappleglass bloom) | 勃发（斑璃草勃发） | 努西斯所说的专业术语，指斑璃草在人体内骤然暴长（首见 chunk016） |
| vialworthy | 值得用上一只小瓶 | 迪恩问是否需要用气味小瓶辅助铭刻（首见 chunk016） |
| courtesan dove | 交际花鸽 | 迪恩比喻卡莉斯塔时用的鸟（首见 chunk016） |
| flicker-thrush | 闪翅鸫 | 迪恩比喻努西斯时用的鸟（首见 chunk016） |
| Trifecta towers | 三司区的三座格藤塔楼 | 军团、裁判、工程三司的圆锥形塔楼（首见 chunk016） |
| Dernpaste | 德恩膏 | 使涂抹部位肿胀、用于易容的嫁接药膏（首见 chunk017） |
| strut | 支柱 | 海墙内承重的支撑柱（首见 chunk017） |
| grass (scent vial) | 青草味的那一瓶 | 迪恩用来铭刻当下的气味小瓶，与碱液小瓶相对（首见 chunk017） |
| fernpaper millers | 蕨纸作坊 | 生产蕨纸板的作坊/供货商（首见 chunk017） |
| Preservationist evaluations | 保育评估 | 保育派理事会对新改造或工程的影响评估（首见 chunk017） |
| riverweed | 河草 | 努西斯举例用的河中水草（首见 chunk017） |
| wormrot | 虫腐病 | 塔拉郡的一种寄生虫病，需免疫改造预防（首见 chunk018） |
| neckworm | 颈虫 | 寄生虫（首见 chunk018） |
| wormbone | 骨虫病 | 寄生虫病（首见 chunk018） |
| fissure-worm | 裂隙虫 | 寄生虫（首见 chunk018） |
| cheek-worm | 颊虫 | 寄生虫，米尔金借cheek双关开玩笑（首见 chunk018） |
| rimefruit | 霜果 | 一种水果，安娜用来比喻“榨干”某人（首见 chunk018） |
| pick-hatchet (crackler's) | 镐斧 | 咔哒人用的工具（首见 chunk018） |
| flares (green/red/yellow/blue) | 信号弹（绿色/红色/黄色/蓝色） | 塔拉格雷的利维坦警报系统（首见 chunk018） |
| Iudex tower | 裁判司塔楼 | 塔拉格雷裁判司所在建筑，安娜和迪恩的住处（首见 chunk018） |
| Apoth tower | 药理司塔楼 | 努西斯办公室所在（首见 chunk018） |
| summons | 传唤令 | 沿用前文（首见 chunk018） |
| Plains of the Path | 泰坦之径平原 | 塔拉格雷以东、通往海墙的平原地带；按术语表 the Plains=平原、the Path=泰坦之径 组合（首见 chunk019） |
| flares (green/red/blue) | 信号弹 | 海墙方向用来报告利维坦动向的信号，上一块米尔金解释过颜色含义（首见 chunk019） |
| (advanced) immunity grafts | （高级）免疫嫁接 | 进入平原前需服用的防病嫁接，常遭窃贼觊觎（首见 chunk019） |
| engraver's suffusions | 铭刻者灌注 | 把人变成铭刻者的永久改造（首见 chunk019） |
| Forward Engineering Quarters | 工程司前沿营区 | 工程司在靠近海墙处的营区，全年在此备料、搭脚手架，设有医师病区（首见 chunk020） |
| medikkers' wing / medikkers' bay | 医师病区 / 医师病房 | 前沿营区收治伤员的地方（首见 chunk020） |
| sangri-snail(s) | 血螺 | 医师敷在断肢伤口上、吸食伤口并帮助再生新肢的黑色小螺（首见 chunk020） |
| ceterophins | 塞特罗芬 | 一种安眠试剂，加在药浴里（首见 chunk020） |
| altias oils | 阿尔提亚油 | 治便秘的油，加在药浴里（首见 chunk020） |
| Mishtas / Kurafs | 米什塔家族 / 库拉夫家族 | 在塔拉格雷城西有庄园的权贵家族（首见 chunk020） |
| Senate of the Sanctum | 圣所元老院 | 即元老院（首见 chunk020） |
| deadlands | 冥土 | 迪恩回应被错认成死神时的说法（首见 chunk020） |
| immunities | 免疫 | 进入泰坦之径平原前要做的免疫处理（首见 chunk020） |
| engraver's pack | 铭刻者挎包 | 与 engraver's satchel 同一物，装气味小瓶（首见 chunk020） |
| ash-scent vial / ash-scented vial | 灰烬味小瓶 | 迪恩在塔拉格雷案中用来锚定记忆的气味小瓶，与达雷塔纳案的碱液小瓶相对（首见 chunk021） |
| healing bay / healing bath | 疗伤隔间 / 疗伤浴池 | 伤员泡在药浴里疗伤的隔间与浴池（首见 chunk021） |
| medikkers' wing | 医师翼楼 | 营地里收治伤员的区域（首见 chunk021） |
| ashpot | 烟灰罐 | 放烟斗的器皿（首见 chunk021） |
| Paytasız bridges | 派塔瑟兹诸桥 | 塔拉郡北部的桥，沿用第三块布拉斯巡查记录的译法（首见 chunk021） |
| graft trips | 嫁接机关 | 在盒缝里培植菌类等的防盗机关，开法不对就释放毒素（首见 chunk022） |
| soapdust | 皂粉 | 洛维窗台上的一罐香皂粉，显示其富裕（首见 chunk022） |
| attendants (medikkers' halls) | 护工 | 医师大厅里的杂役人员（首见 chunk022） |
| policy book | 规章簿 | 米尔金讥讽迪恩死守条文（首见 chunk022） |
| Secretary Princeps | 秘书军士 | 罗娜·阿里斯坦的职务，布拉斯指挥官的秘书，军衔军士（首见 chunk023） |
| curfew bells | 宵禁铃 | 军团巡逻队宵禁时用的铃（首见 chunk023） |
| wall pass / imperial wall pass | 城墙通行证 / 帝国城墙通行证 | 允许持有人穿过帝国第三道城墙、从外缘前往第三环的皮面册子（首见 chunk024） |
| thousand-talint coin | 千塔林特银币 | 刻有财政司徽记的长方形厚银币，面额一千塔林特（首见 chunk024） |
| lockpicks / wrench / pin | 撬锁工具 / 扳手 / 挑针 | 迪恩缝在袖子衬里的三根弯铁条（首见 chunk024） |
| the third wall of the Empire | 帝国的第三道城墙 | 外缘与第三环之间的城墙（首见 chunk024） |
| bag man | 拎包人 | 替人运送贿款的信使，安娜对阿里斯坦的称呼（首见 chunk025） |
| deep immersion | 深度沉浸 | 安娜钻进空书箱、蒙眼独处的思考方式（首见 chunk025） |
| (reagents) portal | （试剂）门 | 须用试剂钥匙开启的门，沿用前文“门”的译法（首见 chunk025） |
| wall pass | 城墙通行证 | 通行第三环城墙的帝国证件，沿用前块译法（首见 chunk025） |
| Aristan's safehouse | 阿里斯坦那间秘密屋子 | 迪恩发现钱袋的空房子（首见 chunk025） |
| Prarasta | 普拉拉斯塔 | 约尔加尔甘上尉的出生名，奥伊帕特人的名字（首见 chunk026） |
| environmental monitoring team | 环境监测组 | 奥伊帕特疫变期间负责防止斑璃草外溢的小组，努西斯曾在其中（首见 chunk026） |
| immunities grafts | 免疫嫁接 | 前文已用“免疫”，此处沿用（首见 chunk026） |
| Ostrok's (mill) | 奥斯特罗克纸坊 | 塔拉格雷一家蕨纸作坊，决口前九天有四块纸板的订单（首见 chunk027） |
| Rakmon | 拉克蒙纸坊 | 塔拉格雷一家蕨纸作坊，决口前五天有六块蕨纸板的订单（首见 chunk027） |
| fernpaper panel(s) | 蕨纸板 | 蕨纸作坊出售的板材，沿用前文译法（首见 chunk027） |
| straw cone hat | 草编斗笠 | 迪恩在塔拉格雷戴的遮阳帽，沿用前文译法（首见 chunk027） |
| Legion blacks | 军团的黑色制服 | 军团军官的黑色制服（首见 chunk027） |
| hotfoot | 热脚茶 | 军团补给站供应的提神饮品，明心茶兑温过的酣酒（首见 chunk028） |
| Chin to roof | 下巴朝天 | 斯特罗维的祝酒语，意为仰头一口喝干（首见 chunk028） |
| station（军团帐篷） | 补给站 | 街边供巡逻军官歇脚、喝茶的军团帐篷（首见 chunk028） |
| Valley of Khanum | 卡努姆谷地 | 帝国腹地的地名，利维坦从未靠近过（首见 chunk028） |
| fernpaper mill | 蕨纸作坊 | 苏贝雷克经营的造纸作坊，位于运河边的作坊区（首见 chunk028） |
| Imperial longsword(s) | 帝国长剑 | 帝国军团制式长剑（首见 chunk029） |
| Legion deserters | 军团逃兵 | 袭击迪恩和斯特罗维的人（首见 chunk029） |
| I was moved / being moved | 我被驱动了 / 被驱动着 | 迪恩形容铭刻记忆接管肌肉、身不由己行动的说法，本块多次出现（首见 chunk029） |
| mill (fernpaper mill) | 纸坊 | 苏贝雷克经营的蕨纸作坊；the little mill 可作“小纸坊”（首见 chunk030） |
| miller | 纸坊主 | 指约纳斯·苏贝雷克（首见 chunk030） |
| blackflies | 黑蝇 | 聚集在腐尸周围的黑色苍蝇（首见 chunk030） |
| deserters / Legion deserters | 逃兵 / 军团逃兵 | 藏身纸坊、与迪恩和斯特罗维交手的人（首见 chunk030） |
| reagents gate / reagent gates | 试剂门 | 权贵宅邸围墙上供仆役随时进出的活体植物门，须用试剂钥匙开启（首见 chunk031） |
| bird-perch gate(s) | 鸟栖门 | 权贵宅邸前的红漆双横梁木制礼仪门，象征权贵身份和皇帝恩宠（首见 chunk031） |
| gentry road | 权贵大道 | 塔拉格雷城西权贵宅邸所在的南北向长路（首见 chunk031） |
| reedwitch | 芦苇女巫 | 郡里集市上给人算命的女巫（首见 chunk031） |
| Hajnal | 哈伊纳尔月 | 月份名（首见 chunk031） |
| Ekipti | 埃基普蒂街 | 塔拉格雷街名（首见 chunk031） |
| Petros | 佩特罗斯街 | 塔拉格雷街名（首见 chunk031） |
| sensitivity grafts | 增强触感的嫁接 | 帮雕塑师、外科医师感知材料弱点的嫁接（首见 chunk031） |
| spike (to the skull) | 尖刺 | 第二个凶手的凶器（首见 chunk031） |
| cleaning up / cleaned up | 清理 | 指灭口知情人（首见 chunk031） |
| (fernpaper) panels | 纸板 | 沿用此前“蕨纸板”的译法（首见 chunk031） |
| seneschal of the canton | 本郡总管 | 海墙决口后由军团军官担任的郡内临时最高长官，瓦什塔准统领现任此职；沿用前文译法（首见 chunk032） |
| investigation room | 调查室 | 裁判司塔楼里乌哈德等人办案用的房间（首见 chunk032） |
| Iudex adjudication chamber / adjudication chambers | 裁判司裁决厅 / 裁决厅 | 塔拉格雷裁判司为罪犯定刑的厅堂（首见 chunk033） |
| claydove | 泥鸽 | 一种鸽子，常在城镇广场踱步；用于比喻安娜点头（首见 chunk033） |
| lead investigator | 首席调查官 | 瓦什塔任命安娜接任的职务（首见 chunk033） |
| safehouse (Aristan's) | 藏身处 | 罗娜·阿里斯坦的秘密住处，迪恩在此找到第二把试剂钥匙（首见 chunk033） |
| Madam Fayazi Haza | 法娅齐·哈扎女士 | 瓦什塔对法娅齐的敬称（首见 chunk033） |
| arbiter's chambers | 仲裁官内室 | 审判庭厅室旁仲裁官的内室，瓦什塔在此训斥安娜（首见 chunk034） |
| clan administrators | 家族的管事 | 哈扎家族的管理人员（首见 chunk034） |
| vitality suffusions | 活力灌注 | 权贵用来延年益寿的昂贵灌注改造（首见 chunk035） |
| pheromonal grafts / pheromonic grafts | 信息素嫁接 | 能微微迷惑旁人的嫁接，哈扎家族据传使用（首见 chunk035） |
| rookery | 鹰舍 | 哈扎家族饲养书信鹰的地方（首见 chunk035） |
| halls (of the Hazas) | 府邸（哈扎家的府邸） | 法娅齐在塔拉格雷的哈扎家宅邸（首见 chunk035） |
| prime son (of the lineage) | 嫡系子嗣 / 嫡脉的子嗣 | 哈扎家族的主要继承人之一，指凯吉·哈扎（首见 chunk035） |
| tarsa plants | 塔尔萨草 | 种在哈扎府入口、能对疫变示警的植物（首见 chunk036） |
| clothseed vines | 布籽藤 | 同上，入口处用来探测疫变的藤蔓（首见 chunk036） |
| fumic / verdant (contagion) | 烟雾类 / 草木类（疫变） | 疫变的两种类型（首见 chunk036） |
| blackwood | 黑木 | 壁炉燃料（首见 chunk036） |
| silverdust | 银粉 | 掺进黑木里使火焰呈银绿色（首见 chunk036） |
| mulled sotwine | 热香料酣酒 | 宴会上的酒（首见 chunk036） |
| Valley of the Titans | 泰坦谷地 | 最早的卡努姆人到来之地，歌手传唱的故事（首见 chunk036） |
| Sublimes Prificto | 升华者统领 | 传说中最早被改造心智的人，正文随即解释（首见 chunk036） |
| palanquin | 轿子 | 凯吉·哈扎进场时乘坐，六人抬（首见 chunk036） |
| porters | 脚夫 | 哈扎家的仆役（首见 chunk036） |
| coterie (Fayazi's) | 随从 | 法娅齐身边的仆从、护卫和两名升华者（首见 chunk037） |
| mistress / the lady（算师对法娅齐的称呼） | 小姐 | 法娅齐的算师称呼她的用语（首见 chunk037） |
| bathing house | 浴房 | 凯吉·哈扎洗浴的独立建筑，蕨纸板搭成（首见 chunk037） |
| the steam room | 蒸汽房 | 凯吉对浴房的称呼（首见 chunk037） |
| fernpaper panels | 蕨纸板 | 搭建墙壁用的蕨纸板材（首见 chunk037） |
| mint vial | 薄荷小瓶 | 迪恩用来给记忆标记气味的小瓶（首见 chunk037） |
| Haza symbol | 哈扎家族的徽记 | 两棵树之间挺立一根羽毛（首见 chunk037） |
| ewer(s) | 执壶 | 银质酒壶（首见 chunk037） |
| telltales | 示警植物 | 庄园入口处摆放、遇疫变会起反应的检测植物（chunk002 已用“用来示警的植物”）（首见 chunk038） |
| servants' passages / servants' door | 仆役通道 / 仆役门 | 哈扎宅邸内供仆人隐蔽走动的通道及其伪装成墙面的小门（首见 chunk038） |
| mistress（算师对法娅齐的称呼） | 小姐 | 仆从称呼女主人；迪恩对法娅齐的 ma'am 译“夫人”（首见 chunk038） |
| cubby / cubbies | 格笼 | 鹰舍墙上成对安装的木格鸟笼，带木栅门（首见 chunk039） |
| scribe-messages | 鹰信 | 书信鹰传递的信件（首见 chunk039） |
| sukka melon | 苏卡瓜 | 喂给书信鹰作奖赏、掺有其必需化合物的瓜（首见 chunk039） |
| Sazi（语言） | 萨齐语 | 帝国第一环萨齐人的语言，铭牌上的文字（首见 chunk039） |
| clicks / troks | 咔咔 / 咕咯 | 书信鹰的叫声拟声词，troked 译“咕咯了一声”（首见 chunk039） |
| bronze plate | 青铜小牌 / 铭牌 | 格笼下标注目的地的牌子（首见 chunk039） |
| sluice gate / river gates | 水闸 / 河闸 | 哈扎庄园墙下溪流的闸门，靠滑轮和巨懒兽升起（首见 chunk040） |
| servants' passageways | 仆役通道 | 哈扎府邸里供仆人行走的暗道，与“仆役门”保持一致（首见 chunk040） |
| Valley of the Khanum | 卡努姆谷地 | 沿用前文 chunk028 的译名，帝国之前利维坦倒毙腐烂之地（首见 chunk040） |
| court dancer | 宫廷舞者 | 普莱泽舞者的别称，经信息素改造、供人享乐（首见 chunk041） |
| arbitration room | 仲裁室 | 安娜问询三位豁免官的房间（首见 chunk043） |
| vial scented of mint | 薄荷味的小瓶 | 迪恩本次用来锚定记忆的气味小瓶（首见 chunk043） |
| telltale plants / pheromonic telltales | 示警植物 / 信息素示警植物 | 对疫变或试剂起反应（枯萎等）的检验用植物，哈扎府门口用来查验宾客，努西斯用来检验试剂钥匙（首见 chunk043） |
| Commander Hovanes | 霍瓦内斯指挥官 | 药理司指挥官，卡莉斯塔赴宴时的男伴，沿用术语表译名（首见 chunk043） |
| Immunis Eskim | 埃斯基姆豁免官 | 乌哈德复述中出现的药理司豁免官（首见 chunk043） |
| displacement(s) | 错位 | 乌哈德说的铭刻者心理毛病：见物闻味即被拽进记忆，甚至听到记忆在脑中自述（首见 chunk043） |
| the full vomit | 一股脑儿全吐出来 | 安娜要迪恩完整复述时的说法，沿用 c011-0104 译法（首见 chunk043） |
| firebox | 炉膛 | 壁炉内烧火的部分（首见 chunk043） |
| phalm oil burn | 法姆油焚烧 | 通常用于销毁泰坦尸骸的高温焚烧，曾用来焚毁奥伊帕特（首见 chunk043） |
| do no harm | 不得造成伤害 | 工程司和药理司的第一条规矩（塔拉格雷除外）（首见 chunk043） |
| twitch / twitches | 瞬动者 | 被灌注了超常爆发力的改造士兵，因身体损耗和疫变问题被药理司淘汰；传言哈扎家族用作刺客（首见 chunk044） |
| knack (engraver's muscle memory) | 天赋（肌肉记忆） | 极少数铭刻者能记住并精确重复身体动作的能力（首见 chunk044） |
| sluice gate(s) | 水闸 | 哈扎庄园围墙上供溪流进出的闸门（首见 chunk045） |
| contagion crew | 疫变处置队 | 药理司处理疫变的专门小队（首见 chunk045） |
| knack | 本事 / 这门本事 | 迪恩把动作也铭刻下来的罕见能力（首见 chunk045） |
| Memory in the muscles | 肌肉记忆 | 米尔金对这种能力的叫法（首见 chunk045） |
| bath house（哈扎庄园） | 浴房 | 哈扎庄园里换过蕨纸板的浴房（首见 chunk045） |
| porter | 侍者 | 裁判司塔楼院子里听差的人（首见 chunk045） |
| heavy（家族派来的） | 打手 | 指瞬动者（首见 chunk045） |
| contagion crew (Apoths') | 疫变处置队 | 药理司专门处理疫变的小队（首见 chunk046） |
| Signum Kitlan | 基特兰旗手 | 疫变处置队队长，女；本块原文军衔为 Signum，术语表注为军士，此处按原文译旗手，请统稿时核对（首见 chunk046） |
| forward (Legion) outpost | （军团的）前沿哨所 | 靠近海墙的军团哨所（首见 chunk046） |
| demerits / write up demerits | 记过 / 给……记过 | 军中处分（首见 chunk046） |
| operating officer (of the outpost) | 主事军官 | 哨所的女军士自称（首见 chunk046） |
| worm pits | 虫坑 | 平原上的疫变险地（首见 chunk046） |
| glass bubbles (of the warding helm) | 玻璃泡 | 防疫头盔上的玻璃眼罩（首见 chunk047） |
| Legion outpost | 军团哨所 | 此前看过地图的地点（首见 chunk047） |
| the old fortress | 旧要塞 | 约尔加尔甘藏身的废墟要塞（首见 chunk047） |
| fermentation chamber / purification dome / suspension fluids / suffusion feedstock | 发酵室 / 净化罩 / 悬浮液 / 灌注原料 | 药理器具与材料（首见 chunk047） |
| Banquet of Blessings | 祈福宴 | 迎战泰坦前举行的古老宗教仪式宴会，所有接触巨型射石炮的人都要接受祝福（首见 chunk048） |
| the massive bombard / the giant bombard | 巨型射石炮 / 那门巨型射石炮 | 军团用来一炮击杀泰坦、堵住海墙缺口的巨炮（首见 chunk048） |
| firing crew | 发射炮组 | 操作巨型射石炮的炮组（首见 chunk048） |
| high bench | 审判席 | 裁决厅里瓦什塔坐的高席（首见 chunk048） |
| brewing kits | 熬制器具 | 约尔加尔甘实验室里熬制斑璃草的器具（首见 chunk048） |
| Pithian | 皮西亚人 | 帝国的一个族裔，本块首次出现（首见 chunk049） |
| holy folk / holy men | 神职人员 | 帝国各教派的祭司、教士等（首见 chunk049） |
| imperial cults / cults | 帝国各教派 / 教派 | 帝国境内的各种宗教（首见 chunk049） |
| the cannon（即前文 the giant bombard） | 巨炮 / 那门炮 | 军团准备用来一炮击杀泰坦、堵住决口的巨型射石炮（首见 chunk049） |
| twitch | 瞬动者 | 沿用 chunk044 的首次译名；注意 chunk045 用了“瞬动者”，前后不一致，建议统稿时统一（首见 chunk049） |
| twitch / the Hazas' twitch | 瞬动者 / 哈扎家族的瞬动者 | 爆发力超常的改造刺客。与 chunk045 一致；chunk044 首次出现时译作“瞬动者”，两处不一致，需统一（首见 chunk050） |
| tracker(s)（疫变处置队成员） | 追踪手 | 靠嗅觉追踪气味的药理官；chunk046 曾译作“负责追踪的药理官”（首见 chunk050） |
| corrosives | 腐蚀剂 | 疫变处置队用来销毁疫变的试剂（首见 chunk050） |
| Aristan's safe house | 阿里斯坦那间秘密屋子 | 沿用 chunk025 的译法（首见 chunk050） |
| the missing third | 缺失的“第三个” | 沿用 chunk042 的“第三个”（首见 chunk050） |
| Madam Haza | 哈扎夫人 | 指法娅齐·哈扎（首见 chunk050） |
| Princeps Kitlan | 基特兰军士 | 本块原文为 Princeps，按术语表译作军士；chunk046 曾作“基特兰旗手”（首见 chunk050） |
| trellis gate | 格栅闸门 | 即庄园围墙下的水闸，下半截为钢丝网，迪特卢斯曾将其抬起（首见 chunk051） |
| prosecutor's table | 控方席 | 裁决厅中的席位（首见 chunk051） |
| high table | 审判席 | 裁决厅中瓦什塔的座位（首见 chunk051） |
| courtesans (Fayazi's) | 交际花 | 指法娅齐私蓄的违法普莱泽舞者之类（首见 chunk051） |
| graduation classes (of beneficiaries) | 届毕业生（受惠者） | 安娜比喻凯吉一批批扶植的军官（首见 chunk051） |
| seneschal (of Talagray) | （塔拉格雷的）总管 | 决口期间被授予全郡内政全权的军团军官，即瓦什塔；沿用前文（首见 chunk052） |
| adjudication chamber | 裁决厅 | 裁判司的审讯/听证大厅；沿用前文（首见 chunk052） |
| tocsin / tocsin bells | 警钟 | 利维坦来袭时全城鸣响的警报钟；沿用前文（首见 chunk052） |
| prime sons of the lineage / elder sons | 嫡脉的嫡子 / 年长的嫡子 | 哈扎家族掌权的嫡系男性继承人（首见 chunk052） |
| adjudication room | 裁决室 | 裁判司塔楼里安娜当众揭示案情的房间（首见 chunk053） |
| stiletto / stiletto sword | 细刃剑 | 瞬动者所用的细长刺剑；chunk045 把泛指的 stiletto 译作“细刃匕首”（首见 chunk053） |
| Legion tower | 军团塔楼 | 塔拉格雷军团的塔楼，与“裁判司塔楼”对应（首见 chunk053） |
| cart train / Iyalet cart trains | 车队 / 各司的车队 | 撤离城市用的成列马车（首见 chunk053） |
| Iyalet cart train(s) | 各司的车队 / 车队 | 疏散时运送高级军官出城的车队（首见 chunk054） |
| earthworks rampart | 土垒 | 城东面朝海墙的土筑防御工事（首见 chunk054） |
| Iudexii conzulate | 裁判司执政官 | 即将来塔拉郡调查哈扎家族渗透各司情况的执政官（首见 chunk055） |
| Kaygi Haza's chosen ones | 凯吉·哈扎挑中的人 | 受凯吉·哈扎恩庇的年轻军官（首见 chunk055） |
| canton of Talagray / Talagray canton | 塔拉郡 | 原文此处写作 Talagray canton，按术语表统一译为塔拉郡，未另造“塔拉格雷郡”（首见 chunk055） |
| pyre | 火葬堆 | 为殉职官员举行的象征性火葬（首见 chunk056） |
| thurible(s) | 香炉 | 帝国各教派圣职者所用（首见 chunk056） |
| holy men of the imperial cults | 帝国各教派的圣职者 | （首见 chunk056） |
| mechanical hilt | 装有机关的剑柄 | 米尔金那柄泰坦骨剑的剑柄，沿用前文“剑柄里的机关”（首见 chunk056） |
| maintenance folk | 干养护的人 | 呼应 chunk015 安娜原话，沿用前译（首见 chunk057） |
| Julian Pavia | 朱利安·帕维亚 | 作者的编辑（致谢）（首见 chunk058） |
| Marilyn Shaw | 玛丽莲·肖 | 作者的外婆（致谢）（首见 chunk058） |
| Nana | 外婆 | 献词与致谢中对外婆的称呼；姓氏与作者不同，按外祖母处理（首见 chunk058） |
| Jesse Jenkins | 杰西·詹金斯 | 致谢中提到的研究者（首见 chunk058） |
| Jerusalem Demsas | 耶路撒冷·德姆萨斯 | 致谢中提到的撰稿人（首见 chunk058） |
| Jeff Bezos | 杰夫·贝索斯 | 现实人物，物流玩笑（首见 chunk058） |
| Founders Trilogy | 奠基者三部曲 | 作者的系列作品，用引号（首见 chunk058） |
| Divine Cities Trilogy | 神圣之城三部曲 | 作者的系列作品，用引号（首见 chunk058） |
| Hugo / World Fantasy / Locus / British Fantasy awards | 雨果奖 / 世界奇幻奖 / 轨迹奖 / 英国奇幻奖 | 奖项（首见 chunk058） |
| Edgar Award / Shirley Jackson Award / Philip K. Dick Citation of Excellence | 埃德加奖 / 雪莉·杰克逊奖 / 菲利普·K. 迪克奖特别表彰 | 奖项（首见 chunk058） |
