# CS Esports Player Guessing Game

基于 Python 和 Pygame 的 CS 电竞选手竞猜小游戏，借鉴 Blast.tv 的选手竞猜形式，支持键盘与语音输入。

## 功能

- 随机抽取目标选手，提供 Noob 和 Expert 两个选手数据集。
- 最多猜测 5 次，按姓名、战队、国家、Major 参赛次数、年龄和角色展示比较结果。
- 支持昵称输入建议、键盘选择和麦克风语音输入。
- 使用 SpeechRecognition 调用 Google 语音识别，并结合昵称变体与最长公共子序列进行模糊匹配。
- 结束后可打开目标选手的 HLTV 页面。

## 项目结构

| 文件 | 用途 |
| --- | --- |
| `main.py` | 游戏界面、猜测逻辑和语音输入 |
| `players.json` | Expert 选手数据 |
| `players_ez.json` | Noob 选手数据 |
| `flag.py` | 下载、缩放并打包国旗图片的辅助脚本 |
| `flags_28x21.zip` | 国旗图片压缩包 |

## 本地运行

安装 Python 后，在项目目录安装依赖。

```bash
python -m pip install pygame SpeechRecognition PyAudio
python main.py
```

语音输入需要麦克风和网络连接。PyAudio 的安装可能需要根据操作系统配置音频依赖。

### 资源与已知限制

当前仓库缺少程序启动所需的 `image/begin.png`、`image/heart_full.png` 和 `image/heart_empty.png`。运行前需补齐这些文件。国旗路径 `FLAG_PATH` 在 `main.py` 中使用本机绝对路径，需修改为解压后的国旗目录。部分国家的文件名与数据名称可能需要统一。

## 实现说明

选手数据保存在 JSON 文件中。每次猜测会比较选手属性，并通过颜色和方向提示呈现匹配情况。语音输入在后台线程中执行，识别结果经过数字字母替换、常见发音变体和字符串相似度匹配后填入输入框。
