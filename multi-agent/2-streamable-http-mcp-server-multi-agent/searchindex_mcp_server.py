import click
import logging
import sys
from fastmcp import FastMCP
from pinecone import Pinecone, ServerlessSpec
import os
import hashlib

# ------------------------------------------------------
# CONFIG
# ------------------------------------------------------
PINECONE_API_KEY = "pcsk_3WFjZW_9pw4rkRAcqnzFopkS5d8vk4o8nt4ACDT9FzPuktGoZS9n1xCfGxVCisnVVaK3iW"
INDEX_NAME = "resume-contents-index"
EMBED_DIM = 384  # change if using real embeddings later

if not PINECONE_API_KEY:
    print("ERROR: Set environment variable PINECONE_API_KEY")
    sys.exit(1)


# ------------------------------------------------------
# UTIL: Simple deterministic embedding generator
# ------------------------------------------------------
def fake_embedding(text: str):
    """Generate deterministic embedding based on text hash."""
    h = hashlib.sha256(text.encode()).digest()
    nums = list(h) * (EMBED_DIM // len(h) + 1)
    return [float(x) for x in nums[:EMBED_DIM]]


# ------------------------------------------------------
# Index initialization + seed resume content
# ------------------------------------------------------
def init_index(pc):
    if INDEX_NAME not in pc.list_indexes().names():
        logging.info(f"Index '{INDEX_NAME}' not found. Creating it...")

        pc.create_index(
            INDEX_NAME,
            dimension=EMBED_DIM,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )

        logging.info("Index created.")

    index = pc.Index(INDEX_NAME)

    stats = index.describe_index_stats()
    if stats.total_vector_count > 0:
        logging.info("Index already has data. Skipping seed insert.")
        return index

    logging.info("Inserting resume seed data...")

    seed_resume_records = [
        ("1", "Experienced Python developer with strong knowledge of REST APIs and microservices."),
        ("2", "Azure cloud engineer skilled in ARM templates, AKS, and CI/CD pipelines."),
        ("3", "Full-stack developer proficient in React, Node.js, and TypeScript."),
        ("4", "Data analyst with expertise in SQL, Power BI, and data modeling."),
        ("5", "DevOps engineer with hands-on experience in Docker, Kubernetes, and Terraform."),
        ("6", "Machine learning engineer experienced in building NLP models and pipelines."),
        ("7", "Software engineer with strong understanding of system design and distributed systems."),
        ("8", "Cybersecurity analyst skilled in vulnerability assessment and SIEM tools."),
        ("9", "Backend engineer with expertise in Java, Spring Boot, and cloud-native design."),
        ("10", "Mobile developer proficient in Flutter and cross-platform architecture."),
    ]

    vectors = []
    for vid, text in seed_resume_records:
        emb = fake_embedding(text)
        vectors.append({
            "id": vid,
            "values": emb,
            "metadata": {"text": text}
        })

    index.upsert(vectors)
    logging.info("Seed resume content inserted.")

    return index


# ------------------------------------------------------
# MCP SERVER
# ------------------------------------------------------
@click.command()
@click.option("--port", default=6002, help="Port number to run MCP server")
@click.option("--log-level", default="DEBUG", help="Logging level")
def main(port: int, log_level: str):

    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    logging.info("Connecting to Pinecone...")
    pc = Pinecone(api_key=PINECONE_API_KEY)

    # Init index + seed data
    index = init_index(pc)

    # Create MCP server
    mcp = FastMCP(
        "Resume Content Pinecone Server",
        host="localhost",
        port=port,
        stateless_http=True,
    )

    # ------------------------------------------------------
    # TOOL 1: Semantic Search on Resume Content
    # ------------------------------------------------------
    @mcp.tool(description="Semantic search over resume content", title="Search Resume Content")
    def search_resume_content(query: str, top_k: int = 5) -> dict:
        try:
            emb = fake_embedding(query)

            response = index.query(
                vector=emb,
                top_k=top_k,
                include_metadata=True
            )

            # Convert to JSON-safe output
            matches = []
            for m in response["matches"]:
                matches.append({
                    "id": m["id"],
                    "score": float(m["score"]),
                    "text": m["metadata"].get("text")
                })

            return {"matches": matches}

        except Exception as e:
            logging.error(f"Search error: {e}")
            return {"error": str(e)}

    # ------------------------------------------------------
    # TOOL 2: Add new resume content
    # ------------------------------------------------------
    @mcp.tool(description="Add or update resume snippet in Pinecone", title="Add Resume Content")
    def add_resume_content(content_id: str, text: str) -> dict:
        try:
            emb = fake_embedding(text)

            index.upsert([{
                "id": content_id,
                "values": emb,
                "metadata": {"text": text}
            }])

            return {"status": "ok", "id": content_id}
        except Exception as e:
            logging.error(f"Upsert error: {e}")
            return {"error": str(e)}

    logging.info(f"Resume MCP Server running on http://localhost:{port}/mcp")
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()
