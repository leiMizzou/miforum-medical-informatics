# 切换失败回退，净增 6 条能证明 13 个事件都恢复了吗？

[繁體中文](README.zh-Hant.md) · [English](README.en.md)

回退前，试运行的 40 分钟里发生了 13 个事件。新增 8 条，修改 3 条，撤销 2 条。按仍有效的记录算，净增 8 − 2 = 6。一次修改即便失败也不会改变这个数，但会留下错误的内容。

这是一道离线练习。下载本仓库后，在根目录用 Python 3.8 或更新版本执行以下命令。脚本只读随附的虚构数据，无需联网或安装第三方库。请勿填入真实数据。

```sh
cd labs/rollback-reconcile
python3 reconcile.py
python3 -m unittest -v
```

```text
net: expected +6, simulated +6
applied: 12/13
unresolved: E10
```

## 怎么找出 E10

打开 [example.csv](example.csv)。每行依次是事件号、动作、记录号、预期旧版本、目标版本和快照版本。`-` 表示没有这条记录。在这组数据中，一条记录只有一个事件。

1. 找到 `E10,edit,D10,v1,v2,v0`。修改要求从 v1 变为 v2，快照里却是 v0。脚本保留冲突，模拟时跳过这次修改。
2. 另两条修改、8 条新增和 2 条撤销都符合前提，共 12 项成功。13 项都有处理结果，其中 1 项未恢复。
3. 在练习副本里把 E10 最后一列改为 v1，单独重跑 `python3 reconcile.py`。现在成功 13/13，净增仍是 6。
4. 还原副本后只删去 E10 这一行。看似成功 12/12，净增还是 6。拿原始 13 个事件号独立核对，才能发现少了一笔。

[六项测试](test_reconcile.py)使用原始样本。这个模拟只检查独立事件的版本前提，不处理跨记录依赖或真实系统恢复。

[回退对账原题与算式](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/rollback-reconcile#replay) · [迁移核对背景文章](https://beta.miforum.net.cn/articles/post_326e4f2474e141e2a2b4ebadaff333a2) · [附件版本练习](../../cases/data-portability.md)
