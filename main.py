from src.setup_files import setup_project_files
from src.logger_config import setup_logger
from src.scheduler_manager import run_scheduler

def main():

    print("\nStarting Email Automation System...\n")

    setup_project_files()

    logger = setup_logger()

    logger.info("System started")

    run_scheduler(logger)

if __name__ == "__main__":
    main()