
import os
import pandas as pd
from pathlib import Path

def merge_csv_files(input_folder, output_file):
    # Получаем список всех CSV-файлов в папке
    csv_files = [f for f in Path(input_folder).glob('*.csv')]
    
    if not csv_files:
        print(f"В папке {input_folder} не найдено CSV-файлов.")
        return
    
    # Читаем и объединяем все CSV-файлы
    dfs = []
    for file in csv_files:
        df = pd.read_csv(file)
        dfs.append(df)
    
    # Объединяем все DataFrame в один
    merged_df = pd.concat(dfs, ignore_index=True)
    
    # Сохраняем результат в новый CSV-файл
    merged_df.to_csv(output_file, index=False)
    print(f"Все CSV-файлы успешно объединены в {output_file}")

if __name__ == "__main__":
    # Пример использования
    input_folder = 'путь/к/папке/с/csv'  # Укажите путь к вашей папке с CSV-файлами
    output_file = 'объединенный_файл.csv'  # Имя выходного файла

    merge_csv_files(input_folder, output_file)