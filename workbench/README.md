# Tender Desk · 投标工作台

从收到新标到签章换页，一个本地页面即可启动。可直接双击 `index.html` 离线打开，免安装，无需 API 密钥。虚构案例仅供练习。

## 三分钟上手

1. 点 **试用虚构案例**，看如何按主责筛选证据和计算重签页。退出演示后回到自己的项目。
2. 点 **新标**，填标段、时区和已知期限，选本轮原件。本页只登记文件名与大小，选中的 PDF 可在本地预览。
3. 导出项目 JSON，复制交办内容。把实际原件和 JSON 一起提供给有权处理这些资料的 AI，或在安装配套技能后用 `$tender-kickoff` 启动。
4. 导入返回的 JSON。按人筛选任务，复制待办，登记纸张变更，再导出内部 Markdown 或 JSON。

## 数据与权限

页面没有云端数据库。项目不会自动同步给他人。可选的本机记忆仅保存当前浏览器的一份项目文本，导入或新建前请先导出。JSON 可能含人员、材料名和敏感决定，只通过获授权渠道保管。真实标书、进度和截图不得提交到公共仓库。浏览器阻止本地存储时，使用导入与导出。

**双面规则**　以一卷从正面起印为前提，按 PDF 物理页去重。修改第 6 页时第 5 页的原签也要复核。各卷和份数分开登记。应用生成工作记录，正式批准、签署与递交由授权人执行。

## Codex

将 `tender-kickoff` 目录安装到你个人的 Codex 技能目录，再开新对话。也可以从页面使用说明下载 AI 交接规范。仅需提交授权的原件及项目 JSON。

## English

Open `index.html` in a browser. Create a brief, assign evidence, calculate duplex reprints and export progress as JSON. Attach the actual source documents separately when using an approved AI assistant. This client-side tool does not upload attachments or sync project records. Keep completed project files out of public repositories.
