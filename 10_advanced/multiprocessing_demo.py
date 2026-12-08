import multiprocessing
import os
import requests

DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")

def DownloadFile(url, file_name):
    print(f"Download started for {file_name}")
    response = requests.get(url)
    open(f"{file_name}.jpg", "wb").write(response.content)
    print(f"Download completed for {file_name}")

def main():
    url = "https://picsum.photos/200/300"
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    processes = []
    for i in range(50):
        # # Normal download one by one
        # DownloadFile(url, f"image-{i}")

        new_process = multiprocessing.Process(target=DownloadFile, args=[url, os.path.join(DOWNLOAD_DIR, f"image-{i}")])
        new_process.start()
        processes.append(new_process)

    for process in processes:
        process.join()


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()