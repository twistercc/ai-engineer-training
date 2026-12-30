# 进入代码目录
```
cd week01
```

# 如何安装依赖
不管使用conda与否，我们都统一用uv来做依赖安装，一是因为它速度最快，二是因为比较好管理安装源
## 使用Conda的看这里
```
conda create --name ai-engineer-week01 python=3.11
conda activate ai-engineer-week01
pip install uv
uv pip install -r requirements.txt
```

## 不想使用Conda，想直接使用uv的看这里
```
pip install uv
uv sync --locked
source .venv/bin/activate 
```

# 设置环境变量
```
cp .env.example .env
```
然后打开.env，将里面的API KEY替换为自己的KEY，您可以访问：https://api.vveai.com 来获取Key，或使用其他自己喜欢的模型供应商，比如: https://openrouter.ai
```
OPENAI_API_KEY=replace-me-to-your-own-key>
```

## LangGraph 和 LlamaIndex 的本地向量检索

两个练习都用 `BAAI/bge-small-zh-v1.5` 在本机 CPU 上生成 512 维向量。首次运行会从 Hugging Face 下载约 96 MB 的模型文件，保存在用户缓存中。两个练习共用同一份缓存，不需要百炼 Embedding 密钥。

在 `week01` 下运行以下命令，可以只检查文档和问题的向量维度，不会调用对话模型。

```bash
uv run --locked python code/local_embeddings.py
```

完整练习需要在本目录的 `.env` 中配置百炼的 `OPENAI_API_KEY` 和 `OPENAI_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1`。请勿提交密钥。可以直接在 PyCharm 中运行对应脚本，或从本目录执行以下命令。

```bash
uv run --locked python code/06-llamaindex.py
uv run --locked python code/05-2langgraph.py
```

- LlamaIndex 在本地索引 `docs` 下的资料，将问题和最相关的片段交给 `qwen4-max` 生成回答。
- LangGraph 使用 `qwen4-max` 逐段摘要、规划大纲和生成章节，单次运行会发起多次对话请求。摘要及新章节均通过本地模型写入 FAISS 索引。

缓存完整后，可以在命令前加 `HF_HUB_OFFLINE=1` 离线加载 BGE。完整练习的对话部分仍需联网并消耗百炼对话额度。
