from elasticsearch import Elasticsearch

es = Elasticsearch(
    "http://localhost:9200",
    headers={"Accept": "application/json", "Content-Type": "application/json"}
)

movies = [
    {"title": "The Godfather", "year": 1972},
    {"title": "Inception", "year": 2010},
    {"title": "The Dark Knight", "year": 2008},
    {"title": "Interstellar", "year": 2014}
]

for i, movie in enumerate(movies):
    es.index(index="movies_index", id=i, document=movie)

es.indices.refresh(index="movies_index")

print("Movie Search System")
while True:
    user_input = input("Search for a movie (or type 'exit'): ")
    if user_input.lower() == 'exit':
        break

    search_query = {
        "query": {
            "match": {
                "title": {
                    "query": user_input,
                    "fuzziness": "AUTO"
                }
            }
        }
    }

    res = es.search(index="movies_index", body=search_query)
    hits = res['hits']['hits']

    if hits:
        result_title = hits[0]['_source']['title']
        result_score = hits[0]['_score']
        print(f"Found: {result_title} (Score: {result_score:.2f})")
    else:
        print("No results found.")