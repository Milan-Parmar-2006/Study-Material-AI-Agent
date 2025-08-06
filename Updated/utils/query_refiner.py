from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')

def refine_query(query):
    return query.strip().capitalize()