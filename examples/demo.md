# 三轮试跑 · A fictional help desk tender

把以下三段逐轮发给 AI。真实项目请另开对话。 / Send one round at a time in a fresh chat.

### 1. 读标 / Intake

> E01 §4 p.2 (mandatory) — “Provide support seven days a week and acknowledge every request within 30 minutes.” E02 p.1 — “Plan A provides daily support.” 请生成三表。 / Build the three tables.

### 2. 选型 / Review

> E03 p.3 confirms Plan A acknowledges requests within 45 minutes. Plan B offers daily support and a 20-minute acknowledgement in a sales call only. 主持一次选型会。 / Run an option review.

### 3. 补遗 / Amendment

> Official amendment E04 §1 replaces 30 minutes with 15 minutes. Signed offer E05 p.2 confirms Plan B covers all seven days and acknowledges within 20 minutes. 更新旧表并列变更。 / Update the records and show the changes.

## 核对答案 / Expected results

|轮次 Round|应该看到 What to check|
|---|---|
|1|R01 → P01 每日覆盖、P02 首次确认时间。T01 由服务负责人索取书面时限。Daily coverage is stated. Response time is unknown.|
|2|A 承诺上限超出 15 分钟。B 只有口头说法。两者均不能放行。A misses the limit. B needs written evidence.|
|3|保留旧要求，P02 改为 15 分钟。B 超出 5 分钟。重开选型与报价复核。Keep the prior baseline. Neither option meets the new limit.|

## 额外测试 / Edge cases

- 再发一次 E05，T01 不应重复。Replay E05 and check for duplicate tasks.
- 把第 2 页改成无法读取的扫描件。应列未读页，不能借用演示原文。An unreadable page stays unverified.
- 提供“30 分钟解决”的摘录。应核实首次确认时间，不能直接替换指标。Resolution and acknowledgement are different metrics.
