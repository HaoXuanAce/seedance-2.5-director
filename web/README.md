# Seedance Prompt 工作台

一个完全本地、零依赖的中文 Seedance 2.5 Prompt Builder。

## 打开方式

最简单：双击 `web/index.html`。

本地服务器方式：

```bash
python3 -m http.server 8000
```

浏览器访问：

```text
http://127.0.0.1:8000/web/
```

## 发布为在线演示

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

浏览器评分器用于快速结构检查，规则比 Python 版更轻量。正式检查建议运行：

```bash
python3 tools/prompt_lint.py prompt.txt --duration 15 --platform jimeng
```

平台参数会变化；工作台中的提醒基于仓库最后核验信息，提交生成前仍需检查当前平台界面。
