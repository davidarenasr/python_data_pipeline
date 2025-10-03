import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Cargar datos
df = pd.read_csv("data/sales_bakery.csv")

# 2. Limpieza
df['Date'] = pd.to_datetime(df['Date'])
df['Revenue'] = df['Quantity'] * df['Price']

# 3. Reporte agregado
daily_sales = df.groupby("Date")["Revenue"].sum().reset_index()
product_sales = df.groupby("Product")["Revenue"].sum().reset_index()

# 4. Guardar reportes
daily_sales.to_csv("output/reports/daily_sales.csv", index=False)
product_sales.to_csv("output/reports/product_sales.csv", index=False)

# 5. Visualización
plt.figure(figsize=(8,4))
sns.lineplot(data=daily_sales, x="Date", y="Revenue", marker="o")
plt.title("Daily Bakery Revenue")
plt.savefig("output/reports/daily_revenue.png")
plt.show()

print("Pipeline ejecutado con éxito ✅")
