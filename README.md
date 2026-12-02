# pairwise-regenerate-branch

## 领域

应用开发

## 主题

重新生成与分支管理

## 说明

旧内容按保留替换、版本按分支追加、上下文按分支隔离。

## 目录

- `ai/__init__.py`
- `ai/regenerate.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_regenerate.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
