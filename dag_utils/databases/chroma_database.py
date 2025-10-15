from typing import Any

import chromadb

from dag_utils.databases.database import Database


class ChromaDatabase(Database):
    def __init__(self):
        self.client = chromadb.HttpClient(host='chroma', port=8000)
        self.collection = self.client.get_or_create_collection(name='my_collection')

    def add_data(self, ids: list[str], embeddings: Any | None = None, metadatas: list[dict[str, Any]] | None = None):
        self.collection.upsert(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def get_all_items(self):
        return self.collection.get()
