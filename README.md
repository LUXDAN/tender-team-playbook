# Tender Team Playbook

**标书读完了，明早开会，谁交什么？哪一条还缺证明？**

把招标文件交给 AI，拿回一张能派活的分工表、一张逐条响应的技术偏离表，以及一张能查到证据的参数核查表。开选型会时，用同一批条款比较方案。补遗来了，沿着编号找出哪些决定要重做。

[English guide](README.en.md) · [下载 ZIP](https://github.com/LUXDAN/tender-team-playbook/archive/refs/heads/main.zip) · [单文件手册](PLAYBOOK.md) · [试跑案例](examples/demo.md)

## 最简单的用法

保存 [PLAYBOOK.md](https://raw.githubusercontent.com/LUXDAN/tender-team-playbook/main/PLAYBOOK.md)，连同标书和补遗一起给 AI。无需手工拆出脚本。支持上传 ZIP 的助手也可以直接用完整仓库。

> 按手册做完整交付。先告诉我明早谁交什么，再把选型会画成能点的业务图。点开一个模块，要能看到对应参数、原文页和中文翻译。最后测试链接，打包给我。

## 2.0 · 一份标书，四个开会就能用的文件

|打开哪个文件|能做什么|
|---|---|
|team.xlsx|按人派活，逐条填技术偏离，拆开复合参数，追到原文和证明|
|reader.html|对着原页读中文，按人和关键词找条款，点击放大并高亮已定位文字|
|meeting.html|从图中点进方案，看上下游、原文和差距，改数量、试算净容量、保存纪要|
|desk.html|看强制项缺口，核收件和签封，复制每个人的催办清单|

**装好后，把 PDF 和补遗放进同一工作区，对 Codex 说一句话。**

> $tender-team-playbook 读完这个目录的招标文件。按原文和中文逐页对照，生成分工三表、图解选型会和负责人工作台。缺少姓名先按岗位分工。标出明早开会必须决定的三件事。

从 desk.html 进去最方便。开会时留在同一页切换模块。结束后导出进度 JSON，和原工作区一起交给 AI，告诉它“按纪要回填，另存新版”。换电脑请复制整个交付目录。

### 不用真实标书也能试

下载解压后，在项目根目录用 Python 3.10+ 运行以下两行。建议使用虚拟环境。

~~~sh
python -m pip install -r requirements.txt
python scripts/build.py demo ../tender-demo
~~~

打开 ../tender-demo/kit/desk.html，进入选型会，点“数据归档”再点 R3，看看 80 TB 要求在原文哪一行。切换到“分区处理”查看采购数量变化。演示使用虚构的英语和法语资料。

[生成、回填与验收](references/run.md) · [工作方法](references/workflow.md) · [Codex 安装](#在-codex-里安装)

AI 负责阅读、翻译和判断，脚本负责排版、链接与交互。图片扫描件需要视觉核查。脚本本身不会调用在线翻译。单文件版已内含生成程序和模板。AI 需要能读写文件并运行 Python，纯文字对话只能输出底稿。

## 先试一句话

在支持文件的 AI 对话中上传 [PLAYBOOK.md](https://raw.githubusercontent.com/LUXDAN/tender-team-playbook/main/PLAYBOOK.md)（打开后另存为文件），粘贴下面这段。无需安装，也无需真实标书。

> 按手册做三表。虚构标书第 4 条要求每周服务七天，每次请求必须在 30 分钟内确认。方案 A 的介绍只写了每天提供服务。请告诉我明早该找谁补什么。

你应该能看到类似这样的结果。

|表|记录|你能拿它做什么|
|---|---|---|
|分工与交接|T01 · 服务负责人向供应商索取写明首次确认时限的服务承诺，期限待定|直接派活|
|技术偏离表|R01 · 第 4 条待核，缺响应时间证明|知道哪一行还不能填“满足”|
|参数核查|P01 · 每日服务有文字依据。P02 · 30 分钟确认未证明|问供应商一个具体问题|

如果供应商回信承诺 45 分钟，结论就从“待核”变成“超过上限 15 分钟”。[继续试试补遗改成 15 分钟会怎样 →](examples/demo.md)

## 在 Codex 里安装

下载 ZIP，解压后将目录名从 tender-team-playbook-main 改为 tender-team-playbook，放入个人技能目录 ~/.agents/skills/。也可以直接运行以下命令。

~~~sh
git clone https://github.com/LUXDAN/tender-team-playbook.git ~/.agents/skills/tender-team-playbook
~~~

Windows PowerShell 用户可用下面这行。

~~~powershell
git clone https://github.com/LUXDAN/tender-team-playbook.git "$HOME/.agents/skills/tender-team-playbook"
~~~

确认目录下直接能看到 SKILL.md。新开会话，输入 $tender-team-playbook。若未识别，重启客户端。已有同名技能时先比较版本，避免重复安装。

## 真正开标前，按你手头的任务选一句

|你现在要做什么|给 AI 的材料|复制这句话|
|---|---|---|
|刚收到标书|正文、附表、补遗、拟投范围|$tender-team-playbook 先找否决项、澄清截止和截标时间，再生成三表。标出没读到的页。|
|明早派活|三表、团队岗位|按人列出今天要交的文件、找谁拿、谁来验收。先讲会卡住投标的事。|
|开选型会|三表、候选方案、证明|做一份无价选型会议页。每题列原文、候选差距和要拍板的问题。|
|收到新材料|旧表、纪要、新证明|保留人工批注，按编号另存新版。只列变化和仍缺的证据。|
|准备递交|有效招标文件、拟提交目录与正文|逐条反查证据页，检查签章、份数、报价和递交要求，列出未解决项。|

支持写文件的 AI 可按要求生成 Excel 或 HTML。纯聊天环境会给可复制的表格。换对话时带上最新表格、原件和会议决定。

## 怎么放心地用

只在获准的环境处理标书。不要把实际项目提交到公开仓库或 Issues。采购方指定的表格和最新有效补遗优先。最后由授权人员核实证据、签署并递交。

欢迎用虚构例子提 [Issue](https://github.com/LUXDAN/tender-team-playbook/issues)，写清原要求、AI 的判断和你期望的结果。如果这套方法帮你开好了一次分工会，欢迎点个 Star。
