import os
import json
from openai import OpenAI
from qdrant_client import QdrantClient, models
from redis import Redis

COLLECTION = 'documents'

def llm() -> OpenAI:
    return OpenAI(timeout=30, max_retries=2)

def vectors() -> QdrantClient:
    return QdrantClient(url=os.getenv('QDRANT_URL','http://localhost:6333'), timeout=30)

def memory() -> Redis:
    return Redis.from_url(os.getenv('REDIS_URL','redis://localhost:6379/0'), decode_responses=True)

def embed(texts: list[str]) -> list[list[float]]:
    result = llm().embeddings.create(model='text-embedding-3-small', input=texts)
    return [item.embedding for item in sorted(result.data,key=lambda x:x.index)]

def generate(system: str, payload: dict, structured: bool = False) -> str:
    result = llm().chat.completions.create(model=os.getenv('CHAT_MODEL','gpt-4o-mini'), messages=[{'role':'system','content':system},{'role':'user','content':json.dumps(payload)}], **({'response_format':{'type':'json_object'}} if structured else {}))
    return result.choices[0].message.content or ''

def init_vectors() -> None:
    client = vectors()
    if not client.collection_exists(COLLECTION):
        client.create_collection(COLLECTION, vectors_config=models.VectorParams(size=1536,distance=models.Distance.COSINE))
