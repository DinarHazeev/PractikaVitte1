import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sys

n_points = 20  # Количество точек
random_numbers = np.random.randint(-10000, 10000, 1000)
series = pd.Series(random_numbers)
print(series)
#Нахождение минимального значения
min_a = series.min()
print("Минимальное значение ",min_a)
#Подсчет количества повторяющихся элементов
value_counts = series.value_counts()
duplicates_total = value_counts[value_counts > 1].sum()
print("Повторы",duplicates_total)
#Нахождение максимального значения
max_a = series.max()
print("Максимальное значение",max_a)
#Сумма значений
sum_a = series.sum()
print("Сумма",sum_a)
#Расчёт  отклонении
std_deviation = series.std()
print("Отклонения",std_deviation)

def clean_data(series, low=-10000, high=10000):
    #Приводим к числовому типу
    s = pd.to_numeric(series, errors='coerce')

    #Удаляем пропуски и нераспознанные значения
    s = s.dropna()

    #Проверка диапазона
    mask_range = (s >= low) & (s <= high)

    #Проверка на целочисленность
    mask_int = (s == s.astype(int))

    #Применяем обе маски
    s_clean = s[mask_range & mask_int]

    if s_clean.empty:
        raise ValueError("Мусора нет")

    return s_clean.astype(int)

raw_data = [
    -15000,       # мусор: вне диапазона
    3.14,         # мусор: дробное
    'abc',        # мусор: не число
    np.nan,       # мусор: пропуск
    500,          # ок
    9999,         # ок
    10001,        # мусор: вне диапазона
    -500,         # ок
    7.0,          # ок: дробное, но целое по значению
    -9987,        # ок
]

raw_series = pd.Series(raw_data)
clean_series = clean_data(raw_series)

print("\nОчищенные данные:")
print(clean_series.head(10))

print("\nСтатистика очищенных данных:")
print(clean_series.describe())

print("\nКлючевые характеристики:")
print(f"count: {clean_series.count()}")
print(f"min:   {clean_series.min()}")
print(f"max:   {clean_series.max()}")
print(f"mean:  {clean_series.mean():.2f}")
print(f"std:   {clean_series.std():.2f}")

plt.figure(figsize=(10, 5))
plt.plot(series.index, series.values, color="blue", linewidth=1)
plt.title("Линейный график данных")
plt.xlabel("Индекс элемента")
plt.ylabel("Значение")
plt.grid(True, alpha=0.3)
plt.show()

series_rounded = series.round(-2)
plt.figure(figsize=(10, 5))
series_rounded.hist(bins=30, color="lightgreen", edgecolor="black", alpha=0.7)
plt.title("Гистограмма данных (значения округлены до сотен)")
plt.xlabel("Диапазон значений (округлено до сотен)")
plt.ylabel("Частота")
plt.grid(True, alpha=0.3)
plt.show()

df = series.to_frame(name="Без сортировки")
# Столбцы по возрастанию
df["По возрастанию"] = sorted(series)

# Столбцы  по убыванию
# Столбец с сортировкой по убыванию (с сохранением индексов)
df['По убыванию'] = series.sort_values(ascending=False).values
print(df.head(10))

# График отсортированных значений по возрастанию
plt.plot(
    df.index,
    df["По возрастанию"],
    label='По возрастанию',
    color='blue',
    linewidth=2,
    marker='o'
)

# График отсортированных значений по убыванию
plt.plot(
    df.index,
    df["По убыванию"],
    label='По убыванию',
    color='red',
    linewidth=2,
    marker='s'
)

# Настройка внешнего вида графика
plt.title('Сравнение отсортированных значений', fontsize=16, fontweight='bold')
plt.xlabel('Индекс', fontsize=12)
plt.ylabel('Значение', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()  # Автоматически корректирует отступы
plt.show()


def save_current_script(output_filename):
    """Сохраняет текущий скрипт в указанный файл"""
    with open(sys.argv[0], 'r', encoding='utf-8') as source_file:
        current_code = source_file.read()

    with open(output_filename, 'w', encoding='utf-8') as target_file:
        target_file.write(current_code)
    print(f"Текущий скрипт сохранён как '{output_filename}'")


#Сохранения кода
save_current_script('dhr.py')

print("Результаты анализа сохранены в файл 'dhr.py'")





