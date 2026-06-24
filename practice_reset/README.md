# Practice Reset

`00_reset_practice.ipynb` 提供一个选择器和按钮，用 `practice_reset/templates` 里的原始模板覆盖选中的练习 notebook。

也可以在命令行指定要重置的 notebook：

```bash
python3 -c "from practice_reset.reset_notebooks import reset_notebooks; reset_notebooks(['activation_norm_interview_notebooks/05_rmsnorm_from_scratch.ipynb'])"
```

重置后，如果 notebook 已经在编辑器里打开，请重新打开或 Reload 文件。
