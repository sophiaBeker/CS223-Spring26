import time
import threading

def download(file):
    print(f"Start downloading {file}")
    time.sleep(2)  # simulate download time
    print(f"Finished downloading {file}")

files = ["file1", "file2", "file3", "file4"]

start = time.time()

for f in files:
    download(f)

end = time.time()
print(f"Time taken: {end - start:.2f} seconds")
print("\nNow downloading files concurrently using multithreading...\n")

start = time.time()

#Implement multithreading to download files concurrently
threads = []

for f in files:
    t = threading.Thread(target=download, args=(f,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

end = time.time()
print(f"Time taken: {end - start:.2f} seconds")