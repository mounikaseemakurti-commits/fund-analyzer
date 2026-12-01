import sys
import os
import asyncio

# Ensure evaluation in sys.path
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from evaluation.evaluation_runner import EvaluationRunner

if __name__ == "__main__":
    runner = EvaluationRunner()
    asyncio.run(runner.run_evaluation())
