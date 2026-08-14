# 中国 GitHub 用户发布与增长手册

目标不是制造一次短暂的 Star 峰值，而是让中国 AI 视频创作者在看到项目后的 60 秒内理解价值、完成体验，并愿意收藏、传播或贡献真实案例。

## 一句话定位

推荐长期保持这一核心表达：

```text
安装到 AI 工具中的 Seedance 2.5 中文导演 Skill：直接说创意和素材，Agent 自动完成任务路由、素材绑定、时间轴、镜头声音、连续性和失败诊断。
```

不要把项目定位成“最大的 Prompt 合集”。同类仓库可以很快复制数量，而本项目真正的护城河是：

1. 中文用户不用翻译国外术语；
2. 即梦网页端和 BytePlus 参数不混写；
3. 安装后直接用自然语言说需求，不需要每次复制规则；
4. Agent 可按任务读取行业模板、专业知识和失败排查；
5. 零 Token 精简网页版只作为不安装 Skill 时的备用入口；
6. 案例明确区分官方事实、工程建议和待实测内容。

## 目标用户与传播角度

| 人群 | 最痛的问题 | 首屏应该展示什么 |
| --- | --- | --- |
| 即梦新手 | 不知道 Prompt 写多长、怎么引用素材 | 一条 Skill 安装命令和完整对话示例 |
| AI 视频创作者 | 角色漂移、乱切、音画不同步 | Skill 诊断原提示词后的前后对比 |
| 电商/品牌团队 | 产品结构和 Logo 不稳，价格文字乱码 | 商品多视图绑定、后期安全区、产品圣经 |
| 短剧团队 | 人物、道具、轴线和对白连续性 | 双人短剧结构化项目与系列生产指南 |
| AI 视频工作室 | 每个成员写法不同，无法复盘 | JSON 项目、生成日志、评审表、配方库 |
| Agent 用户/开发者 | Skill 触发不稳、文档过大、无法验证 | SKILL 路由、触发评测、Schema 和 CI |

同一篇介绍不要同时向所有人说话。每个渠道选择一个人群、一个失败问题和一个可见结果。

## 首发前必须准备的证据

目前仓库的工程结构已经完整，但案例仍标记为“待实测”。正式推广前最重要的不是再加 50 篇模板，而是补 3-5 个真实结果。

### 最小证据包

- 1 条产品广告：展示产品结构和标签稳定；
- 1 条双人剧情：展示身份、站位、道具和对白；
- 1 条视频编辑或延长：展示编辑边界或接缝连续；
- 每条保留原始 Prompt、优化 Prompt、平台、日期、素材职责和生成轮数；
- 至少保留一个失败结果，说明如何通过单变量修改修复；
- 输入缩略图和输出成片必须拥有公开权利。

### 不要伪造的东西

- 不写“成功率 99%”“一次必成”；
- 不把模型生成的产品文字当真实参数；
- 不把待实测模板写成官方推荐；
- 不购买明显异常的 Star、Fork、Issue 或刷榜服务；
- 不用未经授权的明星、人脸、音乐、影视角色作为宣传素材。

真实失败案例通常比“完美神词”更能建立开发者信任。

## GitHub 仓库页面设置

### About Description

```text
安装到 AI 工具中的 Seedance 2.5 中文导演 Skill：自动完成任务路由、素材绑定、时间轴、镜头声音、连续性和失败诊断；附零 Token 精简网页版。
```

### Topics

GitHub Topic 使用英文小写和连字符，建议 15 个以内：

```text
seedance
seedance-2-5
jimeng
bytedance
ai-video
video-generation
text-to-video
image-to-video
video-editing
multimodal
prompt-engineering
agent-skills
generative-ai
chinese
prompt-tools
```

Topics 能帮助用户通过 GitHub Topic 和搜索发现仓库。不要添加与项目无关的热门词，也不要把普通工具伪装成 `awesome-list`。

### Website

部署 GitHub Pages 零 Token 精简网页版后，把在线地址填入 About 的 Website。宣传时必须明确它是备用精简版，首要行动仍然是安装 Agent Skill。

### Social Preview

上传 `assets/social-preview-skill.png`：

- 1280×640；
- 固体深色背景，兼容微信、X、即刻、飞书和深色模式；
- 标题在手机缩略图仍然可辨认；
- 不依赖无授权 Logo；
- 文件小于 1 MB。

### 推荐开启

- Issues；
- Discussions；
- Secret scanning 与 Push protection；
- Private vulnerability reporting；
- Actions；
- main 分支禁止强推和删除；
- 项目收到稳定贡献后，再要求 PR 审核和状态检查。

Discussions 建议分类：

- 公告与版本更新；
- Prompt 求助；
- 实测案例展示；
- 失败诊断；
- 参数与平台变化；
- 路线图投票。

## 首发素材清单

| 素材 | 规格 | 用途 |
| --- | --- | --- |
| 社交预览 | `assets/social-preview-skill.png`，1280×640 | GitHub、微信、即刻、文章头图 |
| 工作台截图 | `assets/workbench-preview.jpg` | README、掘金、知乎、V2EX |
| 30-60 秒演示 GIF/视频 | 录制载入案例→生成→评分→复制 | B站、小红书、动态演示 |
| 前后对比图 | 原始 Prompt / 检查结果 / 修订 Prompt | 解释核心价值 |
| 真实成片 | 3-5 条，带素材职责和生成记录 | 建立可信度 |
| 架构图 | DIRECTOR-8 或项目工作流 | 技术社区传播 |

GIF 容易使仓库体积变大。推荐把视频放 B 站或对象存储，README 使用压缩截图和链接；若放 GIF，尽量控制在 5 MB 内。

## 发布节奏

### D-7 到 D-3：可信度准备

- 用实际平台跑通 3 个代表案例；
- 核验 `references/platforms.md` 的来源和日期；
- 邀请 3-5 位目标用户试用，不要只找开发者；
- 记录他们第一次打开后在哪里卡住；
- 修复安装、术语和首屏理解问题。

### D-2：发布彩排

```bash
make verify
python3 tools/install_skill.py --target agents --dry-run
python3 -m http.server 8000
```

重新克隆公开仓库，在干净目录运行一次。确认 README、图片、相对链接、安装器、Actions 和 Pages 全部可用。

### D-1：预热

- 发一张“常见失败 Prompt 的 5 个结构错误”，不急着放仓库链接；
- 邀请用户留言最常遇到的问题；
- 把高频问题整理成首发 FAQ；
- 联系愿意真实试用的创作者，而不是群发广告。

### D0：发布

建议顺序：

1. GitHub Release；
2. B站或公开视频演示；
3. 即刻 / X / 朋友圈短帖；
4. 掘金 / 知乎技术长文；
5. V2EX 项目展示；
6. 小红书图文或短视频；
7. AI 视频创作者社群；
8. 向中文开源项目推荐渠道投稿。

首日要预留时间回复反馈。一个 Issue 在 24 小时内得到认真回应，比当天再发 5 个渠道更有价值。

### D1 到 D7：用反馈更新

- 每天集中回复一次，而不是零散失联；
- 把重复问题补进 FAQ 或工具提示；
- 发布一个真实失败修复过程；
- 给 `good-first-issue` 写足上下文和验收标准；
- 第 7 天发布 v0.1.1 或首周总结，说明真实改了什么。

### 第 2 到第 4 周：形成连续内容

- 第 2 周：发布一个新垂类实测包；
- 第 3 周：发布 Prompt Linter 新规则与误报修复；
- 第 4 周：发布社区案例月报和平台参数核验。

不要连续数周只增加模板数字。真实结果、修复过程和社区贡献更容易带来二次传播。

## 可直接改写的发布文案

### GitHub Release 摘要

```text
Seedance 2.5 Director v0.1.0 首发。

这是一个安装到 AI 工具中的 Seedance 2.5 中文导演 Skill，不是关键词合集：
- 安装后直接说创意、平台和素材，Agent 自动组织最终提示词
- 自动路由参考生成、首尾帧、编辑、延长、分镜、关键帧和白模任务
- 多模态素材职责绑定、30 秒时间轴、镜头声音与连续性审核
- 19 个专业知识模块、29 类行业模板和 20 个完整案例按需读取
- 支持诊断失败成片和已有提示词，优先给最小修改方案
- 附一个不调用 AI、不消耗 Token 的备用精简网页版

案例会明确标注官方确认、工程建议或待实测。欢迎提交带平台、日期和生成结果的真实案例。
```

### V2EX / 掘金标题

```text
[开源] 我给 Seedance 2.5 做了一个中文导演 Skill：安装进 AI 工具，直接说需求
```

正文开头：

```text
我做 AI 视频时最浪费积分的不是画质不好，而是 Prompt 自相矛盾：一镜到底同时快切、多个参考素材争夺人物、时间轴有空档、结尾状态没写。

所以我把这些问题做成了一个可安装的 Agent Skill。安装到 AI 工具后，你只需要说创意、时长、平台和素材，Skill 会自动选任务、查知识、绑素材、排时间轴，并在输出前检查冲突。网页版只是不消耗 Token 的备用精简版。
```

### 小红书 / 视频号标题

```text
Seedance 2.5 提示词别再堆“电影感”了，我把失败原因做成了开源检查器
```

图文页序：

1. 封面：一句痛点 + 项目名；
2. 常见失败 Prompt；
3. 安装 Skill 的一条命令；
4. 直接说需求的对话示例；
5. Skill 自动建立的素材绑定与时间轴；
6. 优化后的最终提示词；
7. 实际成片和失败对比；
8. 零 Token 精简网页版（明确标注为备用）；
9. GitHub 搜索词、链接和贡献邀请。

不要只放 GitHub 二维码。正文中写完整仓库名和可搜索关键词，避免平台外链不可点击时用户找不到。

### B站视频结构

```text
00:00 为什么“高级感 Prompt”还是乱切
00:30 这个仓库是什么 Skill
01:10 一条命令安装到 AI 工具
02:00 直接说创意和素材
03:00 Skill 如何自动路由任务与绑定素材
04:20 从失败提示词到最小修复
05:40 第二次生成对比
06:40 零 Token 精简网页版与完整 Skill 的区别
07:20 如何提交自己的实测案例
```

### 知乎长文结构

```text
1. Seedance 2.5 的难点为什么从“形容画面”变成“管理约束”
2. 参考生成与锁定任务为什么不能混写
3. 多模态素材的职责冲突
4. 30 秒时间因果和动作密度
5. 一次失败 Prompt 的完整修复
6. 开源工具、数据结构和测试方式
7. 事实边界、案例状态与社区计划
```

## GitHub 搜索关键词

在 README、Description、Release 和文章中自然覆盖，不要机械堆词：

```text
Seedance 2.5
即梦 2.5
Seedance 提示词
即梦提示词
AI 视频提示词
图生视频
参考生视频
视频生成 Prompt
多模态素材绑定
视频编辑与延长
Agent Skill
中文 Prompt 工程
```

中文标题解决站外搜索，英文 Topics 解决 GitHub 内部发现。两者需要同时存在。

## 第一批 Good First Issues

每个任务写清背景、目标文件、验收方法和不做什么：

1. 为一个待实测案例补平台、日期、输入说明和真实结果；
2. 给配方 CLI 增加一个中文同义词并补测试；
3. 补充一种常见镜头冲突的 Linter 规则；
4. 检查一个模板的动作密度并提供 8 秒低风险版；
5. 为 Web 工作台补键盘与屏幕阅读器可访问性；
6. 核验即梦网页端当前素材额度并附带日期的截图；
7. 把一条失败案例整理成“症状—原因—最小修改”。

不要把“完善文档”“增加更多案例”标为新手任务，这类描述没有完成边界。

## 应观察的指标

不要只看 Star 总量：

| 指标 | 说明 |
| --- | --- |
| README 访问 → Star | 首屏价值与可信度是否清楚 |
| Pages 访问 → GitHub 返回 | 在线工具是否能带回仓库 |
| Clone / Unique visitors | 用户是否真的准备使用 |
| 安装问题数量 | 安装路径是否清楚 |
| 实测案例提交数 | 社区是否产生可复用内容 |
| Issue 首次响应时间 | 项目是否显得有人维护 |
| 7/30 天回访 | 是否只有发布当天流量 |
| 社区 PR 合并率 | 贡献门槛和验收是否合理 |

首月可以记录：每次渠道发布时间、标题、访问、Star、Issue、Fork 和回访。样本小的时候不要过度归因，但可以找出最能带来真实使用的内容类型。

## 长期信任原则

- 参数变化时先更新来源和核验日期，再发宣传；
- 重要结论尽量给官方来源；
- 社区经验标出平台和环境；
- 公开承认失败和未知；
- 及时关闭重复或失效文档；
- 不让 README 数字和真实目录长期不一致；
- Release 说明用户能得到什么，不只列文件变化；
- 每月至少合并一个社区真实案例或公开说明为什么没有。

GitHub 用户最终会因为“这个项目值得依赖”留下，而不是因为首发文案足够夸张。

## 参考资料

- [GitHub：用 Topics 分类和发现仓库](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)
- [GitHub：仓库最佳实践](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
- [GitHub：社交预览图片规范](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
- [GitHub：README 应包含什么](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)

同类项目只用于判断用户预期和差异化，不复制其未授权内容：[Seedance 2.0 Skill](https://github.com/dexhunter/seedance2-skill)、[Awesome Seedance 2.5 Prompts + Skill](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills)。
