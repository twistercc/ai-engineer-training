# 项目总 README

本仓库为 “AI 工程化训练营” 的统一入口，汇总每周的课程资料、代码样例与练习项目。  
本文件仅为总览；每周的详细说明、运行步骤与依赖请务必进入对应周目录查看其 README。

# 重要说明

请进入每周目录查看更详细的 README


## Python 3.12 学习环境

各周使用独立的 uv 虚拟环境。在对应周目录执行 `uv sync --locked`，第 8 周需要完整依赖时加 `--all-extras`。在 PyCharm 中选择该周的 `.venv/bin/python`。

百炼密钥和模型名统一放在仓库根目录的 `.env`，字段见 [.env.example](.env.example)。请勿覆盖或提交已有的 `.env`。修改配置后重新启动脚本或 Notebook 内核。

第 1 周的对话和向量练习、第 2 周的模型检查已接入 [training_config](training_config/__init__.py)。其他周也可以在自己的练习中使用 `from training_config import chat, get_embeddings`。课程原版示例中直接指定的模型仍按原代码运行，可能调用收费的云服务。

在任一周目录执行 `uv run --no-sync python -m training_config` 可离线检查对话配置和已缓存的本地向量模型，不发送对话请求。

# 学习周目录
- 第 1 周：[`week01/README.md`](week01/README.md)
- 第 2 周：[`week02/README.md`](week02/README.md)
- 第 3 周：
    - LlamaIndex Notebook实验: [`week03/README.md`](week03/README.md)
    - Local Rag项目: [`week03-local-rag/README.md`](week03-local-rag/README.md)
    - QAnything项目解析: [`week03-qanything/README_zh.md`](week03-qanything/README_zh.md)
- 第 4 周：[`week04/README.md`](week04/README.md)
- 第 5 周：[`week05/README.md`](week05/README.md)
- 第 6 周：[`week06/README.md`](week06/README.md)
- 第 7 周：[`week07/README.md`](week07/README.md)
- 第 8 周：[`week08/README.md`](week08/README.md)
- 第 9 周：[`week09/README.md`](week09/README.md)
- 第 10 周：[`week10/README.md`](week10/README.md)

# 优秀作业示例
- [`homework_examples/`](homework_examples/README.md)


祝学习顺利！