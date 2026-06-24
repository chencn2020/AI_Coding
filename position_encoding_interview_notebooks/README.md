# Position Encoding 面试手撕题 Notebook 版

这套 notebook 单独覆盖位置编码。它和 attention 强相关，但更适合作为独立章节：先写经典绝对位置编码，再写 RoPE，最后写 Qwen 系列多模态位置编码。

## 题目顺序
1. `01_sinusoidal_positional_encoding.ipynb`：Transformer 原始 sinusoidal position encoding。
2. `02_rope_rotary_embedding.ipynb`：RoPE cache、`rotate_half` 和 q/k rotary application。
3. `03_qwen_mrope_position_ids.ipynb`：Qwen2-VL / Qwen2.5-VL 风格 M-RoPE 的三维 position ids。
4. `04_qwen_mrope_apply.ipynb`：简化版 Qwen M-RoPE cache 构造和应用。
5. `05_qwen_temporal_position_encoding.ipynb`：Qwen2.5-VL absolute time encoding 与 Qwen2.5-Omni TMRoPE 的简化时间对齐题。

## 练习方式
每个 notebook 都是：import 单独一格；每个 TODO 函数和对应测试在同一个代码格；参考答案在最后。建议按顺序运行 import，然后每写完一个模块就运行当前代码格，不要直接 Run All。

如果想清空已经写过的练习代码，打开 `../00_reset_practice.ipynb`，运行里面的代码格后点击“一键重置练习代码”按钮。

## 参考来源
- Qwen2-VL paper: https://arxiv.org/abs/2409.12191
- Qwen2.5-VL technical report: https://arxiv.org/abs/2502.13923
- Qwen2.5-Omni technical report: https://arxiv.org/abs/2503.20215
- Hugging Face Qwen2-VL model implementation: https://github.com/huggingface/transformers/blob/main/src/transformers/models/qwen2_vl/modeling_qwen2_vl.py
