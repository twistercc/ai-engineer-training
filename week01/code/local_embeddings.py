"""两个练习共用的本地中文向量模型。"""

import os
from functools import lru_cache

from huggingface_hub import hf_hub_download
from langchain_huggingface import HuggingFaceEmbeddings

MODEL_NAME = "BAAI/bge-small-zh-v1.5"
MODEL_REVISION = "7999e1d3359715c523056ef9478215996d62a620"


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    """首次下载模型，后续从 Hugging Face 本机缓存加载。"""
    # 小批量练习使用单线程分词，避免 macOS 启动子进程时出现并行分词警告。
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    # 固定版本后，已有文件直接命中本地缓存，只下载缺失的文件。
    for filename in (
        "1_Pooling/config.json",
        "config.json",
        "config_sentence_transformers.json",
        "modules.json",
        "sentence_bert_config.json",
        "special_tokens_map.json",
        "tokenizer.json",
        "tokenizer_config.json",
        "vocab.txt",
        "model.safetensors",
    ):
        hf_hub_download(MODEL_NAME, filename, revision=MODEL_REVISION, token=False)

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={"device": "cpu", "revision": MODEL_REVISION, "local_files_only": True},
        encode_kwargs={"normalize_embeddings": True},
        # BGE 的检索指令只用于问题，文档保留原文。
        query_encode_kwargs={
            "prompt": "为这个句子生成表示以用于检索相关文章：",
            "normalize_embeddings": True,
        },
    )


if __name__ == "__main__":
    model = get_embeddings()
    document = model.embed_documents(["Jira 适合敏捷开发团队。"])[0]
    query = model.embed_query("敏捷项目管理可以用什么工具？")
    print(f"本地模型 {MODEL_NAME}，文档 {len(document)} 维，问题 {len(query)} 维")
