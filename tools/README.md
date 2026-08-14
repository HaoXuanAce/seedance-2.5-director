# 本地工具

全部工具只使用 Python 标准库，不调用模型、不上传 Prompt，也不要求 API Key。

## 安装 Agent Skill

在仓库根目录执行：

```bash
python3 tools/install_skill.py --target agents
```

其他常见目标：

```bash
python3 tools/install_skill.py --target claude
python3 tools/install_skill.py --target codex
python3 tools/install_skill.py --target custom --path /绝对路径/seedance-2-5-director
```

脚本不会静默覆盖已有目录。先用 `--dry-run` 查看操作；确认更新时使用 `--force`。目标必须是名为 `seedance-2-5-director` 的专用目录，避免误覆盖宽泛路径。

## 打包 Release Skill

```bash
python3 tools/package_skill.py
```

默认生成 `dist/seedance-2-5-director-v<版本>.skill`。归档内容顺序和时间戳固定，便于复现与比较；不包含缓存文件。发布 GitHub Release 时，`package-release-skill` 工作流会先执行全部验证，再自动上传带标签名的 `.skill` 文件。

## Prompt Linter

`prompt_lint.py` 是一个零依赖静态检查器。它不评价创意审美，也不调用任何模型；它负责在消耗生成积分前发现结构问题。

## 用法

```bash
python3 tools/prompt_lint.py prompt.txt --duration 15 --platform jimeng
```

从标准输入读取：

```bash
pbpaste | python3 tools/prompt_lint.py --duration 30 --platform byteplus
```

JSON 输出：

```bash
python3 tools/prompt_lint.py prompt.txt --duration 15 --json
```

严格模式会把警告也作为非零退出码，适合 CI：

```bash
python3 tools/prompt_lint.py prompt.txt --duration 15 --strict
```

对语速较慢的情绪短剧，可以收紧中文台词阈值：

```bash
python3 tools/prompt_lint.py drama.txt --duration 20 --max-dialogue-cps 3
```

退出码：

- `0`：没有结构性错误；可能仍有警告；
- `1`：发现时间超限、任务冲突或平台额度等错误；
- `2`：命令参数或输入文件错误。

## 检查内容

- 时间轴是否从 0 秒连续覆盖目标时长；
- 是否存在区间空档、重叠或超时；
- 一镜到底与快切、固定镜头与移动镜头等冲突；
- 素材引用是否带有职责描述；
- 即梦/BytePlus 已公开的引用数量上限；
- 起始状态、镜头、声音、连续性和结束状态是否出现。
- 中文台词字数是否可能超过可自然朗读的时长；
- 有对白时是否声明字幕策略；
- 是否堆叠过多抽象质量词或负向约束。

## 已知边界

这是启发式检查器：同一个关键词出现在不同时间段时可能产生保守警告；没有关键词也不代表提示词一定错误。最终应结合 [排错手册](../references/troubleshooting.md) 和实际生成结果判断。

## 配方搜索与推荐

列出全部配方：

```bash
python3 tools/recipe_cli.py list
```

按字段搜索：

```bash
python3 tools/recipe_cli.py search --category automotive
python3 tools/recipe_cli.py search 编辑 --task video-edit
```

用自然语言推荐：

```bash
python3 tools/recipe_cli.py recommend "小红书15秒汽车广告" --duration 15 --aspect 9:16
```

查看完整配方元数据：

```bash
python3 tools/recipe_cli.py show automotive-exterior-15s
```

加 `--json` 可用于其他程序或 Agent 工作流。

## JSON 项目渲染

把 Prompt 作为可版本管理的项目文件：

```bash
python3 tools/project_cli.py validate projects/coffee-ad.project.json
python3 tools/project_cli.py summary projects/coffee-ad.project.json
python3 tools/project_cli.py render projects/coffee-ad.project.json
python3 tools/project_cli.py render projects/coffee-ad.project.json -o coffee-final.txt
```

结构定义见 [project.schema.json](../schemas/project.schema.json)，团队工作表见 [production/](../production/README.md)。


## Web 工作台

不想写命令时，直接打开 [web/index.html](../web/index.html)。它支持素材绑定、时间轴、评分、复制、下载和本地草稿保存。
