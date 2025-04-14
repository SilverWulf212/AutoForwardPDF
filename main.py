import logging
import os

def setup_logging():
    os.makedirs("logs", exist_ok=True)
    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )
    logging.info("Application started.")

def main():
    setup_logging()
    print("AutoForwardPDF - Starting up...")
    # TODO: Launch GUI here

if __name__ == "__main__":
    main()
