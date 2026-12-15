# NKU-CV · 南开大学风格中文简历

[**在 Overleaf 中打开**](https://www.overleaf.com/docs?snip_uri=https%3A%2F%2Fgithub.com%2FSymbolZhang%2FNKU-CV%2Farchive%2Frefs%2Fheads%2Fmain.zip&engine=xelatex)　·　[下载源码 ZIP](https://github.com/SymbolZhang/NKU-CV/archive/refs/heads/main.zip)　·　[English](#english)

一份面向学生的非官方 XeLaTeX 简历模板。示例用一页 A4 展示教育背景、科研实践和项目经历。页眉采用南开紫和八里台主楼线稿，照片与水印都能单独关闭。

<p align="center">
  <a href="docs/preview.png"><img src="docs/preview.png" width="640" alt="NKU-CV 中文简历示例。页眉为南开大学校名、校训和主楼线稿，正文分六栏，页脚为联系方式。"></a>
</p>

## 写自己的简历

1. 点击上方的 **在 Overleaf 中打开**，创建自己的项目。若导入失败，可下载 ZIP，在 Overleaf 选择 **New project → Existing project (.zip)**。
2. 确认主文件为 [`main.tex`](main.tex)，在 **Settings → Compiler** 中选择 **XeLaTeX**。
3. 在文件开头填写个人信息和联系方式，再替换正文。示例经历和数字均为虚构，请按实际情况修改。
4. 点击 **Recompile**，检查页数和链接，再下载 PDF。

**请在私人副本中填写真实资料。** 直接修改公开仓库里的 `main.tex` 并提交会公开正文，删除后的内容也可能保留在提交历史中。

## 调整版式

| 想改什么 | 操作 |
| --- | --- |
| 证件照 | 添加 `images/photo.jpg`，建议竖版 3∶4。其他文件名可在 `\PhotoFile` 中设置。 |
| 隐藏照片框 | 在 `main.tex` 中取消 `\NKshowphotofalse` 前的注释，个人信息会自动占满行宽。 |
| 关闭水印 | 取消 `\NKwatermarkfalse` 前的注释。 |
| 学院名称 | 将 `\HeaderText` 定义里的 `\NKmotto` 换成学院名。 |
| 标题、边距和颜色 | 在 [`nku-cv.sty`](nku-cv.sty) 中调整 `\CVheading`、`geometry` 和 `NKPurple`。 |

默认页眉使用排版文字，水印为几何图形。如果你有权使用横版组合校标，可在私人副本中加入 `images/nk_logo.pdf`。模板将自动替换页眉和水印。圆章裁剪默认适配左侧圆章、右侧校名且页面大小为 554.593 × 201.502 bp 的 PDF。其他规格请调整 `\NKstamp` 中的 `trim` 参数，或关闭水印。

### 添加一段实习经历

在 `main.tex` 的末尾双栏之前插入以下内容。

```tex
\CVsection{\faBriefcase}{实习经历}
\CVentry{\textbf{单位名称}\quad 实习岗位}{2026年7月--8月}
\begin{itemize}
  \item 在这里写明你负责的工作、采取的方法和可以核实的结果。
\end{itemize}
```

## 本地编译

安装带中文支持的 TeX Live，在项目根目录运行以下命令。

```sh
latexmk -xelatex main.tex
```

模板使用 Fandol 宋体、楷体和 TeX Gyre Pagella。精简安装需要补齐 `xeCJK`、`fontspec`、`fontawesome5`、`pgf`、`enumitem`、`hyperref`、`geometry` 等宏包。主楼线稿已随模板提供，无需 Python 即可编译。若需修改线稿，可在克隆仓库后安装 ReportLab 并运行 `python tools/balitai.py`。

## English

NKU-CV is an unofficial Chinese résumé template inspired by Nankai University. [Open it in Overleaf](https://www.overleaf.com/docs?snip_uri=https%3A%2F%2Fgithub.com%2FSymbolZhang%2FNKU-CV%2Farchive%2Frefs%2Fheads%2Fmain.zip&engine=xelatex) or run `latexmk -xelatex main.tex` with a full TeX Live installation. Edit the fictional example in a private copy of `main.tex`. Add an optional portrait at `images/photo.jpg` or uncomment `\NKshowphotofalse`. To remove the watermark, uncomment `\NKwatermarkfalse`.

## 许可与致谢

本项目由社区维护，未经南开大学官方背书。原创代码、示例和主楼线稿按 [MIT 许可证](LICENSE) 发布。校名、校徽等学校标识的权利归各自权利人，本仓库未附官方校标文件。

- 版式灵感来自「不知名网友」的 [宁波大学中文简历模板](https://www.overleaf.com/latex/templates/nbu-zhu-bo-da-xue-latex-zhong-wen-jian-li-mo-ban/rwxqrsptnxtq)（页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)），以及 [SEU CV](https://www.overleaf.com/latex/templates/seu-cv-dong-nan-da-xue-latex-zhong-wen-jian-li-mo-ban/jyzpthvnbmpm) 和 [NPU CV](https://www.overleaf.com/latex/templates/npu-cv/mncqzxhvfzrx)。本项目重新实现了样式，并编写了新的示例正文。
- 校训与几何纹样参考[南开大学章程](https://xxgk.nankai.edu.cn/2024/0122/c2762a535612/page.htm)和[校徽说明](https://www.nankai.edu.cn/164/list.htm)。主楼线稿参考[南开新闻网校园建筑照片](https://news.nankai.edu.cn/zhxw/system/2012/11/13/000100054.shtml)绘制。
- 字体及 [Font Awesome 5](https://fontawesome.com/v5/license/free) 图标遵循各自许可。
