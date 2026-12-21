"""Compatibility entry point for the original ClutteredRetrieval2D benchmark."""

from kinder_benchmark.cli import main
from kinder_benchmark.evaluation import ENV_ID, EpisodeResult, evaluate, load_agent, summarize

if __name__ == "__main__":
    main()
