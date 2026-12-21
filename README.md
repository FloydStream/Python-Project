# CS Esports Player Guessing Game

基于 Python 和 Pygame 的 CS 电竞选手竞猜游戏，借鉴 Blast.tv 的竞猜形式，支持键盘和语音输入。

## 游戏截图

### 猜测界面

![猜测界面](screenshots/gameplay.png)

### 启动界面

![启动界面](screenshots/start.jpg)

### 获胜界面

![获胜界面](screenshots/result.png)

## 功能

- Noob 和 Expert 两种难度，分别使用 18 条和 553 条选手数据。
- 随机选择目标选手，最多猜测 5 次。
- 根据姓名、战队、国家、Major 参赛次数、年龄和角色提供颜色及数值方向提示。
- 输入联想与键盘选择，支持麦克风输入。
- 使用 SpeechRecognition 调用 Google 语音识别，结合昵称变体和最长公共子序列匹配选手 ID。
- 游戏结束后可打开选手的 HLTV 页面。

## 安装与运行

在项目目录执行

```bash
python -m venv .venv
```

激活虚拟环境后执行

```bash
python -m pip install -r requirements.txt
python main.py
```

语音功能需要麦克风和网络连接，音频会发送到 Google 语音识别服务。PyAudio 的安装可能需要系统音频依赖。键盘输入无需使用语音服务。

## 操作

在启动页面选择 Noob 或 Expert。点击输入框输入选手 ID，使用上下方向键选择建议，按 Enter 提交，也可以点击建议。点击麦克风按钮启动语音输入，识别结果会填入输入框。

## 项目结构

- `main.py` 游戏逻辑、界面和语音处理
- `players.json`、`players_ez.json` 选手数据
- `image/` 启动界面与爱心图片
- `flags/` 国旗图片
- `flag.py` 国旗下载和打包辅助脚本，运行前需安装 requests 和 Pillow
- `test_game.py` 数据、比较逻辑、查找与资源检查

## 测试

```bash
python -m unittest -v
```

选手数据为仓库内的静态快照，战队等信息可能随时间变化。
