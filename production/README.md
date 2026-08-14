# 项目级生产工具包

当一个项目超过一条视频、一个角色或一个产品时，不要把所有信息重复塞进每条 Prompt。先建立稳定的项目资料，再让每条镜头只引用需要的部分。

| 文件 | 用途 |
| --- | --- |
| [creative-brief.md](creative-brief.md) | 对齐受众、唯一信息、渠道、成功标准与权利边界 |
| [asset-manifest.csv](asset-manifest.csv) | 记录素材文件、上传顺序、职责、排除项和授权 |
| [character-bible.md](character-bible.md) | 锁定人物身份、造型、声音、动作和不可变化属性 |
| [product-bible.md](product-bible.md) | 锁定产品结构、材质、Logo、允许变化和卖点证据 |
| [generation-log.csv](generation-log.csv) | 记录平台、Prompt 版本、参数、结果、问题和下一步 |
| [review-scorecard.md](review-scorecard.md) | 用六维评分评审生成结果 |

## 推荐流程

1. 填创意简报；
2. 建人物/产品 Bible；
3. 清理素材并填素材清单；
4. 从配方库选择模板；
5. 用 Web 工作台或 JSON 项目文件编排 Prompt；
6. 运行 Prompt Linter；
7. 每轮生成后写日志和评分；
8. 每次只修改一个主要变量；
9. 成片后把真实有效的结论回写为案例。

可直接从 [结构化项目示例](../projects/README.md) 开始，也可以打开 [Web 工作台](../web/README.md) 在浏览器中编排。
