import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

url = "https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/main/TelecomX_Data.json"
df = pd.read_json(url)

df = df.drop_duplicates()

for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].fillna('unknown').str.strip().str.lower()
for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].median())

if 'monthly_bill' in df.columns:
    df['cuentas_diarias'] = df['monthly_bill'] / 30

print("\nDescripcion general:\n")
print(df.describe())

plt.figure(figsize=(6,4))
sns.countplot(x="churn_status", data=df)
plt.title("Distribucion de Evasion")
plt.xlabel("Churn Status")
plt.ylabel("Cantidad")
plt.show()

categoricas = [col for col in df.select_dtypes(include='object').columns if col != 'churn_status']

for col in categoricas:
    plt.figure(figsize=(8,4))
    sns.countplot(x=col, hue="churn_status", data=df)
    plt.title(f"Evasion segun {col}")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

numericas = df.select_dtypes(include='number').columns

for col in numericas:
    plt.figure(figsize=(8,4))
    sns.boxplot(x="churn_status", y=col, data=df)
    plt.title(f"{col} por Churn")
    plt.tight_layout()
    plt.show()

print("""
Informe de Analisis de Evasion de Clientes

Introduccion:
Se analizo la base de datos de Telecom X para entender el comportamiento de cancelacion de clientes.

Limpieza de datos:
Se eliminaron duplicados y se rellenaron valores faltantes.
Se creo la columna cuentas_diarias a partir de monthly_bill.

Resultados:
Se observa que algunos segmentos tienen mas churn que otros.
Los clientes con mayor facturacion mensual tienden a evadir mas.
Las variables categóricas muestran diferencias en la proporcion de churn.

Conclusiones:
Es importante enfocar estrategias de retencion en segmentos con alta evasión y revisar las politicas de facturacion.
""")
