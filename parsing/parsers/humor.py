from datasets import load_dataset, Features, Value
import os

def download_and_save_as_csv(dataset_name, split, save_folder):
    features = Features({
        "jokes": Value("string")
    })

    dataset = load_dataset(dataset_name, split=split, features=features)
    os.makedirs(save_folder, exist_ok=True)
    save_path = os.path.join(save_folder, f"{dataset_name.split('/')[-1]}.csv")
    dataset.to_csv(save_path)

if __name__ == "__main__":
    dataset_name = "IgorVolochay/russian_jokes"
    split = "train"
    save_folder = "./data"
    download_and_save_as_csv(dataset_name, split, save_folder)
