# Codex Game Studios（本地适配版）

基于 Donchitos/Claude-Code-Game-Studios，保留原项目 MIT 许可与版权。
这是一份独立本地适配，不是原作者的官方 Codex 发行版。

## 使用

在 Codex 中打开本目录，然后发送 `$start`。也可以直接发送：

> 使用 `$prototype` 做一个 Three.js 3D 游戏，先和我确认玩法。

技能未显示时，让 Codex 读取 `.agents/skills/start/SKILL.md`。
本模板包含共享依赖，请使用整个目录，不要仅复制 skills 到全局。
本次没有修改任何全局 Codex 配置，也没有安装到其他项目。

## 支持范围

完整保留原版支持的类型和流程：Web（Canvas、Three.js、Phaser、PixiJS）、
Godot、Unity、Unreal，以及玩法设计、美术、音效、叙事、性能、QA 和发布准备。
本机实际引擎运行结果与结构适配分开记录，见交付报告。

## 保留和适配

- 保留 78 个技能、49 个专业角色，以及原版 Three.js/Web 构建和检查脚本。
- 技能位于 `.agents/skills/`；角色位于 `.agents/agents/`，由协调者读取并传给真实子代理。
- 去除技能/角色的模型绑定；沿用当前 Codex 会话配置。
- 配置预执行改为显式 shell 命令；提问、任务和协作映射到可用的宿主工具。
- 根及子目录使用 AGENTS.md；不依赖 Claude 的 @import 自动加载。
- Claude 权限配置与状态栏不携带。原 hooks 保留为显式适配检查，未注册自动事件。
- Codex 有本地工具时可运行；普通 ChatGPT 聊天不会因上传文件就获得本地工具。

运行要求和执行约束见 `.agents/docs/setup-requirements.md`、
`.agents/docs/codex-runtime.md`、`.agents/docs/codex-checks.md`。

## 验证

```text
python scripts/validate_codex.py
```

`studio-tests/` 保留上游的行为规格与测试素材；其中的历史模型、自动 hooks
及 CLI 假设不能当作本版的验收条件，也不代表已经执行了游戏测试。
当前适配的实际验证与局限记录在 `ADAPTATION-REPORT.md`。
