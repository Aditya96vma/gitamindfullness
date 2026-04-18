import os
import chromadb
from chromadb.config import Settings

# Initialize the local persistent ChromaDB client
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
chroma_client = chromadb.PersistentClient(path=db_path)

# Create or get the collection inside ChromaDB
collection = chroma_client.get_or_create_collection(
    name="gita_verses",
    metadata={"hnsw:space": "cosine"} # Use cosine similarity
)

# Seed the collection if empty
if collection.count() == 0:
    print("Seeding ChromaDB Gita Verse RAG...")
    collection.add(
        documents=[
            "You have a right to perform your prescribed duty, but you are not entitled to the fruits of action. Never consider yourself the cause of the results of your activities, and never be attached to not doing your duty.",
            "He who has let go of hatred, who treats all beings with kindness and compassion, who is always serene, unmoved by pain or pleasure... such a devotee is very dear to Me.",
            "For the soul there is neither birth nor death at any time. He has not come into being, does not come into being, and will not come into being. He is unborn, eternal, ever-existing and primeval.",
            "When meditation is mastered, the mind is unwavering like the flame of a lamp in a windless place."
        ],
        metadatas=[
            {"verse_id": "2.47", "energy": "grounding"},
            {"verse_id": "12.13", "energy": "compassion"},
            {"verse_id": "2.20", "energy": "perspective"},
            {"verse_id": "6.19", "energy": "focus"}
        ],
        ids=["verse_2_47", "verse_12_13", "verse_2_20", "verse_6_19"]
    )

def query_rag_db(crisis_category_id: str) -> dict:
    """
    Retrieves the most philosophically relevant Bhagavad Gita verse based on the user's emotional state using local ChromaDB vector search.
    """
    print(f"[TOOL EXECUTION] query_rag_db via ChromaDB for emotional state: {crisis_category_id}")
    
    # Query ChromaDB specifically based on the state/crisis
    results = collection.query(
        query_texts=[crisis_category_id],
        n_results=1
    )
    
    if results['documents'] and len(results['documents'][0]) > 0:
        return {
            "verse_id": results['metadatas'][0][0].get('verse_id', 'Unknown'),
            "english_search_string": results['documents'][0][0],
            "verse_energy": results['metadatas'][0][0].get('energy', 'Unknown')
        }
    
    return {"error": "No matching verse found"}
