from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from src.componants.llm import load_llm
from src.componants.vectorstore import load_vectorstore
from src.common.logger import get_logger
from src.config.config import *
from src.common.custom_exception import CustomException
import os

logger = get_logger("retriever")

custom_prompt_teplate = """ Answer the following medical question in 2 to 3 lines using only the information provided in the context.
Context: 
{context}

Question:
{question}

Answer:

"""

def set_custom_template():
    return PromptTemplate(template=custom_prompt_teplate,input_variables=["context","question"])

def create_qa_chain():
    try:
        logger.info("Loading the vectorstore for context")
        db = load_vectorstore()
        if db is None:
            raise CustomException("Vector store is not pesent")
        llm = load_llm(HF_REPO_ID,HF_TOKEN)
        if llm is None:
            raise CustomException("LLM is not loaded")
        
        retriever = db.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 1}
        )
        
        prompt = set_custom_template()

        qa_chain = (
            {
                "context": retriever,
                "question": RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser()
        )
        logger.info("successfully create the chain")
        return qa_chain
    except Exception as e:
        logger.exception("error in retriever qa chain ")
        raise CustomException("Error in the creating qa chain", e) from e

