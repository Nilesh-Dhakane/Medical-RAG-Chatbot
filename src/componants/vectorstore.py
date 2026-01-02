import os
from langchain_community.vectorstores import FAISS
from src.componants.embeddings import get_embedding_model
from src.common.custom_exception import CustomException
from src.common.logger import get_logger
from src.config.config import *


logger = get_logger("vectorestore")

def load_vectorstore():
    try:
        embedding_model = get_embedding_model()
        if os.path.exists(DB_FAISS_PATH):
            logger.info("LOading existing vectorsore")
            return FAISS.load_local(DB_FAISS_PATH,embeddings=embedding_model,allow_dangerous_deserialization=True)
        else:
            logger.warning("No Vectorstore found")
    except Exception as e:
        logger.exception("Failed to load vectorstore")
        raise CustomException("Failed to load DB vectorsore",e) from e
    
def create_or_save_vectorstore(text_chunks):
    try:
        if not text_chunks:
            raise CustomException("No Chunks were found")
        logger.info("Generating the vectorstore")
        embedding_model = get_embedding_model()
        db = FAISS.from_documents(text_chunks,embedding_model)
        db.save_local(DB_FAISS_PATH)
        logger.info("Vecorstore created....")
    except Exception as e:
        logger.exception("Failed to save vectorstore")
        raise CustomException("Failed to save DB vectorsore",e) from e