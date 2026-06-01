# 修仙之路 · 登临仙王 🧘

一个在浏览器中运行的修仙题材文字/像素 RPG 游戏。

## 🎮 玩法

- **修炼**：点击修炼按钮或按空格键积累灵力
- **突破**：灵力攒满后突破到下一境界
- **装备**：用灵石购买武器、护甲、法宝
- **炼丹**：采集灵草炼制丹药，加速修炼
- **秘境**：进入随机地牢探索，回合制战斗，击败妖兽获取资源
- **宗门**：元婴期后可开宗立派，招收弟子

## 🏔 境界

凡人 → 练气期 → 筑基期 → 金丹期 → 元婴期 → 化神期 → 渡劫期 → 大乘期 → 仙王

渡劫期开始每次突破需经历天劫（躲避雷劫小游戏）。

## 🚀 运行

### 最简单方式（仅游戏，无 AI 生图）

```bash
# 用 HTTP 服务器打开（file:// 协议无法加载图片）
python -m http.server 8899
# 浏览器打开 http://localhost:8899/index.html
```

游戏内置 Canvas 像素角色，无需额外依赖即可游玩。

### AI 角色生图（可选）

如果你想为每个境界生成 AI 角色形象：

```bash
# 1. 配置 API Key
cp genimg.example.py genimg.py
# 编辑 genimg.py，填入你的豆包 API Key

# 2. 启动生图服务
python img_server.py

# 3. 启动游戏服务器
python -m http.server 8899

# 4. 打开浏览器 http://localhost:8899/index.html
# 进入游戏后，点击「生成角色形象」按钮
```

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| `index.html` | 游戏主体（单文件，包含全部逻辑） |
| `genimg.example.py` | AI 生图脚本模板 |
| `img_server.py` | 生图 HTTP 服务 |
| `char_0.png` | 示例角色图（凡人境界） |

## 🛠 技术栈

- 纯 HTML/CSS/JS（无框架）
- Canvas 像素画角色
- localStorage 存档
- 可选：豆包 Seedream API 生成角色形象

## 📝 License

MIT
