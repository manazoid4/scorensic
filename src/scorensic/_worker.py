"""Grader worker. Runs as a separate process (python -I _worker.py grader.py func).

Reads {"calls": [{"task": {...}, "output": "..."}], "repeats": N, "memory_mb": M,
"timeout": T} on stdin, writes {"results": [[result, ...repeats], ...]} on stdout.
A result is a float score or {"error": "..."}. Kept standalone (no package imports) so
-I isolation works.

Each grader call runs in a daemon thread with a per-call timeout T, so one hanging
grader call is reported as an error for that probe instead of losing the whole batch
or the whole eval. The parent still enforces a backstop timeout on the process.
"""
import importlib.util
import json
import queue
import sys
import threading


def _limit_memory(mb):
    try:
        import resource  # POSIX only; Windows relies on the parent timeout
    except ImportError:
        return
    if mb:
        limit = mb * 1024 * 1024
        resource.setrlimit(resource.RLIMIT_AS, (limit, limit))


def _to_score(value):
    if isinstance(value, dict):
        value = value.get("score")
    if isinstance(value, bool):
        return 1.0 if value else 0.0
    if isinstance(value, (int, float)):
        return float(value)
    raise TypeError(f"grader returned {type(value).__name__}, expected bool, number or {{'score': ...}}")


def _call(fn, timeout):
    """Run fn(), returning its value or {"error": ...} on exception or timeout.

    Uses a daemon thread so a hung grader call is reported and the worker can move on;
    the interpreter can still exit while the runaway thread is alive.
    """
    if not timeout:
        try:
            return fn()
        except Exception as exc:
            return {"error": f"{type(exc).__name__}: {exc}"[:300]}
    q = queue.Queue()

    def target():
        try:
            q.put(fn())
        except Exception as exc:
            q.put({"error": f"{type(exc).__name__}: {exc}"[:300]})

    threading.Thread(target=target, daemon=True).start()
    try:
        return q.get(timeout=timeout)
    except queue.Empty:
        return {"error": f"grader call exceeded {timeout}s"}


def main():
    grader_path, func_name = sys.argv[1], sys.argv[2]
    req = json.load(sys.stdin)
    per_call = req.get("timeout")
    result_out, sys.stdout = sys.stdout, sys.stderr  # grader prints must not corrupt the JSON result
    _limit_memory(req.get("memory_mb"))
    sys.path.insert(0, str(__import__("pathlib").Path(grader_path).resolve().parent))
    spec = importlib.util.spec_from_file_location("_maz_grader", grader_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    grade = getattr(module, func_name)
    results = []
    for call in req["calls"]:
        task, output = call["task"], call["output"]
        runs = []
        for _ in range(req.get("repeats", 1)):
            runs.append(_call(lambda: _to_score(grade(task, output)), per_call))
        results.append(runs)
    json.dump({"results": results}, result_out)


if __name__ == "__main__":
    main()