# Seedance 2.5 零 Token 精简网页版

这是 `seedance-2-5-director` Agent Skill 的备用精简版。它在浏览器中按固定规则组织 Seedance 2.5 提示词，不调用 AI 模型，因此不消耗 Token。

> [!IMPORTANT]
> 本项目的主体是 [Agent Skill](../SKILL.md)。网页版不具备 Skill 的意图理解、专业知识按需读取、失败诊断和方案取舍能力。优先按 [README 安装说明](../README.md#安装-skill) 安装 Skill；只在不方便使用 AI 工具时使用本页。

## 打开方式

直接使用在线版：

```text
https://haoxuanace.github.io/seedance-2.5-director/
```

下载仓库后，也可以直接双击 `web/index.html` 在本地打开。

## 发布为在线精简版

仓库包含手动触发的 GitHub Pages 工作流，不会在普通提交中自动部署：

1. 仓库 `Settings → Pages → Source` 选择 `GitHub Actions`；
2. 打开 `Actions → deploy-web-workbench → Run workflow`；
3. 部署完成后，把 Pages 地址加入仓库 About 的 Website，并放到 README 首屏；
4. 实测一次生成、复制、下载、刷新恢复和手机布局。

在线版本仍然是纯静态页面，没有后端和外部网络请求。GitHub Pages 环境下，页面会自动把“返回项目”和“发布说明”链接指向当前仓库。

## 功能

- 选择即梦、BytePlus 或其他平台；
- 选择文生、参考、首尾帧、编辑、延长、分镜、关键帧或白模任务；
- 动态添加图片、视频和音频素材职责；
- 使用连续整数秒时间轴编排动作、摄影和声音；
- 自动生成 DIRECTOR-8 结构的中文 Prompt；
- 检查时间轴、素材额度、镜头冲突、声音、连续性和结束状态；
- 一键载入完整咖啡广告案例；
- 复制、下载 Prompt；
- 自动保存当前草稿到浏览器 `localStorage`；
- 深色/浅色主题和移动端布局。

## 隐私

工作台没有网络请求，不上传 Prompt 或素材。它只保存文字表单到当前浏览器的本地存储。点击“清空”会移除当前草稿。

## 边界

浏览器版只做固定规则的快速结构检查，不具备 Agent Skill 的语义判断和专业知识路由能力。平台参数也会变化，提交生成前仍需检查当前平台界面。
