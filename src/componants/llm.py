from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from src.config.config import *
from src.common.logger import get_logger
from src.common.custom_exception import CustomException

logger = get_logger("llm")

def load_llm(hf_repo_id:str=HF_REPO_ID,hf_token:str=HF_TOKEN):

    try:
        logger.info("loading the llm model")
        endpoint = HuggingFaceEndpoint(
            repo_id=hf_repo_id,
            huggingfacehub_api_token=HF_TOKEN,
            task="conversational",     # ✅ REQUIRED for Mistral
            temperature=0.3,           # ✅ MUST be explicit
            max_new_tokens=256         # ✅ MUST be explicit
        )


        llm = ChatHuggingFace(llm=endpoint)
        # llm = HuggingFaceEndpoint(
        #         repo_id=hf_repo_id,
        #         max_length=128,
        #         temperature=0.4,
        #         huggingfacehub_api_token=HF_TOKEN,
        #         provider="auto",  # set your provider here hf.co/settings/inference-providers
        #         # provider="hyperbolic",
        #         # provider="nebius",
        #         # provider="together",
        #     )
        
        logger.info("LLM model loaded successfully.....")
        return llm
    except Exception as e:
        logger.exception("Error while loading the llm model")
        raise CustomException("Error in llm", e) from e
    