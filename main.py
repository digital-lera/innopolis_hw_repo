import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        return df

    except FileNotFoundError:
        print(f"Ошибка: Файл по адресу '{file_path}' не найден.")
        return None
    except Exception as e:
        print(f"Произошла непредвиденная ошибка при чтении: {e}")
        return None


def clean_data(df):
    if df is None:
        return None

    print("\n--- Процесс очистки данных ---")

    initial_rows = len(df)
    df = df.drop_duplicates()
    dropped_duplicates = initial_rows - len(df)
    print(f"Удалено дубликатов строк: {dropped_duplicates}")

    # Заполнение пропусков в числовых столбцах средним значением
    # в текстовых столбцах — значением 'Неизвестно'
    for column in df.columns:
        missing_count = df[column].isna().sum()
        if missing_count > 0:
            if pd.api.types.is_numeric_dtype(df[column]):
                mean_value = df[column].mean()
                df[column] = df[column].fillna(mean_value)
                print(
                    f"Столбец '{column}': заполнено {missing_count} пропусков средним значением ({mean_value:.2f})"
                )
            else:
                df[column] = df[column].fillna("Неизвестно")
                print(
                    f"Столбец '{column}': заполнено {missing_count} пропусков значением 'Неизвестно'"
                )

    return df


def calculate_statistics(df, numeric_column):
    if df is None or numeric_column not in df.columns:
        print(f"Столбец '{numeric_column}' не найден для расчета статистики.")
        return

    print(f"\n--- Статистика для столбца '{numeric_column}' ---")

    data_array = df[numeric_column].to_numpy()

    print(f"Минимум:  {np.min(data_array):.2f}")
    print(f"Максимум: {np.max(data_array):.2f}")
    print(f"Среднее:  {np.mean(data_array):.2f}")
    print(f"Медиана:  {np.median(data_array):.2f}")


def filter_data(df, target_column, threshold):
    if df is None or target_column not in df.columns:
        return []

    print(f"\n--- Первичная фильтрация (Значения > {threshold}) ---")

    filtered_records = []

    for index, row in df.iterrows():
        current_value = row[target_column]

        if current_value > threshold:
            filtered_records.append(dict(row))

    print(f"Найдено записей, подходящих под условие: {len(filtered_records)}")
    return filtered_records


def build_visualization(df, x_column, y_column):
    if df is None:
        return

    print("\nСтроим визуализацию данных...")


    plt.figure(figsize=(10, 6))

    plt.scatter(df[x_column], df[y_column], color="blue", alpha=0.6)

    plt.title(f"Взаимосвязь между {x_column} и {y_column}")
    plt.xlabel(x_column)
    plt.ylabel(y_column)
    plt.grid(True, linestyle="--", alpha=0.7)

    output_image = "output_data/scatter_plot.png"
    plt.savefig(output_image, bbox_inches="tight")
    plt.close()  

    print(f"✔️ График успешно сохранен в файл: '{output_image}'")


#%%
if __name__ == "__main__":
    test_filename = "input_data/sample.csv"

    raw_data = load_data(test_filename)

    cleaned_data = clean_data(raw_data)

    if cleaned_data is not None:
        print("\nОчищенный датасет:")
        print(cleaned_data)

        calculate_statistics(cleaned_data, "price")

        high_income_people = filter_data(cleaned_data, "stories", 2)

        build_visualization(cleaned_data, "bedrooms", "price")


