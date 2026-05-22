import json
import random
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class ChatbotUNIGRAN:
    def __init__(self, caminho_json: str):
        self.dados = self._carregar_json(caminho_json)
        self.modelo = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
        self.df = self._preparar_dataframe()
        self.embeddings_padroes = self._gerar_embeddings()

    def _carregar_json(self, caminho: str) -> dict:
        with open(caminho, "r", encoding="utf-8") as f:
            return json.load(f)

    def _preparar_dataframe(self) -> pd.DataFrame:
        registros = []
        for intencao in self.dados["intencoes"]:
            for padrao in intencao["padroes"]:
                registros.append({
                    "tag": intencao["tag"],
                    "padrao": padrao,
                    "respostas": intencao["respostas"]
                })
        return pd.DataFrame(registros)

    def _gerar_embeddings(self) -> np.ndarray:
        padroes = self.df["padrao"].tolist()
        return self.modelo.encode(padroes, convert_to_numpy=True)

    def responder(self, pergunta: str) -> dict:
        embedding_pergunta = self.modelo.encode([pergunta], convert_to_numpy=True)
        similaridades = cosine_similarity(embedding_pergunta, self.embeddings_padroes)[0]

        idx_melhor = int(np.argmax(similaridades))
        confianca = float(similaridades[idx_melhor])

        melhor_linha = self.df.iloc[idx_melhor]
        tag = melhor_linha["tag"]
        respostas = melhor_linha["respostas"]
        resposta = random.choice(respostas)

        if confianca < 0.35:
            resposta = (
                "Desculpe, nao entendi sua pergunta. "
                "Tente perguntar sobre: cursos, matricula, vestibular, "
                "biblioteca, EAD ou contato da UNIGRAN."
            )
            tag = "desconhecido"

        return {
            "resposta": resposta,
            "confianca": round(confianca * 100, 2),
            "tag": tag
        }