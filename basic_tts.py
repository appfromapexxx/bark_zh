import os
import torch
import torchaudio

# 修正 PyTorch 2.6+ 的 weights_only 安全性限制
# Bark 模型來自官方，可以信任
torch.serialization.add_safe_globals([])
original_load = torch.load
torch.load = lambda *args, **kwargs: original_load(*args, **{**kwargs, 'weights_only': False})

# 啟用 MPS (Apple Silicon GPU) 加速
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

from bark import SAMPLE_RATE, generate_audio, preload_models
from scipy.io.wavfile import write as write_wav

# download and load all models
preload_models(
    text_use_small=True,
    coarse_use_small=True,
    fine_use_gpu=True,
    fine_use_small=True,
)

# generate audio from text
text_prompt = """
各位观众朋友大家好. 这里是程式猿R法的频道.
首先很开心大家点击我这支影片.
我的影片主要是介绍一些实用的手机APP软体跟网站工具.
在这个平台分享给大家.
"""
audio_array = generate_audio(text_prompt, history_prompt="v2/zh_speaker_6")

# save audio to disk
write_wav("bark_6.wav", SAMPLE_RATE, audio_array)