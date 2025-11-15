import pandas as pd  # import biblioteka pandas

plik1 = "Przykładowe_dane_pomiarowe.xlsx"
plik2 = "Przykładowe_dane_pomiarowe_v2.xlsx"

df1 = pd.ExcelFile(plik1).sheet_names  # wczytanie pliku Excel
print(df1)

df2 = pd.ExcelFile(plik2).sheet_names  # wczytanie pliku Excel
print(df2)

# wczytanie danych z pierwszego arkusza
df1_data = pd.read_excel(plik1, sheet_name=df1[0])
df2_data = pd.read_excel(plik2, sheet_name=df2[0])
print(df2_data.info())

print(df1_data.head())
print(df2_data.head())

df2_data_mod = pd.read_excel(plik2, sheet_name=df2[0], header=[
                             0, 1])  # pominięcie pierwszych dwóch wierszy
print(df2_data_mod.head())
print(df2_data_mod.columns)
print(df2_data_mod.info())
