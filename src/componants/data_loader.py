from src.componants.vectorstore import create_or_save_vectorstore
from src.componants.pdf_loader import read_pdfs, split_docs
from src.common.logger import get_logger
from src.common.custom_exception import CustomException
from src.config.config import *

logger = get_logger("data_loader")

def create_embeddings_and_store_db():
    try:
         docs = read_pdfs()
         text_chunks = split_docs(docs)
         create_or_save_vectorstore(text_chunks)
         logger.info("Docs stored in vectorstore")
    except Exception as e:
         logger.info("Failed to create vectorstore")
         raise CustomException("Failed to save db")
    



if __name__=="__main__":
     create_embeddings_and_store_db()