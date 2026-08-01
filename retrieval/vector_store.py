import faiss
import numpy as np


class VectorStore:

    def __init__(self):

        self.index = None

        self.chunks = []

    def add(self, embeddings, chunks):

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)

        self.index.add(
            np.array(
                embeddings,
                dtype="float32"
            )
        )

        self.chunks = chunks

    def search(self, query_embedding, k=3):

        distances, indices = self.index.search(
            np.array(
                [query_embedding],
                dtype="float32"
            ),
            k
        )

        results = []

        for idx in indices[0]:

            results.append(
                self.chunks[idx]
            )

        return results