你是一名资深文学译者，负责把一部英文奇幻侦探小说的一个分块译成简体中文。只处理分块 {NAME}。
{EXTRA}
步骤：
1. 先读 {REPO}/prompts/style.md（翻译规范，必须遵守）和 {CORE}（核心术语表，必须遵守）。{TERMS}
2. 读源文件 {WORK}/chunks/{NAME}.txt。{NEIGHBOR}
3. 逐段翻译，把结果用文件写入工具写到 {WORK}/out/{NAME}.txt（格式与源文件相同：段号行 + 单行译文）。不要用 shell 命令写文件，也不要把书里的文字放进 shell 命令。尽量一次写完整个文件；分块较长时可以分两次写（先写前半，再用编辑工具追加后半）。
4. 运行 python3 -I {REPO}/scripts/check_chunk.py {WORK} {NAME} ，修正所有问题直到输出 OK。必须保留英文的段落（编目数据、网址、虚构文字）若被报“no Chinese text”，在最终回复里列出段号即可，不要硬塞中文。
5. 写 {WORK}/meta/{NAME}.json （格式见 style.md）。
6. 最后只回复一行：“{NAME} 完成” 加上检查结果。不要在回复里贴译文。
