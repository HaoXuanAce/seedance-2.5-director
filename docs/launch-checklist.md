# GitHub 发布清单

> 从 GitHub 网页新建仓库开始的完整操作手册见 [Seedance 2.5 Director 从建仓到发布](../发布说明.md)。本页只保留发布后复查清单。

## 推荐仓库信息

**Repository name**

```text
seedance-2.5-director
```

**Owner**

```text
HaoXuanAce
```

**Description**

```text
安装到 AI 工具中的 Seedance 2.5 中文导演 Skill：自动完成任务路由、素材绑定、时间轴、镜头声音、连续性和失败诊断；附零 Token 精简网页版。
```

**Topics**

```text
seedance seedance-2-5 jimeng bytedance ai-video video-generation
text-to-video image-to-video video-editing multimodal prompt-engineering
agent-skills generative-ai chinese prompt-tools
```

## 发布步骤

```bash
git add .
git commit -m "feat: launch Seedance 2.5 Director"
git remote add origin https://github.com/HaoXuanAce/seedance-2.5-director.git
git push -u origin main
```

## 仓库设置

- About：填写 Description 和 Topics，Pages 部署前 Website 留空；首页勾选 Releases 和 Deployments，不勾选 Packages；
- Features：启用 Issues 与 Discussions；
- Social preview：直接上传 `assets/social-preview-skill.png`（1280×640，小于 1 MB）；
- Website：部署 `.github/workflows/pages.yml` 后填写零 Token 精简网页版地址；
- Ruleset：首发时禁止强制推送和删除 `main`，有外部贡献后再要求 `validate` 通过；
- Releases：创建 `v0.1.0`，正文直接摘取 `CHANGELOG.md`；
- Discussions 分类：案例展示、提示词求助、参数更新、路线图；
- Issue labels：`prompt-case`、`needs-verification`、`platform-jimeng`、`platform-byteplus`、`good-first-issue`。

完整渠道文案、发布节奏和首月指标见 [中国 GitHub 用户发布与增长手册](china-launch-playbook.md)。

## 首发内容建议

不要只发一句“开源了”。用一个完整的 Skill 使用过程展示价值：

1. 展示一条安装命令；
2. 直接在 AI 工具中说创意和素材；
3. 展示 Skill 自动路由任务、绑定素材和安排时间轴；
4. 展示可直接粘贴的最终提示词和成片对比；
5. 最后说明不消耗 Token 的网页版只是备用精简版。

推荐标题：

```text
我把 Seedance 2.5 的导演工作流做成了 Agent Skill：安装进 AI 工具，直接说需求
```

首发渠道可优先覆盖：即梦相关社群、小红书 AI 视频创作者、掘金、V2EX、知乎、B 站动态和 GitHub 中文社区。不同渠道改写开头，不要机械复制同一篇推广文。

## 第一批社区任务

适合标记 `good-first-issue`：

- 提交一条真实跑通的餐饮广告 Prompt；
- 补充汽车运镜模板；
- 为 Prompt Linter 增加“台词字数/时间”提醒；
- 把一个长模板压缩成 8 秒稳定版；
- 核验即梦网页端最新素材额度并附截图；
- 为 README 增加真实成片画廊。

## Star 之后更重要的事

持续维护的核心指标不是模板数量，而是：

- 有多少案例附真实平台、日期和成片；
- 同一种失败是否有可复现的最小修复；
- 模型更新后参数能否快速核验；
- 新手能否在 60 秒内得到第一条可用提示词；
- 贡献者能否只新增一个文件就扩展新行业。
