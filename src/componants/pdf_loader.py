import os
from src.common.logger import get_logger
from src.common.custom_exception import CustomException
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.config.config import DATA_PATH, CHUNK_OVERLAP,CHUNK_SIZE

logger = get_logger("pdf-loader")

def read_pdfs():
    try:
        if not os.path.exists(DATA_PATH):
            logger.warning("Data path not exists")
            
        logger.info(f"Loading the pdf files from {DATA_PATH}")
        loader = DirectoryLoader(path=DATA_PATH,glob="*.pdf",loader_cls=PyPDFLoader)
        docs = loader.load()
        if not docs:
            logger.warning("No docs found")
        logger.info(f"No. of Documents={len(docs)}")
        return docs

    except Exception as e:
        logger.exception("Error while loading the pds.")
        raise CustomException("Error in loading the pds -", e) from e
    
def split_docs(docs):
    try:
        if not docs:
            raise CustomException("No Documents found")
        logger.info("splitting the documents")
        splitter = RecursiveCharacterTextSplitter(
            chunk_size = CHUNK_SIZE,
            chunk_overlap = CHUNK_OVERLAP
        )
        text_chunks = splitter.split_documents(docs)
        logger.info("Text chunking successfully")
        logger.info(f"Generated {len(text_chunks)} chunks")
        return text_chunks
    except Exception as e:
        logger.exception("Error while chunking the pdfs docs.")
        raise CustomException("Error in chunking the pdfs -", e) from e
    
