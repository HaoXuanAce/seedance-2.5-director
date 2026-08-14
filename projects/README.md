# 可版本管理的 Prompt 项目

这里存放符合 [Project Schema](../schemas/project.schema.json) 的结构化项目。它们可以审查、比较、复用，再由 `project_cli.py` 渲染成自然中文提示词。

| 项目 | 场景 | 时长/画幅 | 重点 |
| --- | --- | --- | --- |
| [coffee-ad.project.json](coffee-ad.project.json) | 雨夜咖啡产品广告 | 15 秒 / 9:16 | 多模态绑定、声音触发、产品英雄镜头 |
| [rooftop-drama.project.json](rooftop-drama.project.json) | 天台双人情绪短剧 | 20 秒 / 9:16 | 人物位置、对白、道具和轴线连续 |

## 使用

```bash
python3 tools/project_cli.py validate projects/coffee-ad.project.json
python3 tools/project_cli.py summary projects/rooftop-drama.project.json
python3 tools/project_cli.py render projects/coffee-ad.project.json
```

复制现有 JSON 后只改当前项目真正需要的字段。不要为了“完整”增加没有消费方的抽象层；需要新的稳定字段时，应同时更新 Schema、CLI、测试和本页说明。

