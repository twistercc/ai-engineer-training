"""课程共用的本地中文向量模型。"""

import os

from huggingface_hub import hf_hub_download
from langchain_huggingface import HuggingFaceEmbeddings

DEFAULT_MODEL = "BAAI/bge-small-zh-v1.5"
MODEL_REVISION = "7999e1d3359715c523056ef9478215996d62a620"


def build_embeddings(model_name: str) -> HuggingFaceEmbeddings:
    """首次下载模型，后续从 Hugging Face 本机缓存加载。"""
    # 小批量练习使用单线程分词，避免 macOS 启动子进程时出现并行分词警告。
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    if model_name != DEFAULT_MODEL:
        # 其他模型使用各自的文件布局和查询约定，不能套用 BGE 的版本或指令。
        return HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )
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
        hf_hub_download(model_name, filename, revision=MODEL_REVISION, token=False)

    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={"device": "cpu", "revision": MODEL_REVISION, "local_files_only": True},
        encode_kwargs={"normalize_embeddings": True},
        # BGE 的检索指令只用于问题，文档保留原文。
        query_encode_kwargs={
            "prompt": "为这个句子生成表示以用于检索相关文章：",
            "normalize_embeddings": True,
        },
    )
