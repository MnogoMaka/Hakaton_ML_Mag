import gdown
import os

def download_google_drive_folder(folder_url, output_dir="."):
    """
    Скачивает всю папку Google Drive в указанную директорию.
    
    Параметры:
        folder_url (str): Ссылка на папку (например, "https://drive.google.com/...").
        output_dir (str): Директория для сохранения (по умолчанию — текущая).
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print(f"Скачивание файлов из Google Drive в папку: {output_dir}")
    gdown.download_folder(
        url=folder_url,
        output=output_dir,
        quiet=False,  # показывать прогресс
        use_cookies=False,  # не использовать куки (для публичных файлов)
    )
    print("Загрузка завершена!")

if __name__ == "__main__":
    # Пример использования
    FOLDER_URL = "https://drive.google.com/drive/folders/1GxXa4U5JW6XWPtX9OpHsHlCCYRtOxJPH"
    download_google_drive_folder(FOLDER_URL, "downloaded_files")