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
面向中国创作者的 Seedance 2.5 中文提示词系统：本地 Web 工作台、29类模板、素材绑定、30秒时间轴、编辑/延长、失败体检与 Agent Skill。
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
- Social preview：直接上传 `assets/social-preview.png`（1280×640，小于 1 MB）；
- Website：部署 `.github/workflows/pages.yml` 后填写 Web 工作台地址；
- Ruleset：首发时禁止强制推送和删除 `main`，有外部贡献后再要求 `validate` 通过；
- Releases：创建 `v0.1.0`，正文直接摘取 `CHANGELOG.md`；
- Discussions 分类：案例展示、提示词求助、参数更新、路线图；
- Issue labels：`prompt-case`、`needs-verification`、`platform-jimeng`、`platform-byteplus`、`good-first-issue`。

完整渠道文案、发布节奏和首月指标见 [中国 GitHub 用户发布与增长手册](china-launch-playbook.md)。

## 首发内容建议

不要只发一句“开源了”。用一个明确的前后对比展示价值：

1. 放出一条常见失败提示词；
2. 展示 Prompt Linter 抓到的 4 个问题；
3. 展示 DIRECTOR-8 修订后的版本；
4. 附一张成片关键帧或 10 秒前后对比；
5. 邀请社区提交自己实测的行业案例。

推荐标题：

```text
我把 Seedance 2.5 的提示词写法做成了一套开源“导演系统”，不再靠堆电影感词汇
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
