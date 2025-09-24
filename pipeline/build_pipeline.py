from src.data_loader import AnimeDataLoader
from src.vector_store import VectorStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_execption import CustomException


load_dotenv()


logger = get_logger(__name__)

def main():

    try:
        logger.info("starting to build pipeline")

        loader = AnimeDataLoader("data/anime_with_synopsis.csv", "data/anime_updated.csv")

        processed_csv = loader.load_and_process()

        logger.info("Data loaded and Processed......")

        vector_builder = VectorStoreBuilder(processed_csv)
        vector_builder.build_and_store_vectorstore()

        logger.info("Vecotr store Built Successfully....")

        logger.info("Pipeline Built Successfully.....")

      
    except Exception as e:
            logger.error(f"Failed to execute {str()}")
            raise CustomException("error during pipeline", e)
    

if __name__=="__main__":
     main()