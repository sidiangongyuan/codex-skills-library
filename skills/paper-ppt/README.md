# paper-ppt

一个 Claude Code skill：把论文做成可编辑的研究报告 PPT（.pptx）。

- 自己的论文或综述，从 LaTeX 源码做；别人的论文，从 PDF 做。
- 默认是朴素的学术讲稿风格：白底、短标题、一张大图、几条要点、一种深红色做强调。也可以照着你提供的参考 PPT 的样子做。
- 中文或英文幻灯片都可以。英文幻灯片可以在标题下加一行中文，每页的红字结论也可以用中文写。
- 图和表直接取自论文。论文图里出现的每个子图，讲稿都会讲到。
- 先写清整场报告的讲解逻辑，再排每一页；每页用一句红字点出这一页的结论。
- 每页备注里写好讲稿和用时；逐步出现的内容做成分步页，不用动画。

## 安装

- **Codex**：在 [Codex Skills Library](https://github.com/sidiangongyuan/codex-skills-library) 仓库根目录运行 `python scripts/install.py --skill paper-ppt`（先加 `--dry-run` 看会复制到哪里）。`agents/openai.yaml` 是给 Codex 的显示信息。
- **Claude Code**：把 `paper-ppt` 文件夹复制到 `~/.claude/skills/`，装好后应有 `~/.claude/skills/paper-ppt/SKILL.md`（Windows 上是 `%USERPROFILE%\.claude\skills\paper-ppt\SKILL.md`）。新开一个会话，输入 `/skills`，列表里有 paper-ppt 就装好了。只给某个项目的合作者用时，放到项目里的 `.claude/skills/paper-ppt/`，随项目一起提交。
- 更新时用新版覆盖整个文件夹。

## 使用

直接说要做什么，例如“把这篇论文做成 15 分钟的组会 PPT”，或者输入 `/paper-ppt`。流程是：

1. 先读论文，再问几个论文里找不到答案的问题：听众、时长、语言（幻灯片、标题下的灰色行、红字结论、讲稿各用什么语言）、演示用的电脑和软件、用默认风格还是参考 PPT、要不要讲义版 PDF。
2. 写大纲：先用几行写清讲解逻辑（回答什么问题，分几部分，每部分怎么讲），再逐页写这一页的任务、听众此前知道什么、这页新增什么、红字结论和用时；另列子图清单和术语表。
3. 先做 3 页样张，等你确认。
4. 再做完整的一套，逐页渲染检查；构建时会提示标题过长、文字溢出、红字超过两行、裁图切到相邻子图、标注压到别的文字等问题。
5. 请一个没参与制作的审稿人分两轮审：先审逻辑、子图覆盖、红字和事实，再按五项给版式打分，按意见修改。

## 需要的软件

- Node.js 和 npm：生成 PPT。用到的 pptxgenjs 4.0.1 由 Claude 按 skill 里的 `package.json` 装在工作目录中。
- Python 3 和 Pillow
- LibreOffice、poppler-utils（pdftoppm、pdftotext、pdfseparate、pdfunite）：把 PPT 渲染成图片做检查，生成讲义版 PDF
- TeX Live（pdflatex、pdfcrop）：只在从 LaTeX 源码取图、排表时需要
- Noto Sans CJK 字体：只在预览中文页面时需要

预览用的 Carlito 字体（与 Calibri 字宽相同）已经放在 `fonts/` 里。

## 自测

在一个空目录里运行，最后生成 `out/talk.pdf` 和缩略图 `out/sheet-*.png` 就说明环境齐了。中文示例：

```
cp ~/.claude/skills/paper-ppt/package.json . && npm install
sh ~/.claude/skills/paper-ppt/scripts/render.sh . ~/.claude/skills/paper-ppt/scripts/example_build.js
```

英文示例（标题下一行中文、中文红字结论）：

```
sh ~/.claude/skills/paper-ppt/scripts/render.sh . ~/.claude/skills/paper-ppt/scripts/example_build_en.js
python3 ~/.claude/skills/paper-ppt/scripts/handout.py talk.pptx out/talk.pdf out/handout.pdf
```

## 许可

skill 自身的文件按 MIT 许可（见 `LICENSE`）；`fonts/` 里的 Carlito 字体按 SIL Open Font License（见 `fonts/OFL.txt`）。
