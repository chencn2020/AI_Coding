# Activation & Normalization 面试手撕题 Notebook 版

这套 notebook 单独覆盖常见激活函数、门控 FFN、LayerNorm 和 RMSNorm。它和 attention、position encoding 配套，但更适合作为独立专题：先从数值稳定的 sigmoid/softplus 开始，再写 GELU/SiLU/Mish，最后组合出现代 LLM 里常见的 RMSNorm + SwiGLU FFN block。

## 题目顺序
1. `01_sigmoid_softplus_bce.ipynb`：稳定 sigmoid、softplus、BCE with logits。
2. `02_gelu_silu_mish.ipynb`：GELU、tanh 近似 GELU、SiLU/Swish、Mish、QuickGELU。
3. `03_glu_geglu_swiglu_mlp.ipynb`：GLU、GEGLU、SwiGLU 和简化门控 MLP。
4. `04_layernorm_from_scratch.ipynb`：LayerNorm、任意 normalized_shape、简化 AdaLayerNorm。
5. `05_rmsnorm_from_scratch.ipynb`：RMSNorm、partial RMSNorm、混合精度 RMSNorm。
6. `06_prenorm_swiglu_block.ipynb`：RMSNorm + SwiGLU FFN 的 LLM pre-norm block，以及按序列分块计算。

## 练习方式
每个 notebook 都是：import 单独一格；每个 TODO 函数和对应测试在同一个代码格；参考答案在最后。建议按顺序运行 import，然后每写完一个模块就运行当前代码格，不要直接 Run All。

如果想清空已经写过的练习代码，打开 `../00_reset_practice.ipynb`，运行里面的代码格后选择本专题 notebook 重置。

## 参考来源
- LLaMA paper: https://arxiv.org/abs/2302.13971
- GLU Variants Improve Transformer: https://arxiv.org/abs/2002.05202
- Layer Normalization: https://arxiv.org/abs/1607.06450
- Root Mean Square Layer Normalization: https://arxiv.org/abs/1910.07467
- GELU: https://arxiv.org/abs/1606.08415
- Mish: https://arxiv.org/abs/1908.08681
