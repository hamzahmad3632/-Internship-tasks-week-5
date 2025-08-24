import threading
import requests
import time
import os

# ---- 1) Put your 5 URLs here ----
URLS = [
    "https://www.example.com",
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://httpbin.org/get",
    "https://www.github.com",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ThreadDownloader/1.0)"
}

def download_and_save(url, index, results_dir, results):
    """
    Download a single URL and save it as file_{index}.html (binary-safe).
    Stores (ok, bytes, error_message) in results[index].
    """
    filename = os.path.join(results_dir, f"file_{index + 1}.html")
    try:
        resp = requests.get(url, timeout=20, headers=HEADERS)
        resp.raise_for_status()
        with open(filename, "wb") as f:
            f.write(resp.content)
        size = len(resp.content)
        print(f"[OK]  {url} -> {filename} ({size} bytes)")
        results[index] = (True, size, "")
    except Exception as e:
        print(f"[ERR] {url} -> {e}")
        results[index] = (False, 0, str(e))

def main():
    # ---- 2) Prepare output folder ----
    results_dir = "downloads"
    os.makedirs(results_dir, exist_ok=True)

    # Container to gather per-thread results
    results = [None] * len(URLS)
    threads = []

    # ---- 3) Start timer ----
    start = time.perf_counter()

    # ---- 4) Launch one thread per URL ----
    for i, url in enumerate(URLS):
        t = threading.Thread(target=download_and_save, args=(url, i, results_dir, results))
        t.start()
        threads.append(t)

    # ---- 5) Wait for all to finish ----
    for t in threads:
        t.join()

    # ---- 6) Stop timer & report ----
    elapsed = time.perf_counter() - start
    ok_count = sum(1 for r in results if r and r[0])
    total_bytes = sum(r[1] for r in results if r and r[0])

    print("\nSummary")
    print("-------")
    for i, (ok, size, err) in enumerate(results, start=1):
        if ok:
            print(f"file_{i}.html: {size} bytes")
        else:
            print(f"file_{i}.html: FAILED - {err}")

    print(f"\nSaved in: ./{results_dir}")
    print(f"Success: {ok_count}/{len(URLS)}")
    print(f"Total bytes: {total_bytes}")
    print(f"Total time (threads): {elapsed:.2f} s")

if __name__ == "__main__":
    main()
