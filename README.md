# pairwise-spellcheck-dict

## 领域

应用开发

## 主题

拼写检查与自定义词典

## 说明

偏移按文本版本重映射、结果按任务代次、任务按文档绑定。

## 目录

- `desktop/__init__.py`
- `desktop/spellcheck.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_spellcheck.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
