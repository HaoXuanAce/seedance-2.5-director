<p align="center">
  <img src="assets/hero.svg" alt="Seedance 2.5 Director — 中文视频提示词创作系统" width="100%" />
</p>

<h1 align="center">Seedance 2.5 Director</h1>

<p align="center"><strong>即梦 / Seedance 2.5 中文视频提示词创作系统</strong></p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-7c3aed.svg"></a>
  <img alt="Language" src="https://img.shields.io/badge/中文优先-简体中文-e11d48.svg">
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-compatible-0ea5e9.svg">
  <img alt="Seedance" src="https://img.shields.io/badge/Seedance-2.5-f59e0b.svg">
  <img alt="Community project" src="https://img.shields.io/badge/非官方-社区项目-64748b.svg">
  <img alt="Dependencies" src="https://img.shields.io/badge/核心工具-零第三方依赖-d8ff45.svg">
  <img alt="Tests" src="https://img.shields.io/badge/tests-29%20passed-22c55e.svg">
  <img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-ff4b36.svg">
</p>

<p align="center">
  <strong>面向中国创作者的导演级 AI 视频 Prompt 系统。</strong><br>
  不是“电影感、8K、大师级”的词语堆砌，而是把素材、时间、镜头、声音和连续性写成模型能执行的指令。
</p>

<p align="center">
  中文文档 · 本地 Web 工作台 · 多模态素材绑定 · 30 秒时间轴 · 编辑/延长 · 配方推荐 · Prompt Linter
</p>

<p align="center">
  <a href="#60-秒开始使用"><strong>立即开始</strong></a> ·
  <a href="web/README.md">Web 工作台</a> ·
  <a href="templates/README.md">29 类模板</a> ·
  <a href="examples/README.md">20 个案例</a> ·
  <a href="references/troubleshooting.md">失败排查</a> ·
  <a href="发布说明.md">发布自己的仓库</a>
</p>

---

> [!TIP]
> **第一次来？** 克隆后双击 `web/index.html`，点击“载入咖啡广告示例”，无需安装依赖即可看到一条完整 Prompt 如何被组织和检查。

> [!NOTE]
> 本仓库把“官方确认”“工程建议”“待实测案例”分开标注。首批 20 个原创案例目前是结构完整的 `待实测` 案例，不伪造成片、不承诺一次成功；欢迎社区提交带平台、日期和结果的真实案例。

<p align="center">
  <img src="assets/workbench-preview.jpg" alt="Seedance 2.5 Director 本地中文 Prompt 工作台，包含交付规格、素材绑定和评分面板" width="100%">
</p>

<p align="center"><sub>本地 Web 工作台：无需登录、无需 API Key，Prompt 不离开浏览器。</sub></p>

## 它不是另一个 Prompt 合集

| 常见做法 | Seedance 2.5 Director |
| --- | --- |
| 复制一段“神词”，换主体继续抽卡 | 用 `DIRECTOR-8` 把规格、素材、故事、时间、摄影、声音和连续性逐层确定 |
| 写“参考视频1”，让多个素材互相争夺控制权 | 每个图片、视频、音频都有唯一主要职责和明确排除项 |
| 成片失败后继续叠加质量词 | Prompt Linter 先检查时间轴、镜头冲突、素材额度和结束状态 |
| 只给一堆模板 | 同时提供模板、完整案例、配方推荐、Web 工作台和结构化项目 |
| 即梦与 API 参数混写 | 分开记录即梦网页端与 BytePlus/ModelArk 的已确认信息 |
| 每次从空白文档开始 | 用角色/产品圣经、素材清单、生成日志和项目 JSON 支持系列化生产 |

最适合：即梦/Seedance 创作者、AI 视频工作室、电商与品牌团队、短剧团队、内容运营，以及希望让 Agent 稳定产出视频 Prompt 的开发者。

> [!WARNING]
> 本项目负责生成、组织和检查 **Prompt**，不会代替即梦或 API 生成视频，不包含破解、共享账号、模型权重或隐藏接口，也不要求你提供平台凭证。

## 为什么做这个项目

Seedance 2.5 已经不只是“输入一句话，等模型抽卡”。它支持更长的单条视频、更多参考素材、整数秒时间轴、局部编辑、前后延长、分镜与关键帧、白模渲染和多语言原生音频。真正的难点变成了：

- 50 个素材里，模型怎么知道每一个该参考什么、不该参考什么？
- 30 秒剧情怎么分配，才不会前松后赶、角色漂移、动作断裂？
- “参考风格”与“严格锁定首尾帧”不是一回事，参数应该怎么选？
- 成片不对时，应该改提示词、换素材，还是改任务类型？

**Seedance 2.5 Director** 把这些问题变成一套可重复使用的 `DIRECTOR-8` 方法，并提供 Agent Skill、模板库、完整案例、排错手册和本地检查工具。

> [!IMPORTANT]
> 即梦网页端与 BytePlus/ModelArk 的产品入口、参数和素材上限并不完全相同。本仓库把“模型能力”和“平台限制”分开记录，避免把一个平台的参数误用到另一个平台。详情见 [平台与参数](references/platforms.md)。

## 你能得到什么

| 能力 | 解决的问题 | 入口 |
| --- | --- | --- |
| Agent Skill | 把一句模糊想法改写成可直接生成的专业提示词 | [SKILL.md](SKILL.md) |
| `DIRECTOR-8` | 系统覆盖规格、素材、时间轴、镜头、声音和连续性 | [方法论](references/director-8.md) |
| 本地 Web 工作台 | 表单化编排、即时评分、复制下载、草稿保存，全程不上传数据 | [打开工作台](web/README.md) |
| 专业知识库 | 19个按需加载模块，覆盖创意、摄影、物理、转场、系列生产与安全 | [知识库导航](references/README.md) |
| 多模态素材绑定 | 防止串角色、误抄背景、动作与人物混淆 | [素材绑定](references/asset-binding.md) |
| 任务路由 | 区分参考生成、首尾帧、编辑、延长、分镜、白模 | [任务指南](references/task-guides.md) |
| 中文模板库 | 广告、短剧、MV、知识内容、漫改、编辑等开箱即用 | [模板目录](templates/README.md) |
| 完整案例 | 从用户需求、素材清单到最终提示词与变体 | [案例目录](examples/README.md) |
| 失败修复 | 针对角色漂移、节奏失控、画面过载、音频错位逐项修 | [排错手册](references/troubleshooting.md) |
| Prompt Linter | 在提交生成前检查时间轴、素材数量、指令冲突和结构完整度 | [工具说明](tools/README.md) |
| 配方推荐 CLI | 用自然语言在行业配方中找最接近的模板和案例 | [工具说明](tools/README.md#配方搜索与推荐) |
| 生产工具包 | 创意简报、素材清单、角色/产品圣经、生成日志和评审表 | [团队工作流](production/README.md) |
| JSON 项目 | 可版本管理、校验并渲染为中文 Prompt 的项目格式 | [项目示例](projects/README.md) |

当前仓库包含：**19 个专业知识模块、29 类行业模板、20 个完整案例、30 条机器可读配方、18 个任务评测、24 个正负触发评测、2 个结构化项目**。

## 覆盖范围

### 专业创作能力

- 创意简报、故事结构、不同视频时长的内容密度；
- 景别、机位、运镜、一镜到底、转场和空间轴线；
- 构图、主光方向、色彩关系、材质高光与可执行视觉风格；
- 液体、食物、车辆、布料、烟雾、机械与人体运动的物理可信度；
- 人物身份、产品结构、多视图、道具状态和环境连续性；
- 中文对白时长、多人音色绑定、音乐卡点、环境声与音频编辑；
- 生成评分、最小变量 A/B 测试、素材诊断和版本记录；
- 真人、声音、品牌、纪实、医学科普与生成内容的权利边界。

### 行业场景

电商产品、直播带货、美妆护肤、食品餐饮、3C 数码、汽车、房产建筑、文旅、非遗、农业溯源、短剧、MV、游戏动画、奇幻特效、运动健身、宠物亲子、儿童玩具、工业制造、企业品牌、医学健康、纪录片、婚礼纪念、节庆礼盒、珠宝腕表、知识科普、小红书/抖音/视频号、Logo 片头与循环动效。

完整导航见 [模板库](templates/README.md) 与 [案例库](examples/README.md)。

## 60 秒开始使用

### 方式一：打开本地 Web 工作台

无需安装依赖，直接双击 `web/index.html`；更稳定的方式是在仓库根目录运行：

```bash
python3 -m http.server 8000
```

然后访问 `http://127.0.0.1:8000/web/`。可以选择平台与任务、添加素材职责、编排整数秒时间轴、即时检查结构并复制最终 Prompt。所有内容只保存在当前浏览器。

### 方式二：交给 AI Agent（推荐）

在 GitHub 页面点击 `Code → Download ZIP`，或复制 `Code` 菜单里的 HTTPS 地址进行克隆。进入仓库后运行本地安装器：

```bash
python3 tools/install_skill.py --target agents
```

常见客户端可以改用 `--target claude` 或 `--target codex`。安装器只复制 Skill 所需内容，不访问网络、不要求 API Key，也不会静默覆盖已有目录；完整说明见 [工具文档](tools/README.md#安装-agent-skill)。

每个 GitHub Release 还会自动附带版本化的 `seedance-2-5-director-vX.Y.Z.skill` 文件，适合希望固定版本或离线保存的用户。

发布到 GitHub 后，也可以使用兼容 [skills.sh](https://skills.sh/) 的方式安装：

```bash
npx skills add HaoXuanAce/seedance-2.5-director
```

然后直接说：

```text
帮我写一个 Seedance 2.5 提示词：15 秒竖屏口红广告。
图片1是产品，图片2是女主，视频1只参考运镜。
前3秒必须抓人，最后停在产品特写，不要字幕。
```

Skill 会返回：

1. 可直接粘贴的最终提示词；
2. 平台参数建议；
3. 素材绑定表；
4. 风险提示与一个低风险备选版本。

### 方式三：不安装，直接套公式

```text
【交付规格】时长 + 画幅 + 任务类型 + 是否一镜到底/允许切镜
【素材绑定】每个 @图片/@视频/@音频 只负责什么；明确不参考什么
【一句话梗概】主体 + 地点 + 核心事件 + 类型/风格
【起始状态】人物、物体、镜头和环境在第 0 秒的明确状态
【时间轴】连续整数秒区间；每段一个主要变化和可见结果
【摄影】景别 + 机位 + 单一主要运镜 + 转场触发点
【声音】台词 + 语气 + 环境声 + 动作声 + 音乐策略
【连续性】身份、服装、道具、空间方向、光线、因果和结束状态
```

完整写法见 [DIRECTOR-8](references/director-8.md)，可复制骨架见 [通用模板](templates/universal.md)。

## 一个“模糊需求”如何变成可生成提示词

**原始需求**

```text
做一个高级感的咖啡广告，镜头酷一点，15秒。
```

**优化后的核心结构**

```text
【交付规格】15秒，9:16，写实产品广告，允许3次硬切；不生成字幕。

【素材绑定】@图片1 只锁定咖啡罐的瓶型、标签、颜色与Logo位置；
不参考图片中的背景、光线和摆放角度。

【一句话梗概】雨夜便利店里，一罐冰咖啡从冷柜凝露特写进入通勤者手中，
用一次拉环爆响完成从疲惫到清醒的情绪转折。

0-3秒：极近景，冷柜白光扫过罐身凝露……
3-7秒：侧后方中近景，人物伸手取出咖啡……
7-11秒：拉环被打开的瞬间做声音匹配剪辑……
11-15秒：低机位缓慢推近产品，背景车流化为散景……

【连续性】产品标签全程朝向合理且不变形；罐身颜色、Logo位置保持与
@图片1 一致；人物始终使用右手；雨夜环境连续；最后一帧停稳1秒。
```

这不是简单“加形容词”，而是减少模型需要猜测的内容。完整版本见 [电商广告案例](examples/product-ad.md)。

## Seedance 2.5 的关键变化

以下是本仓库根据官方资料采用的工作假设；具体额度仍以你使用的平台界面和 API 文档为准。

| 能力 | 2.5 的提示词影响 |
| --- | --- |
| 单条最长 30 秒 | 用连续整数秒时间轴组织叙事；每个时间段只安排一个主要变化 |
| 最多 50 个参考素材（BytePlus） | 必须做素材—职责显式绑定；主体建议数量仍远低于理论上限 |
| 整数秒时间戳 | 可写 `0-3秒 / 3-8秒`；不能有空档、重叠或超出总时长 |
| 多视图主体参考 | 可提供正/侧/背面，但要说明它们属于同一主体 |
| 视频编辑与音频编辑 | 用“只修改 A，其他保持不变”定义编辑边界 |
| 前向/后向延长 | 从输入视频的边界状态续写，MOV 更利于音画连续 |
| 分镜与多关键帧 | 分镜用于高层剧情；需要严格对齐时，把每格作为独立关键帧上传 |
| 白模视频参考 | 明确只参考走位、机位、节奏、光照变化中的哪些维度 |

官方依据和“已确认 / 平台相关 / 待验证”分级见 [资料与事实边界](references/platforms.md)。

## Prompt Linter：生成前先体检

无需安装第三方依赖：

```bash
python3 tools/prompt_lint.py examples/prompts/coffee-ad.txt \
  --duration 15 --platform jimeng
```

输出示例：

```text
Seedance Prompt Score: 92/100
PASS timeline     时间轴从 0 秒连续覆盖到 15 秒
PASS references   素材引用均有明确职责
WARN camera       第 7-11 秒同时出现多个主运镜，建议保留一个
PASS continuity   已声明主体、道具或方向连续性
```

它不会替代审美判断，但能在消耗积分之前抓住最常见的结构错误。

## 仓库结构

```text
seedance-2.5-director/
├── SKILL.md                  # Agent 的任务路由与输出协议
├── references/               # 19个按需加载的准确知识模块
├── templates/                # 29类可复制的通用与行业模板
├── examples/                 # 20个完整案例与纯提示词样本
├── library/recipes.json      # 30条可搜索、可推荐的配方
├── web/                      # 零依赖本地 Prompt 工作台
├── production/               # 团队创意、素材、圣经、日志和评审表
├── projects/                 # 可校验、可渲染的结构化项目
├── schemas/                  # Project 与 Recipe JSON Schema
├── tools/                    # Linter、配方推荐、项目渲染、仓库检查
├── tests/                    # 29项工具与仓库结构测试
└── evals/                    # 18项任务评测 + 24项触发评测
```

新增行业内容时，优先增加模板、案例和 `recipes.json` 条目，不要持续膨胀 `SKILL.md`。详见 [贡献指南](CONTRIBUTING.md)。

要新增一个可持续维护的垂类，请按 [内容包扩展指南](docs/extension-guide.md) 同步补齐模板、案例、配方、评测、导航和验证。配方字段与版本约定见 [配方库说明](library/README.md)，结构化数据见 [Schema 说明](schemas/README.md)。

## 质量原则

- **先选任务，再写提示词**：参考生成、严格首尾帧、编辑、延长的参数锁定不同。
- **素材各司其职**：每个引用都写“参考什么”，必要时再写“不参考什么”。
- **写变化，不写静态海报**：视频提示词的核心是状态如何随时间变化。
- **一段一个主动作**：短时间内堆叠动作会导致漏执行、乱切和物理错误。
- **结尾必须可见**：明确最终人物、物体和镜头位置，为续写和剪辑留接口。
- **把事实与经验分开**：官方参数可追溯；经验规则标为建议，不冒充硬限制。

## 路线图

- [x] 中文 Agent Skill 与渐进式知识库
- [x] 参考生成、分镜、编辑、延长、白模渲染指南
- [x] 中文行业模板与完整案例
- [x] Prompt Linter、单元测试与 CI
- [x] 零依赖本地 Web 提示词工作台
- [x] 配方检索推荐与 JSON 项目渲染
- [x] 团队生产工具包与系列化生产指南
- [x] 汽车、房产、餐饮、游戏、工业、非遗、文旅、企业、医疗、玩具、农业与节庆垂类
- [ ] 社区案例画廊（带输入素材说明和成片链接）
- [ ] 版本化模型/平台兼容矩阵
- [ ] 中英双语 Skill

## 常见问题

<details>
<summary><strong>这是字节跳动或即梦的官方项目吗？</strong></summary>

不是。这是独立开源社区项目。官方确认的参数会附来源，商标和产品名称归各自权利人所有，详见 [NOTICE](NOTICE.md)。
</details>

<details>
<summary><strong>它可以直接生成视频吗？</strong></summary>

不可以。Web 工作台和 Agent Skill 生成的是可提交给 Seedance 2.5 的 Prompt；真正生成仍在你使用的即梦网页端、BytePlus/ModelArk 或其他合法平台完成。
</details>

<details>
<summary><strong>为什么案例都写“待实测”？</strong></summary>

首批案例用于展示完整结构，但目前没有随仓库附上可验证成片。与其伪造成功率，本项目选择明确标注。真实发布前会优先补 3-5 个带平台、日期、素材职责和迭代记录的案例。
</details>

<details>
<summary><strong>即梦网页端和 BytePlus 参数为什么不同？</strong></summary>

模型能力不等于每个产品入口都开放同样的参数和额度。本仓库在 [平台与参数](references/platforms.md) 中分开维护，提交生成前仍要核对当前界面。
</details>

<details>
<summary><strong>会上传我的 Prompt 或素材吗？</strong></summary>

不会。核心 Python 工具和 Web 工作台都在本地运行；工作台只把文字草稿保存在浏览器 `localStorage`。仓库不要求 API Key。
</details>

## 贡献

欢迎提交你实际跑通过的模板、失败修复经验和平台参数更新。每个案例应说明平台、日期、时长、画幅、素材职责和已知限制；不要只提交一段无法复现的“神奇提示词”。

请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。发现参数变化时，请附官方来源或产品界面截图。遇到问题可查看 [求助方式](SUPPORT.md)；品牌归属和非官方声明见 [NOTICE](NOTICE.md)。

准备创建公开仓库？从准备账号、测试、提交、推送到首个 Release，直接照着根目录的 [发布说明.md](发布说明.md) 操作。简版设置见 [GitHub 发布清单](docs/launch-checklist.md)，针对小红书、B站、V2EX、掘金、知乎和中文开源社区的节奏与文案见 [中国用户发布与增长手册](docs/china-launch-playbook.md)。

## 资料来源

- [即梦 AI — Seedance 2.5 产品页](https://jimeng.jianying.com/ai-tool/home?type=video)
- [BytePlus ModelArk — Dreamina Seedance 2.5 Prompt Guide](https://docs.byteplus.com/en/docs/ModelArk/2607689)
- [Agent Skills 开放规范](https://agentskills.io/)

资料最后核验：**2026-08-13**。产品能力可能更新，请以你当前使用的平台为准。

## 许可

[MIT](LICENSE) © 2026 Contributors

Seedance、即梦、剪映、字节跳动及相关名称和商标归各自权利人所有。本仓库是独立社区项目，与相关公司不存在隶属、合作或官方背书关系。

---

<p align="center">
  如果它帮你少抽一次卡、少浪费一次积分，欢迎点一个 ⭐。<br>
  Star 会让更多中文创作者找到一套真正可复用的 Seedance 工作流。
</p>
