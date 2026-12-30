# Tender Desk · 投标工作台

**[打开投标工作台 ↗](https://tender-desk-luxdan.vercel.app/)**　·　[English](README.en.md)　·　[下载离线工具](https://github.com/LUXDAN/tender-team-playbook/archive/refs/heads/main.zip)

收到标书，先明确谁交什么、哪些要求还缺证据。开会时点进原文和中文译文，改动配置后重查受影响的参数。印签前按纸张正反面算出哪些页要换、哪些签章要重做。

## 从这里开始

1. 打开上方工作台，点「试用虚构案例」，也可以直接把原件与补遗交给装好技能的 Codex。
2. 复制这句话。团队用同一个主指令，原来的 `$tender-kickoff` 仍可使用。

> $tender-team-playbook 按原件和补遗启动新标。先给我明早会用的一页纸和分工三表，再交双语读标、图解选型、证据缺口、印签与封装复核。把所有结果放在一个离线包，附可导入的项目进度。

3. 打开交付包内的 **desk.html**。团队按人筛选，跟进收件、参数和选型。Excel 三张表在 team.xlsx。工作台网站可以导入 project.json，显示文字及会议数据。查看原图、PDF、附件和 Excel 需保留整个离线包。
4. 在同一个页面导出进度。下次把最新 JSON、原工作区和新增材料交给 Codex。项目记录保存在浏览器或你导出的文件中，团队通过文件交接。导出的完整进度含采购原文，按内部资料保管。

没有安装技能时，用 [单文件手册](PLAYBOOK.md) 配合能读写文件并执行 Python 的助手。网页本身只处理本机数据，不会把资料上传给 AI。

## 离线演练

下载解压后，在项目根目录用 Python 3.10+ 运行以下两行。建议使用虚拟环境。

~~~sh
python -m pip install -r requirements.txt
python scripts/build.py demo ../tender-demo
~~~

打开 ../tender-demo/kit/desk.html，进入图解选型会，点“数据归档”再点 R3，看看 80 TB 要求在原文哪一行。切换到“分区处理”查看采购数量变化。演示使用虚构的英语和法语资料。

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
