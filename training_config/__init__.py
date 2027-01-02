"""课程共用的百炼对话和本地向量配置。导入时不联网，也不改进程环境。"""
import os
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parent.parent
_settings = dotenv_values(ROOT / ".env", interpolate=False)
CHAT_MODEL = _settings.get("CHAT_MODEL") or "qwen4-max"
EMBEDDING_MODEL = _settings.get("EMBEDDING_MODEL") or "BAAI/bge-small-zh-v1.5"


def api_key() -> str:
    """只读取仓库自己的百炼密钥，避免误用其他项目的 OpenAI 密钥。"""
    key = _settings.get("DASHSCOPE_API_KEY") or os.getenv("DASHSCOPE_API_KEY") or _settings.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("请在仓库根目录 .env 中配置百炼 DASHSCOPE_API_KEY")
    return key


def base_url() -> str:
    url = _settings.get("OPENAI_API_BASE") or "https://dashscope.aliyuncs.com/compatible-mode/v1"
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname not in {
        "dashscope.aliyuncs.com", "dashscope-intl.aliyuncs.com", "dashscope-us.aliyuncs.com"
    }:
        raise ValueError("请检查 .env 中的百炼 HTTPS 地址")
    return url.rstrip("/")


def configure_dashscope() -> None:
    """仅供自动从环境变量读取密钥的百炼 SDK 使用。"""
    key = api_key()
    os.environ["DASHSCOPE_API_KEY"] = key
    os.environ["TONGYI_API_KEY"] = key


def get_chat_client():
    from openai import OpenAI

    return OpenAI(api_key=api_key(), base_url=base_url())


def chat(prompt: str) -> str:
    """调用百炼。执行本函数会消耗对话额度。"""
    with get_chat_client() as client:
        result = client.chat.completions.create(
            model=CHAT_MODEL, messages=[{"role": "user", "content": prompt}]
        )
    return result.choices[0].message.content or ""


@lru_cache(maxsize=1)
def get_embeddings():
    """复用本机缓存，所有周共用同一份向量模型。"""
    from .embeddings import build_embeddings

    return build_embeddings(EMBEDDING_MODEL)


@lru_cache(maxsize=1)
def get_llama_embeddings():
    from llama_index.embeddings.langchain import LangchainEmbedding

    return LangchainEmbedding(get_embeddings())
