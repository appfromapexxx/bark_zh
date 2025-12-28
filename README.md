# Bark 中文文字轉語音

使用 [Bark](https://github.com/suno-ai/bark) 模型進行中文文字轉語音 (TTS)，支援 Apple Silicon Mac。

## 功能特色

- 🎙️ **自然語音合成** - 生成接近真人的中文語音
- 📝 **長文章支援** - 自動分句處理長篇文字
- 👥 **多角色對話** - 支援不同講者的對話場景
- 🍎 **Apple Silicon 支援** - 可在 Mac M1/M2/M3/M4 上執行

## 系統需求

- Python 3.9+
- macOS (Apple Silicon) 或 Linux/Windows (NVIDIA GPU)
- 記憶體：建議 16GB 以上
- 磁碟空間：約 5GB（用於模型下載）

## 安裝

使用 [uv](https://docs.astral.sh/uv/) 管理專案：

```bash
# 安裝相依套件
uv sync
```

## 使用方式

### 基礎範例

```bash
uv run basic_tts.py
```

將一段中文文字轉換成語音，輸出 `bark_6.wav`。

### 長文章版本

```bash
uv run long_text_tts.py
```

處理長篇文章，自動分句後逐句生成語音，最後合併輸出 `output_audio.wav`。

### 多角色對話

```bash
uv run multi_speaker_dialogue.py
```

模擬兩人對話場景，支援多位講者，輸出 `output_audio2.wav`。

## 專案結構

```
bark_zh/
├── pyproject.toml           # uv 專案配置
├── basic_tts.py             # 基礎文字轉語音
├── long_text_tts.py         # 長文章分句處理
└── multi_speaker_dialogue.py # 多角色對話模式
```

## 可用的中文語音

| Speaker ID | 說明 |
|------------|------|
| `v2/zh_speaker_0` ~ `v2/zh_speaker_9` | 中文語音預設 |

## 技術細節

### PyTorch 2.6+ 相容性

本專案已修正 PyTorch 2.6 的 `weights_only` 安全性變更問題，可正常載入 Bark 模型。

### Apple Silicon 支援

- 設定 `PYTORCH_ENABLE_MPS_FALLBACK=1` 啟用 MPS fallback
- 目前 Bark 主要使用 CPU 推論，未來可能支援 MPS 加速

## 注意事項

- 首次執行會自動下載模型（約 5GB）
- 使用 small 模型以降低記憶體需求
- Apple Silicon Mac 目前使用 CPU 推論，生成速度較慢但可正常運作

## 授權

MIT License
