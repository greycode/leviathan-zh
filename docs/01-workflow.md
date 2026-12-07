# 01 完整流程

第一册的实际做法，整理成下一册可以照着走的步骤。示例目录：原书解包到 `../bookN/src`，中间文件放 `../bookN/work`，都在仓库外。

## 为什么不用 translate-book 技能的默认路线

translate-book 技能默认走 EPUB → Markdown 分块 → 翻译 → pandoc/Calibre 重建 EPUB。重建出来的是一本新排版的书，原书的 CSS、分部页、章首装饰、页码锚点都没了；而且当时环境里没装 Calibre。用户要求“保持原书的样式和格式、排版”，所以第一册改成**直接在原书 XHTML 上替换文字**：

- 每个有文字的块元素（`<p>`、`<h1>`～`<h3>`、`<li>`）是一个“段”，原页面里留占位符 `{{SEG:id}}`；
- 子代理逐段翻译，HTML 标签原样保留（`check_chunk.py` 逐段比对标签序列）；
- 构建时把译文填回占位符，复制原书其余一切，加一层中文样式。

技能里有用的部分沿用了：一块一个子代理、共享术语表、相邻块上下文、译者回报新词（meta 文件）、批次之间合并术语。

## 0. 准备

- 工具：Python 3.10+（Pillow、numpy）、`fonts-noto-cjk`（重画图片）、Java + EPUBCheck、可选 playwright + Chrome（截图）。
- 先查有没有官方中译本，有就用官方书名和译名。第一册查时（2026-12）没有简体或繁体中译本，书名自拟为《染毒之杯》。
- 解包：`unzip -q 原书.epub -d ../bookN/src`。看 `META-INF/container.xml` 找到 OPF，看 spine 顺序、每个文件是什么（封面、扉页图、目录、地图、分部页、正文、附页）。

## 1. 术语调研（翻译前做完）

```bash
python3 -I scripts/extract_text.py ../bookN/src ../bookN/work/fulltext.txt
```

第一册用过的办法：

- **专名**：统计句中大写词频（排除句首），前 300～400 个基本覆盖人名、地名、机构。
- **造词**：用 `wordfreq` 找英语里罕见的小写词（`zipf_frequency < 1.8`），再加连字符复合词（mai-lantern、shootstraw 这类）。斜体词单独统计一次，作者常用斜体标外来语。
- **定义**：对每个关键词 grep 前后各 200 字，看书里有没有解释、在哪里解释（决定要不要加注）。
- **性别**：名字后 120 字内 he/she 计数只能做参考，第一册把金克拉斯·洛维判错了（实为女性）。拿不准的不要写进性别表，让译者按原文代词译。
- 已有译名全部沿用 glossary/glossary.md 和 glossary/bookN-terms.md；新词追加到核心表，或者新建 `glossary/bookN-terms.md`（记得写进 config 的 `glossary.filtered`）。

## 2. 写配置

`cp config/book-template.json config/bookN.json`，对照 `config/book1.json` 填写：

| 字段 | 怎么填 |
|---|---|
| `chunking.skip` | 没有正文的 spine id：封面、扉页图、书内目录页、地图、分部图片页、nav |
| `chunking.groups` | 零碎的前后附页合成一块：front（推荐语、版权页、作者作品），back（献词、致谢、作者简介、广告页） |
| `chunk_extra` | 给 front/back 块的额外说明（哪些保持英文） |
| `build.title_zh` 等 | 中文书名、原书名（要和各页 `<title>` 里的写法一致）、作者、简介 |
| `build.parts` | 罗马数字 → [第X部, 部名]，用于导航、目录和分部图的 alt |
| `build.labels` | 导航/目录里非章节条目的中文名 |
| `build.toc_file` | 书内目录页文件名 |
| `build.alt_replace` / `replace_by_file` | 封面、扉页、地图等图片的 alt 文字 |
| `images.jobs` | 要重画的图片（见 04-typography.md） |

## 3. 拆分

```bash
python3 -I scripts/chunker.py --config config/bookN.json --src ../bookN/src --work ../bookN/work
```

- 每块约 19 KB 原始 XHTML（约 3000 个英文词），超过 22 KB 的章节按段落切开。第一册得到 58 块、4353 段。
- 检查：模板里不该残留未切出的正文（只剩分隔符 `—`、`| | |` 之类）。可以用 extract_text 的思路对 `work/templates/` 跑一遍可见文字。

## 4. 生成子代理任务

```bash
python3 -I scripts/make_prompts.py --config config/bookN.json --work ../bookN/work
```

得到 `work/prompts/chunkNNN.md`（完整任务）和 `work/terms/chunkNNN.md`（这块原文里出现过的已有译名）。任务会让子代理读 prompts/style.md、核心术语表、本块 terms、相邻块（前一块优先读已译文本），写 `out/chunkNNN.txt` 和 `meta/chunkNNN.json`，自己跑 check_chunk.py 直到 OK。

**每批结束后重新跑一次 make_prompts.py**：前一块的“已译文本”会变成可用的上下文，新增的术语也会进 terms 表。

## 5. 并行翻译

- **先试译**：单独跑第一章的 1～2 块，看文风、称呼、术语，必要时改 style.md / glossary，再放量。
- **批次**：每批 10～12 个子代理（Claude 的 Agent 工具后台运行，任务文本 = prompts 文件全文）。前一批的 out 和 meta 都齐了再开下一批。
- **用量**：第一册每个子代理用 75k～120k token、耗时 2～5 分钟；58 块约 550 万 token。连续跑约 25 个子代理就撞上一次 5 小时用量上限，全书撞了两次，前后分了三段时间。撞限后 `status.py` 会列出缺输出或缺 meta 的块，限额恢复后只补这些。被中断的子代理有时已经写完译文、只差 meta，这种可以只补 meta，或不补（meta 只影响术语汇总和注解候选）。
- **进度**：`python3 -I scripts/status.py ../bookN/work`

## 6. 每批之后：术语收口

```bash
python3 -I scripts/collect_meta.py ../bookN/work terms > /tmp/terms.md
```

看“需要裁定”一节：同一个词不同块译法不同（第一册有 12 个，如 twitch 被译成“瞬动者”和“瞬击者”，post station 被译成“驿站”和“邮站”）。裁定后：

1. 写进 glossary（核心表的“补充”或 bookN-terms.md），让后续批次看到；
2. 不会误伤的整词错译写进 `glossary/variants.json`，再跑 `consistency.py --apply` 回改已译的块。

第一册的教训：第一批 10 块译完就该做这一步，越晚统一，要回改的越多。

## 7. 全部译完后

```bash
python3 -I scripts/consistency.py ../bookN/work glossary/variants.json --apply
python3 -I scripts/status.py ../bookN/work     # 必须全部 OK
```

- 必须保留英文的段落（版权页编目数据、ISBN、网址、书中虚构文字）写进 `work/allow_english.txt`，status 才会显示 OK。第一册的清单见 books/book1/allow_english.txt。
- 构建一次后检查章节标题：`grep -ho '<h2[^>]*>.*</h2>' build/OEBPS/xhtml/*.xhtml`，应当是“第一章”到“第N章”各一次。build_epub.py 会把 `CHAPTER 12` 统一改成“第十二章”。

## 8. 注解

见 [03-annotation-guide.md](03-annotation-guide.md)。工具：

```bash
python3 -I scripts/collect_meta.py ../bookN/work summaries  > books/bookN/summaries.md
python3 -I scripts/collect_meta.py ../bookN/work candidates > books/bookN/note-candidates.md
python3 -I scripts/find_terms.py ../bookN/work 升华者 疫变      # 找首次出现的段号
```

注解写进 `assets/annotations/bookN.json`。

## 9. 图片、构建、校验

```bash
python3 -I scripts/make_images.py --config config/bookN.json --src ../bookN/src --out ../bookN/work/images_zh
python3 -I scripts/build_epub.py --config config/bookN.json --src ../bookN/src --work ../bookN/work \
    --out ../bookN/书名.epub --build-dir ../bookN/build
java -jar /path/to/epubcheck.jar ../bookN/书名.epub
python3 scripts/render_page.py ../bookN/build/OEBPS/xhtml/<某章>.xhtml /tmp/p.png 400 820 0
```

检查清单：

- EPUBCheck 0 错误 0 警告（第一册原书和译本都是 0/0）。
- 截图看：章首、正文行距、斜体（楷体）、注解序号、目录页、推荐语页、分部页、扉页、军衔表。
- 构建输出里 `0 missing segments`。
- 导航（nav/ncx）和书内目录全是中文。

## 10. 写回仓库

- 本册定下的新译名 → glossary/bookN-terms.md（或并入核心表），人物新状态 → glossary/glossary.md 的“第一册结束时的状态”一节和 docs/05-series-bible.md。
- 新坑 → docs/02-lessons-learned.md。
- 配置、注解、summaries、allow_english、图片 → config/、assets/、books/bookN/。
