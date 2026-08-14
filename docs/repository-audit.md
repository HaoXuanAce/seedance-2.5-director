# 面向中国 GitHub 用户的仓库审计

审计日期：2026-08-13。这里记录发布前的优势、已修复问题和仍需维护者完成的外部事项。

## 当前定位

仓库以“安装到 AI 工具的 Seedance 2.5 中文 Agent Skill”为唯一主定位，突出四个可以被立即感知的差异：

1. 面向中文语境和即梦用户，不需要先翻译国外术语；
2. 安装后可以直接用自然语言提需求，Agent 自动路由任务；
3. Skill 根据任务按需读取知识、模板、案例和失败排查；
4. 零 Token 精简网页版只作为不方便安装 Skill 时的备用入口。

参考的 Seedance 2.0 仓库用极简手动安装降低了门槛；现有 Seedance 2.5 同类仓库用大量视频预览建立证明。本项目选择“易体验 + 可诊断 + 可生产”的定位，避免复制它们已有的优势。

## 发布准备评分

以下是发布审计，不是行业基准测试：

| 维度 | 状态 | 说明 |
| --- | --- | --- |
| 首屏定位 | 良好 | 已明确为安装到 AI 工具的中文 Agent Skill |
| 新手体验 | 良好 | 首屏直接提供安装命令、调用示例和输出说明 |
| 内容覆盖 | 良好 | 19 模块、29 模板、20 案例、30 配方 |
| 工程可信度 | 良好 | 29 项测试、CI、Schema、项目渲染和仓库检查 |
| 视觉辨识度 | 良好 | Skill 主定位首图、场记板视觉和 1280×640 社交预览 |
| 社区协作 | 良好 | Bug、建议、求助、实测案例表单与贡献规范 |
| 分发能力 | 良好 | 本地安装器、可复现 `.skill` 包、Release 自动上传 |
| GitHub 发现 | 待发布配置 | Description、Topics、Website 需要仓库创建后设置 |
| 结果证据 | 需要补强 | 20 个首批案例仍为待实测，缺真实成片对比 |

## 已修复的高影响问题

- README 首屏改成“Skill 定位 + 一条安装命令 + 直接调用示例”；
- 明确网页版是不调用 AI、不消耗 Token 的备用精简版；
- 增加与普通 Prompt 合集的清晰对比；
- 明确本项目只生成 Prompt，不调用模型、不索取凭证；
- 增加非官方声明、商标归属和案例状态说明；
- 去除 README 中发布前用户名占位符；
- 增加安全的一键本地安装器和覆盖保护；
- 增加 Release `.skill` 自动打包；
- 合并重复案例 Issue，补齐 Bug、建议和求助入口；
- 增加 GitHub Pages 手动部署工作流；
- 社交预览从通用紫色 AI 风重做为电影场记板视觉；
- CI 增加 Web 语法、结构化项目、安装计划、图片尺寸和 README 统计检查；
- 增加中国渠道发布节奏、标题、文案、关键词和指标。

## 发布前仍然必须完成

### P0：决定 Star 转化的事项

1. 用真实 Seedance 2.5 入口跑通至少 3 个代表案例；
2. 给案例附平台、日期、素材职责、生成轮数和失败修复；
3. 准备一段 30-60 秒“安装 Skill → 说需求 → 获得提示词 → 对比成片”的演示视频；
4. 在 `HaoXuanAce` 账号下创建 `seedance-2.5-director` 远程仓库；
5. 上传 `assets/social-preview-skill.png`；
6. 部署 Pages，把在线工作台地址加入 About；
7. 开启 Discussions、Secret scanning、Push protection 和私密漏洞报告。

没有真实结果时可以发布，但不建议用“碾压”“成功率”“最好用”等无法证明的表述。真实案例是当前最有价值的下一步。

### P1：首周完成

- 建立 5-8 个带清晰验收的 `good-first-issue`；
- 发布第一个真实失败诊断；
- 根据真实提问补 FAQ；
- 用一个小版本回应首批用户，而不是继续堆模板数量；
- 向中文开源推荐渠道投稿，并附可验证演示。

### P2：首月完成

- 建立版本化平台兼容矩阵；
- 收集 5-10 个社区实测案例；
- 记录站外渠道、仓库访问、Star、Clone、Issue 和回访；
- 决定是否做中英双语入口，不让英文内容稀释中文主定位。

## 审计依据

- GitHub 建议 README 说明项目用途、价值、使用方式、帮助入口和维护者，并配套许可证、贡献指南与行为准则：[About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)。
- GitHub Topics 用于帮助用户发现同类项目，Topic 应使用小写、数字和连字符，最多 20 个：[Classifying a repository with topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)。
- GitHub 推荐社交预览至少 640×320，最佳展示为 1280×640，且文件小于 1 MB：[Customizing your repository's social media preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)。
- GitHub 官方仓库实践强调 README、许可证、安全功能、贡献规范和受保护分支：[Best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)。
- 定位对照：[dexhunter/seedance2-skill](https://github.com/dexhunter/seedance2-skill)、[AtlasCloudAI/awesome-seedance-2.5-prompts-skills](https://github.com/AtlasCloudAI/awesome-seedance-2.5-prompts-skills)。
