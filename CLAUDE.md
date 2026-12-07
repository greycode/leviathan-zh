# 给 Claude 的说明

这个仓库用来把《利维坦之影》系列 EPUB 译成中文，并保持各册一致。接到“翻译第 N 册”之类的任务时：

1. 先读 docs/01-workflow.md（流程）和 docs/02-lessons-learned.md（坑）。动手前把 docs/05-series-bible.md、glossary/glossary.md 过一遍。
2. 严格走 docs/01-workflow.md 的流水线。不要走“EPUB → Markdown → Calibre 重建”那条路：它会丢掉原书排版，而保留原书排版是用户的明确要求。
3. 一个分块交给一个子代理，任务文本就是 `<work>/prompts/chunkNNN.md` 的全文。每批 10～12 个，前一批全部有输出和 meta 再开下一批。先单独跑 1～2 块试译，看过文风和术语再放量。
4. 每批结束：`status.py` 看进度；把 meta 里不同块译法冲突的新词裁定下来，写进 glossary（以及 variants.json），后面的批次才会一致。
5. 用量上限：第一册 58 块里，每连续跑约 25 个子代理就会撞一次 5 小时上限。撞上后不要重开已完成的块，用 `status.py` 找出缺输出或缺 meta 的块，限额恢复后只补这些。
6. 注解按 docs/03-annotation-guide.md：全书个位数到十几条，不剧透，书名不加注，注解里不放返回链接。
7. 排版只做 docs/04-typography.md 里的小幅调整，不改原书的大结构。
8. 构建后必须跑 EPUBCheck（`java -jar .../epubcheck.jar`；Python 包装的 `epubcheck` 命令可能不输出任何东西），再用 scripts/render_page.py 截几页看看。
9. 交付后，把这一册新定的译名、人物状态、注解和遇到的新坑写回 glossary/ 和 docs/，让下一册接着用。

用户偏好：交付只要 EPUB；注解要克制、样式要好看；行距宽松、阅读舒适，但不改大的排版。
