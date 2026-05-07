import pandas as pd

# قراءة الملف
data = pd.read_csv('sales_data.csv')

# تنظيف البيانات
data.dropna(inplace=True)
data.drop_duplicates(inplace=True)

# عرض أول 5 أسطر
print(data.head())

# حفظ الملف الجديد
data.to_csv('cleaned_sales.csv', index=False)

print("DONE")