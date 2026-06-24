# Attention 面试手撕题 Notebook 版

这套 notebook 主要使用 PyTorch。每个 `.ipynb` 都按面试流程组织：

1. 主问题：面试官口吻给出题目和约束。
2. Import 代码格：所有 `import` 单独放在一个代码 block 中。
3. 模块化代码格：每个小函数或小模块的 TODO、测试函数、测试调用放在同一个代码 block 中。
4. 追问编码题：每个追问继续拆成小模块，每个模块都能单独运行并得到反馈。
5. 参考答案：放在最后，包含解题思路、LaTeX 公式和参考实现。

题目默认输入合法，不刻意考察异常输入处理；参考答案也尽量保持面试手写代码的简洁风格。

代码格首尾不保留多余空行；import 格也不在末尾留空白行。

建议练习方式：按顺序运行 import，然后每写完一个代码 block，就直接运行当前 block 的测试。不要直接 Run All；后面的 TODO 还没写完会主动抛出 `NotImplementedError`。

位置编码已经单独拆到 `../position_encoding_interview_notebooks`。它和 attention 配套练习，但后续会独立扩展 RoPE、Qwen M-RoPE、TMRoPE 等题目。

如果想清空已经写过的练习代码，打开 `../00_reset_practice.ipynb`，运行里面的代码格后点击“一键重置练习代码”按钮。
