"""week02 的对话和向量入口。直接运行仅做本机检查，不发送对话请求。"""

from training_config import CHAT_MODEL, EMBEDDING_MODEL, chat, get_chat_client, get_embeddings

__all__ = ["CHAT_MODEL", "EMBEDDING_MODEL", "chat", "get_chat_client", "get_embeddings"]


if __name__ == "__main__":
    with get_chat_client() as client:
        print(f"已读取对话配置 {CHAT_MODEL}（{client.base_url.host}），未发送请求")
    model = get_embeddings()
    document = model.embed_documents(["LoRA 微调只训练少量新增参数。"])[0]
    query = model.embed_query("如何降低微调成本？")
    print(f"本地模型 {EMBEDDING_MODEL}，文档 {len(document)} 维，问题 {len(query)} 维")
