# 机器可读配方库

`recipes.json` 是模板与案例的检索索引，不保存大段 Prompt。它服务于命令行推荐、Agent 路由、未来 Web 筛选器和第三方集成。

## 当前规模

- 30 条配方；
- 覆盖生成、编辑、延长、分镜、关键帧等任务；
- 每条包含模板、案例、素材要求和风险标签；
- Schema：[`schemas/recipe.schema.json`](../schemas/recipe.schema.json)。

## 查询

```bash
python3 tools/recipe_cli.py list
python3 tools/recipe_cli.py search --category medical
python3 tools/recipe_cli.py recommend "20秒企业研发招聘品牌片" --duration 20 --aspect 16:9
python3 tools/recipe_cli.py show corporate-employer-brand-20s
```

机器消费时加 `--json`。CLI 不访问网络，也不调用模型。

## 版本规则

- `schema_version` 只在字段结构改变时升级；
- 内容增删只更新 `last_verified` 和 Changelog；
- `id` 发布后保持稳定，标题可以优化；
- 删除配方前至少保留一个版本周期的迁移说明；
- 模板或案例移动时同步更新路径，并运行仓库检查器；
- 平台能力变化不应直接删除历史案例，应标注核验状态。

新增方式见 [扩展指南](../docs/extension-guide.md)。

