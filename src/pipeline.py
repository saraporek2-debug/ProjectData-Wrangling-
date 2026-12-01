"""Single entry point for the complete project pipeline."""
from .common import load_config, get_logger

def main():
    config = load_config()
    logger = get_logger()
    logger.info("Starting Nobel project pipeline")
    logger.info("Configured project filter: %s", config.get("project_filter"))

    # TODO: call each stage in dependency order:
    # 1. Nobel API ingestion + flattening
    # 2. World Bank ingestion + reshape
    # 3. Wikipedia scraping
    # 4. entity cleaning + country mapping
    # 5. date/text transformation
    # 6. integration + validation
    # 7. figures, reports, and manifest update
    logger.warning("Pipeline scaffold only: stage functions still need implementation.")

if __name__ == "__main__":
    main()
