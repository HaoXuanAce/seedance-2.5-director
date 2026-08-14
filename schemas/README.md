# 数据结构

| Schema | 对应数据 | 用途 |
| --- | --- | --- |
| [project.schema.json](project.schema.json) | `projects/*.project.json` | 描述一个可验证、可渲染的 Prompt 项目 |
| [recipe.schema.json](recipe.schema.json) | `library/recipes.json` | 描述配方索引与素材/风险元数据 |

当前 CLI 实现了关键业务校验，例如时间轴连续、平台素材额度、文件路径和重复 ID。JSON Schema 方便编辑器补全和第三方集成；两者职责互补。

## 兼容性

- 使用 JSON Schema Draft 2020-12；
- 项目文件默认拒绝未知顶层字段，避免拼写错误悄悄进入生产；
- 增加可选字段属于向后兼容变化；
- 删除字段、修改含义或改变类型属于破坏性变化，需要迁移说明；
- 新字段必须有明确消费者，不能只为“未来可能用到”提前抽象。

## 编辑器

支持 JSON Schema 的编辑器可手动关联 Schema。项目样例见 [projects/README.md](../projects/README.md)，内容包升级流程见 [扩展指南](../docs/extension-guide.md)。

