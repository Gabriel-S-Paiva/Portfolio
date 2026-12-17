df_prof = pd.read_csv('./data/employee_data.csv')
df_kaggle = pd.read_csv('./data/employee_data_kaggle.csv')

common_cols = list(df_prof.columns)
df_kaggle_aligned = df_kaggle[common_cols]

prof_ids = set(df_prof['EmployeeNumber'])
kaggle_ids = set(df_kaggle_aligned['EmployeeNumber'])

only_in_kaggle = df_kaggle_aligned[~df_kaggle_aligned['EmployeeNumber'].isin(prof_ids)]
only_in_prof = df_prof[~df_prof['EmployeeNumber'].isin(kaggle_ids)]

print(f"Professor dataset: {len(df_prof)} rows")
print(f"Kaggle dataset:    {len(df_kaggle_aligned)} rows")
print(f"Rows only in Kaggle: {len(only_in_kaggle)}")
print(f"Rows only in Professor's: {len(only_in_prof)}")

only_in_kaggle.to_csv('./data/kaggle_extra_rows.csv', index=False)
print("Saved to ./data/kaggle_extra_rows.csv")
