"""在各自的周目录运行 python -m training_config 即可做离线检查。"""

import os
import platform
import sys
from pathlib import Path

from . import CHAT_MODEL, EMBEDDING_MODEL, get_chat_client, get_embeddings


def main():
    os.environ["HF_HUB_OFFLINE"] = "1"
    print(f"Python {platform.python_version()} · {Path(sys.prefix).parent.name}")
    print(f"解释器 {sys.executable}")
    with get_chat_client() as client:
        print(f"百炼 {CHAT_MODEL} · {client.base_url.host}（仅检查配置，不发送请求）")
    embeddings = get_embeddings()
    document = embeddings.embed_documents(["订单已发货，可在订单详情中查询物流。"])[0]
    query = embeddings.embed_query("怎样查看物流？")
    if not document or len(document) != len(query):
        raise RuntimeError("文档和问题的向量维度异常")
    print(f"本地向量 {EMBEDDING_MODEL} · {len(query)} 维")


if __name__ == "__main__":
    main()
