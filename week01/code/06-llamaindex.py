"""用本地 BGE 检索资料，再让百炼 qwen4-max 流式回答。"""

import os
from pathlib import Path

from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from llama_index.embeddings.langchain import LangchainEmbedding
from llama_index.llms.openai_like import OpenAILike

from local_embeddings import MODEL_NAME, get_embeddings

WEEK_DIR = Path(__file__).resolve().parents[1]
load_dotenv(WEEK_DIR / ".env", override=True)


def main():
    print("正在解析文件...")
    documents = SimpleDirectoryReader(
        input_dir=str(WEEK_DIR / "docs"),
        file_metadata=lambda path: {"file_name": Path(path).name},
    ).load_data()

    # LlamaIndex 通过适配器复用 LangGraph 练习的本地模型，建索引和查询都在本机完成。
    print(f"正在用本地 {MODEL_NAME} 为 {len(documents)} 份文档创建索引...")
    embed_model = LangchainEmbedding(get_embeddings())
    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)

    # 仅将问题和检索到的内容交给对话模型。
    llm = OpenAILike(
        model="qwen4-max",
        api_base=os.getenv("OPENAI_API_BASE") or "https://dashscope.aliyuncs.com/compatible-mode/v1",
        api_key=os.getenv("OPENAI_API_KEY") or os.getenv("DASHSCOPE_API_KEY"),
        is_chat_model=True,
    )
    query_engine = index.as_query_engine(llm=llm, streaming=True, similarity_top_k=1)
    response = query_engine.query("我们公司项目管理应该用什么工具")
    for source in response.source_nodes:
        print("检索到的资料：", source.metadata["file_name"])
    print("回答是：")
    response.print_response_stream()
    print()


if __name__ == "__main__":
    main()
