<p align="center">
  <img src="assets/hero.svg" alt="Seedance 2.5 中文 Agent Skill，安装到 AI 工具后直接使用" width="100%" />
</p>

<h1 align="center">Seedance 2.5 Director Skill</h1>

<p align="center"><strong>安装到 AI 工具中的 Seedance 2.5 中文导演技能</strong></p>

<p align="center">
  <img alt="Skill first" src="https://img.shields.io/badge/定位-Agent_Skill-0ea5e9.svg">
  <img alt="Chinese" src="https://img.shields.io/badge/输出-中文优先-e11d48.svg">
  <img alt="Seedance" src="https://img.shields.io/badge/Seedance-2.5-f59e0b.svg">
  <img alt="Install" src="https://img.shields.io/badge/安装-即装即用-d8ff45.svg">
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-7c3aed.svg">
  <img alt="Community project" src="https://img.shields.io/badge/非官方-社区项目-64748b.svg">
</p>

<p align="center">
  它不是网页工具，也不是一份提示词合集。<br>
  <strong>它的主要用法是安装进 Codex、Claude Code 或其他支持 Agent Skills 的 AI 工具，然后直接说你想做的视频。</strong>
</p>

<p align="center">
  <a href="#安装-skill"><strong>安装 Skill</strong></a> ·
  <a href="#怎么使用">使用示例</a> ·
  <a href="SKILL.md">Skill 本体</a> ·
  <a href="templates/README.md">29 类模板</a> ·
  <a href="examples/README.md">20 个案例</a> ·
  <a href="#零-token-精简网页版">零 Token 精简网页版</a>
</p>

---

## 一条命令安装

```bash
npx skills add HaoXuanAce/seedance-2.5-director
```

安装后，在 AI 工具里直接说：

```text
请使用 $seedance-2-5-director，帮我做一条15秒竖屏口红广告。
图片1是产品，图片2是女主，视频1只参考运镜。
前3秒必须抓人，结尾停在产品特写，不要字幕。
```

Skill 会自动判断任务类型、绑定素材职责、安排时间轴、镜头与声音，最后返回可直接粘贴到 Seedance 2.5 的中文提示词。

## 这是什么

`seedance-2-5-director` 是一个专门服务 Seedance 2.5 / 即梦视频任务的 **Agent Skill**。

安装后，AI 工具不再只是帮你“润色一段提示词”，而是会按需读取仓库内的任务指南、素材绑定、镜头语言、声音设计、连续性、行业模板和失败排查资料，完成一套导演级工作流。

它可以处理：

- 文生视频、图生视频和多模态参考生视频；
- 严格首帧、首尾帧、多关键帧和多格分镜；
- 视频编辑、音频编辑、向前/向后延长和无缝衔接；
- 人物、产品、道具、运动方向和场景光线的连续性；
- 中文对白、口型、环境声、动作声和音乐卡点；
- 已有提示词优化、失败成片诊断和最小修复方案。

## 为什么要装成 Skill

| 普通用法 | 安装 Skill 后 |
| --- | --- |
| 每次重新解释 Seedance 的平台和任务 | Agent 先识别参考生成、首尾帧、编辑或延长 |
| 把所有规则塞进一次对话 | Agent 只按当前任务读取必要资料 |
| 只在原句上叠加“电影感”等词 | Agent 同时组织素材职责、时间因果、镜头、声音与结束状态 |
| 失败后整段重写，继续抽卡 | Agent 先找出 1–3 个主要冲突，再给最小修改方案 |
| 即梦和国际版参数混在一起 | Agent 分开读取和说明不同平台的限制 |

Skill 使用渐进式读取：常驻的 `SKILL.md` 只负责任务路由和输出协议，具体专业知识会根据任务从 `references/`、`templates/` 和 `examples/` 中按需加载，不会每次把整个仓库塞进上下文。

## 安装 Skill

### 推荐：通用安装命令

```bash
npx skills add HaoXuanAce/seedance-2.5-director
```

这是首选方式。安装时按命令行提示选择你使用的 AI 工具即可。安装完成后，重启或刷新 AI 工具的 Skill 列表。

### 下载固定版本

每个 [GitHub Release](https://github.com/HaoXuanAce/seedance-2.5-director/releases) 会附带版本化的：

```text
seedance-2-5-director-vX.Y.Z.skill
```

如果你的 AI 工具支持导入 `.skill` 文件，可以直接下载对应版本。这种方式适合离线保存、团队统一版本或需要回滚的场景。

### 手动安装

下载或克隆本仓库，将整个目录放到 AI 工具的 Skills 目录下，并保持目录名为：

```text
seedance-2-5-director
```

本仓库内置安装器支持的默认位置：

| AI 工具 | Skill 目录 |
| --- | --- |
| Codex | `~/.codex/skills/seedance-2-5-director` |
| Claude Code | `~/.claude/skills/seedance-2-5-director` |
| 通用 Agent Skills | `~/.agents/skills/seedance-2-5-director` |

> [!IMPORTANT]
> 不要只复制 `SKILL.md`。`references/`、`templates/` 和 `examples/` 是 Skill 按需读取的知识库，应与 `SKILL.md` 放在同一个 Skill 目录中。

### 确认安装成功

第一次使用时显式指定 Skill：

```text
请使用 $seedance-2-5-director，把我的想法写成可直接提交到 Seedance 2.5 的提示词。
```

能正常返回“最终提示词、参数建议、素材绑定和生成前检查”，即表示 Skill 已正常工作。后续只要用户需求明确指向 Seedance，Agent 就可以自动触发。

## 怎么使用

你不需要学习固定指令。像和导演沟通一样，说明平台、时长、画幅、创意与素材即可。信息不完整时，Skill 会尽量直接采用合理默认值，只在缺失内容会显著改变结果时追问。

### 从一句创意开始

```text
帮我写一条 Seedance 2.5 提示词：
15秒、9:16、雨夜便利店冰咖啡广告，前3秒要抓人，无字幕。
```

### 带参考素材

```text
用 Seedance 2.5 做20秒汽车广告。
图片1-3是同一辆车的多视图，只锁定车身结构和颜色；
视频1只参考低机位跟拍路径，不参考车辆、场景和音乐。
请给我素材绑定表和可直接粘贴的最终提示词。
```

### 诊断失败结果

```text
这条 Seedance 视频里产品标签一直变形，女主左右手也在变。
下面是我原来的提示词和素材清单。
请找出最可能的原因，只做必要修改，不要整段推倒重写。
```

### 编辑或延长视频

```text
把这段视频向后延长8秒。
保持原人物、服装、雨势、主光方向和镜头速度，
从原视频最后一帧继续，最后停在门店标志上。
```

## Skill 会返回什么

默认输出包含：

1. **可直接粘贴的最终提示词**：已组织交付规格、素材、时间轴、镜头、声音和连续性。
2. **平台与参数建议**：分开即梦网页端和国际版，不混用限制。
3. **素材绑定表**：说明每个图片、视频和音频负责什么、不参考什么。
4. **生成前检查**：最多列出 3 个真正会影响成功率的风险。
5. **低风险备选版**：只在原方案过载、一致性要求过高或你明确需要时提供。

如果你只想要最终提示词，直接说“只输出可粘贴的提示词”即可。

## 导演八步法

Skill 使用 `DIRECTOR-8` 组织视频提示词：

| 步骤 | 处理内容 |
| --- | --- |
| D 交付规格 | 平台、任务、时长、画幅、是否允许切镜 |
| I 输入素材 | 每个素材的唯一主要职责和排除项 |
| R 故事主轴 | 主体、地点、核心事件和情绪变化 |
| E 起始状态 | 第 0 秒的人、物、镜头和环境 |
| C 时间因果 | 连续整数秒区间与每段的可见结果 |
| T 摄影技术 | 景别、机位、主要运镜和转场触发点 |
| O 声音编排 | 对白、环境声、动作声、音乐和静默 |
| R 连续性审核 | 身份、服装、道具、方向、光线、因果和结束状态 |

完整方法见 [DIRECTOR-8](references/director-8.md)。

## 一个简单示例

**原始需求**

```text
做一个高级感的咖啡广告，镜头酷一点，15秒。
```

**Skill 组织后的核心结构**

```text
【交付规格】15秒，9:16，写实产品广告，允许3次切镜；不生成字幕。

【素材绑定】@图片1 只锁定咖啡罐的瓶型、标签、颜色与品牌标志位置；
不参考图片中的背景、光线和摆放角度。

0-3秒：冷柜白光扫过罐身凝露，标签完整清晰。
3-7秒：人物用右手取出咖啡，结束时标签朝外。
7-11秒：拉环打开的爆响与音乐重拍同步，人物从疲惫变为清醒。
11-15秒：低机位缓慢推近产品，最后一帧停稳1秒。

【连续性】产品标签和配色不变形；人物始终使用右手；
雨夜环境、运动方向和主光方向保持连续。
```

完整版本见 [电商广告案例](examples/product-ad.md)。

## 项目内容

安装后，Skill 可以按需使用：

- [SKILL.md](SKILL.md)：任务路由、核心工作流和输出协议；
- [19 个专业知识模块](references/README.md)：素材、摄影、声音、物理、转场、连续性、失败排查与权利安全；
- [29 类中文行业模板](templates/README.md)：产品、美妆、食品、3C、汽车、房产、短剧、MV、游戏、工业、企业、医疗等；
- [20 个完整案例](examples/README.md)：从用户需求、素材清单到最终提示词；
- [团队生产资料](production/README.md)：创意简报、素材清单、角色/产品圣经、生成日志和评审表。

当前仓库包含：**19 个专业知识模块、29 类行业模板、20 个完整案例、30 条机器可读配方、18 个任务评测、24 个正负触发评测、2 个结构化项目**。

## 零 Token 精简网页版

[打开在线精简版](https://haoxuanace.github.io/seedance-2.5-director/)

仓库也提供一个纯浏览器表单版，作为不方便安装 Skill 时的备用入口：

- 不调用 AI 模型，因此不消耗 Token；
- 不需要登录或 API Key；
- 所有文字只保存在当前浏览器；
- 可以编排素材职责、时间轴并生成固定结构的提示词。

> [!NOTE]
> **网页版是零 Token 精简版，不是项目主体。**它只能按固定规则组织表单，不具备 Skill 的意图理解、专业知识按需读取、失败诊断、追问和方案取舍能力。想获得完整效果，请安装 Agent Skill。

<details>
<summary><strong>查看精简网页版截图</strong></summary>

<p align="center">
  <img src="assets/workbench-preview.jpg" alt="Seedance 2.5 零 Token 精简网页版" width="100%">
</p>

</details>

## 重要边界

- 本项目生成和优化提示词，不会代替即梦或 Seedance 平台生成视频。
- 本项目不要求你提供 Seedance 账号、Cookie、Token 或 API Key。
- 即梦网页端和国际版的参数、素材数量和任务入口可能不同，详见 [平台与参数](references/platforms.md)。
- 首批案例中标注为“待实测”的内容用于展示结构，不伪造成片，也不承诺一次成功。
- 真人、声音、品牌、医疗和纪实内容需要确认授权与当前平台规则。

## 常见问题

<details>
<summary><strong>安装 Skill 后还需要运行其他程序吗？</strong></summary>

不需要。普通用户安装 Skill 后直接在 AI 工具中说需求即可。仓库内的检查脚本、结构化项目和测试主要用于仓库维护、批量生产和贡献验证。

</details>

<details>
<summary><strong>Skill 会消耗 Token 吗？</strong></summary>

Skill 由你当前的 AI 工具执行，会使用该 AI 工具的模型和上下文。它会按任务加载必要资料，避免无差别读取整个知识库。如果你希望完全不调用 AI 模型，可使用零 Token 精简网页版。

</details>

<details>
<summary><strong>这是字节跳动或即梦的官方 Skill 吗？</strong></summary>

不是。这是独立开源社区项目。官方确认的参数会附来源，商标和产品名称归各自权利人所有，详见 [NOTICE](NOTICE.md)。

</details>

<details>
<summary><strong>成片失败时怎么用？</strong></summary>

将原提示词、素材职责、平台与可见问题一起交给 Skill。Skill 会按“症状 → 可能原因 → 最小修改”处理，优先删除冲突和过载，而不是继续堆词。

</details>

## 维护者与贡献者

普通用户可以跳过本节。仓库内的 `tools/`、`tests/`、`evals/`、`projects/` 和 `schemas/` 用于维护 Skill 质量、验证触发边界和支持团队生产，不是普通使用 Skill 的前置条件。

开始贡献前请阅读 [贡献指南](CONTRIBUTING.md) 和 [内容包扩展指南](docs/extension-guide.md)。提交实测案例时，请说明平台、日期、时长、画幅、素材职责、生成轮数和已知限制。

<details>
<summary><strong>展开仓库工程结构</strong></summary>

```text
seedance-2.5-director/
├── SKILL.md                  # Skill 任务路由与输出协议
├── references/               # 19个按需加载的知识模块
├── templates/                # 29类中文行业模板
├── examples/                 # 20个完整案例
├── production/               # 团队生产资料
├── web/                      # 零 Token 精简网页版
├── tools/                    # 维护、体检与打包工具
├── tests/                    # 29项工具与仓库结构测试
└── evals/                    # 任务评测与触发评测
```

</details>

## 发布与联系

- 安装或使用问题：[求助方式](SUPPORT.md)
- 安全问题：[安全政策](SECURITY.md)
- 版本变更：[CHANGELOG](CHANGELOG.md)
- 仓库发布：[从建仓到发布](发布说明.md)

## 资料来源

- [即梦 AI — Seedance 2.5 产品页](https://jimeng.jianying.com/ai-tool/home?type=video)
- [BytePlus ModelArk — Dreamina Seedance 2.5 Prompt Guide](https://docs.byteplus.com/en/docs/ModelArk/2607689)
- [Agent Skills 开放规范](https://agentskills.io/)

资料最后核验：**2026-08-13**。产品能力可能更新，请以你当前使用的平台为准。

## 许可

[MIT](LICENSE) © 2026 HaoXuanAce and contributors

Seedance、即梦、剪映、字节跳动及相关名称和商标归各自权利人所有。本仓库是独立社区项目，与相关公司不存在隶属、合作或官方背书关系。

---

<p align="center">
  如果这个 Skill 帮你少浪费一次生成积分，欢迎点一个 ⭐。
</p>
