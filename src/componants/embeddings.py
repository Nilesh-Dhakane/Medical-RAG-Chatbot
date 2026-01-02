import os
from langchain_huggingface import HuggingFaceEmbeddings
from src.common.logger import get_logger
from src.common.custom_exception import CustomException

logger = get_logger("embeddings")

def get_embedding_model():
    try:
        logger.info("Initializing huggingface embedding model")
        embedding_model = HuggingFaceEmbeddings(
            model="sentence-transformers/all-MiniLM-L6-v2",

        )
        logger.info("Huggingface model loaded successfully..")
        return embedding_model
    except Exception as e:
        logger.exception("Error while loading the embedding model")
        raise CustomException("Error while embedding model",e) from e
    