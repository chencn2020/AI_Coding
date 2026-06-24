from __future__ import annotations

import shutil
from pathlib import Path
from typing import Iterable, List, Optional, Union


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = Path(__file__).resolve().parent / "templates"
NOTEBOOK_DIRS = (
    "attention_interview_notebooks",
    "position_encoding_interview_notebooks",
    "activation_norm_interview_notebooks",
)


def _iter_template_notebooks() -> Iterable[Path]:
    for notebook_dir in NOTEBOOK_DIRS:
        template_dir = TEMPLATE_ROOT / notebook_dir
        yield from sorted(template_dir.glob("*.ipynb"))


def list_resettable_notebooks() -> List[str]:
    """List notebook paths that can be restored from templates."""
    return [
        str(template_path.relative_to(TEMPLATE_ROOT))
        for template_path in _iter_template_notebooks()
    ]


def reset_notebooks(
    notebooks: Iterable[Union[Path, str]],
    root: Optional[Union[Path, str]] = None,
) -> List[Path]:
    """Restore selected practice notebooks from pristine templates."""
    target_root = Path(root) if root is not None else ROOT
    restored: List[Path] = []

    for notebook in notebooks:
        relative_path = Path(notebook)
        template_path = TEMPLATE_ROOT / relative_path
        target_path = target_root / relative_path
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(template_path, target_path)
        restored.append(target_path)

    return restored


def reset_all_notebooks(root: Optional[Union[Path, str]] = None) -> List[Path]:
    """Restore practice notebooks from pristine templates."""
    return reset_notebooks(list_resettable_notebooks(), root=root)


def show_reset_button() -> None:
    """Display a notebook selector and button for resetting selected notebooks."""
    try:
        import ipywidgets as widgets
        from IPython.display import Markdown, display
    except Exception:
        print("ipywidgets 不可用，不能显示选择器。")
        print("你可以运行下面两行重置指定 notebook：")
        print("from practice_reset.reset_notebooks import reset_notebooks")
        print('reset_notebooks(["activation_norm_interview_notebooks/05_rmsnorm_from_scratch.ipynb"])')
        return

    options = list_resettable_notebooks()
    selector = widgets.SelectMultiple(
        options=options,
        value=(),
        rows=min(12, max(4, len(options))),
        description="Notebooks",
        disabled=False,
        layout=widgets.Layout(width="720px"),
        style={"description_width": "initial"},
    )
    button = widgets.Button(
        description="重置选中的 notebook",
        button_style="danger",
        icon="refresh",
        tooltip="只把选中的 notebook 恢复到原始 TODO 模板",
    )
    select_all_button = widgets.Button(description="选择全部")
    clear_button = widgets.Button(description="清空选择")
    output = widgets.Output()

    def on_select_all(_) -> None:
        selector.value = tuple(options)

    def on_clear(_) -> None:
        selector.value = ()

    def on_click(_) -> None:
        with output:
            output.clear_output()
            selected = list(selector.value)
            if not selected:
                print("请先选择至少一个 notebook。")
                return
            restored = reset_notebooks(selected)
            print(f"已重置 {len(restored)} 个 notebook。")
            for path in restored:
                print(path.relative_to(ROOT))
            print("如果这些 notebook 正在编辑器里打开，请重新打开或 Reload 文件。")

    select_all_button.on_click(on_select_all)
    clear_button.on_click(on_clear)
    button.on_click(on_click)
    display(Markdown("先选择要重置的 notebook，再点击按钮。只有选中的文件会被模板覆盖。"))
    display(selector)
    display(widgets.HBox([select_all_button, clear_button, button]))
    display(output)
