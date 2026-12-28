import pandas as pd
df = pd.read_csv("students_messy.csv")

df = df.sort_values(ascending= True, by ='student_id')

df['name'] = df['name'].str.strip().str.title()

df = df.drop_duplicates()

df['study_hours_per_week'] = df['study_hours_per_week'].fillna(  df['study_hours_per_week'].median() )
df['attendance_pct'] = df['attendance_pct'].fillna(  df['attendance_pct'].median() )
df['math'] = df['math'].fillna( df.groupby('grade')['math'].transform('median') )
print(df.isnull().sum())

df['tutoring'] = df['tutoring'].replace({'Y': 'Yes', 'N':'No'})
print(df['tutoring'].value_counts())

print(df.dtypes)
print(df.max(numeric_only = True))
print(df.min(numeric_only = True))

invalid_marks = df[(df['science']<0 )|( df['science']> 100) ]
print(invalid_marks[['student_id', 'science']] )
invalid_pct = df[(df['attendance_pct']<0 )|( df['attendance_pct']> 100) ]
print(invalid_pct[['student_id', 'attendance_pct']] )

df.loc[(df['science']<0 )|( df['science']> 100), 'science'] = pd.NA
df.loc[(df['attendance_pct']<0 )|( df['attendance_pct']> 100), 'attendance_pct'] = pd.NA

df['science'] = df['science'].fillna(df.groupby('grade')['science'].transform('median'))
df['attendance_pct'] = df['attendance_pct'].fillna(df['attendance_pct'].median())

df['average'] = df[['english','math','science']].mean(axis = 1)

print( df['result'].value_counts() )

print(df.groupby('result')['average'].describe()) 

df.to_csv('students_cleaned.csv', index = False)

cleaned_df = pd.read_csv("students_cleaned.csv")

print(cleaned_df.head())
print(cleaned_df.shape)
print(cleaned_df.isnull().sum())