"""保留旧练习的导入方式，共用仓库模型配置。"""
from training_config import EMBEDDING_MODEL as MODEL_NAME, get_embeddings


if __name__ == "__main__":
    model = get_embeddings()
    document = model.embed_documents(["Jira 适合敏捷开发团队。"])[0]
    query = model.embed_query("敏捷项目管理可以用什么工具？")
    print(f"本地模型 {MODEL_NAME}，文档 {len(document)} 维，问题 {len(query)} 维")
