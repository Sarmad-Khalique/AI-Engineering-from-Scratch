from embedding_service import EmbeddingService
from similarity import cosine_similarity

service = EmbeddingService()

experiments = [
    "Chicken Burger",
    "Crispy Chicken Burger",
    "Zinger Burger",
    "Hamburger",
    "Chicken Wrap",
    "Pepsi"
]

items = [
    "Chicken Burger",
    "Chicken Sandwich",
    "Beef Burger",
    "Coke",
]

menu_vectors = service.embed(items)

for experiment in experiments:
    query = service.embed([experiment])[0]

    for item, vector in zip(items, menu_vectors):
        score = cosine_similarity(query, vector)
        print(f"{experiment} -> {item}: {score:.4f}")