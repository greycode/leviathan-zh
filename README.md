# 《利维坦之影》系列中文翻译工具包

罗伯特·杰克逊·贝内特（Robert Jackson Bennett）的《利维坦之影》（Shadow of the Leviathan）系列 EPUB 中译流程，第一册《染毒之杯》（The Tainted Cup）用它做完。仓库保存三样东西，第二、三册直接复用：

1. **一致性资产**：术语表、人物性别与关系、文风规范、注解原则、排版样式。
2. **可复跑的脚本**：拆分 EPUB → 子代理并行翻译 → 校验 → 统一术语 → 加注 → 重建 EPUB。
3. **第一册的记录**：配置、分块剧情概要、注解、中文图片、踩过的坑。

产出是排版沿用原书的中文 EPUB：保留原书的 XHTML 与样式，只换文字，加一层中文阅读样式，加 Apple Books 弹窗注解，把分部页、扉页、军衔表重画成中文。

## 目录

```
README.md                本文件
CLAUDE.md                给 Claude 的工作说明（让 Claude 翻下一册时先读）
docs/
  01-workflow.md         完整流程与命令（从拿到 EPUB 到交付）
  02-lessons-learned.md  踩坑记录、关键决策、第一册遗留问题
  03-annotation-guide.md 注解原则、格式、第一册的 8 条注解
  04-typography.md       排版样式、字体、图片重绘、保留英文的地方
  05-series-bible.md     人物、关系、称呼、世界观、第一册结局状态（含剧透）
glossary/
  glossary.md            核心术语表（每个译者整读）
  book1-terms.md         第一册译者新增的约 300 个译名（已裁定），按分块筛选后给译者
  variants.json          已知错译 → 规范译法（consistency.py 用）
prompts/
  style.md               译者规范（格式、标签、文风、自检、meta）
  subagent-prompt.md     子代理任务模板（make_prompts.py 填充）
config/
  book1.json             第一册配置（分块、元数据、分部名、导航标签、图片重绘坐标）
  book-template.json     新书配置模板
scripts/                 流水线脚本（Python 3，见 docs/01-workflow.md）
assets/
  zh_reading.css         中文阅读样式（覆盖层）
  annotations/book1.json 第一册注解
  images/book1/          第一册重绘的中文图片（军衔表若下一册相同可直接复用）
books/book1/
  summaries.md           58 个分块的剧情概要（剧透）
  note-candidates.md     译者提名过的注解候选
  allow_english.txt      允许保留英文的段号
  chunk-manifest.json    分块与原书文件的对应
```

仓库里不放原书和译文正文（有版权）。原书 EPUB 和中间文件（work/）放在仓库外，或写进 .gitignore。

## 第二册快速开始

```bash
# 0. 依赖：Python 3.10+、Pillow、numpy；Noto Serif CJK 字体（重画图片用）；
#    Java + EPUBCheck（校验）；可选 playwright + Chrome（截图检查）
pip install pillow numpy

# 1. 解包原书（放在仓库外）
mkdir -p ../book2/src && unzip -q 原书.epub -d ../book2/src

# 2. 复制配置并修改（见 docs/01-workflow.md 第 2 步）
cp config/book-template.json config/book2.json

# 3. 拆分
python3 -I scripts/chunker.py --config config/book2.json --src ../book2/src --work ../book2/work

# 4. 生成每块的子代理任务（含按块筛选的已有译名）
python3 -I scripts/make_prompts.py --config config/book2.json --work ../book2/work

# 5. 让 Claude 按 CLAUDE.md 分批启动子代理翻译；随时看进度
python3 -I scripts/status.py ../book2/work

# 6. 统一术语、汇总新词、挑注解
python3 -I scripts/consistency.py ../book2/work glossary/variants.json --apply
python3 -I scripts/collect_meta.py ../book2/work terms > glossary/book2-terms.md

# 7. 重画图片、构建、校验
python3 -I scripts/make_images.py --config config/book2.json --src ../book2/src --out ../book2/work/images_zh
python3 -I scripts/build_epub.py --config config/book2.json --src ../book2/src --work ../book2/work --out ../book2/书名.epub
java -jar epubcheck.jar ../book2/书名.epub
```

细节、每一步该检查什么、子代理怎么分批，都在 [docs/01-workflow.md](docs/01-workflow.md)。
