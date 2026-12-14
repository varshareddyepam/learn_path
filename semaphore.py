import threading
import time

download_limit = threading.Semaphore(3)

def download_file(file_number):
    with download_limit:
        print(f"Downloading file {file_number}")

        time.sleep(2)

        print(f"File {file_number} downloaded")


threads = []

for i in range(1, 11):
    t = threading.Thread(
        target=download_file,
        args=(i,)
    )

    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All downloads completed")