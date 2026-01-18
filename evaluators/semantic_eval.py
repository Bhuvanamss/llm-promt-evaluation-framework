from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_similarity(text_a, text_b):
    emb_a = model.encode([text_a])
    emb_b = model.encode([text_b])
    score = cosine_similarity(emb_a, emb_b)[0][0]
    return float(score)
