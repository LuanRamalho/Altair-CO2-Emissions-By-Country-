import altair as alt
import pandas as pd

# 1. Preparação dos Dados
data = pd.DataFrame({
    "Country": ["USA", "China", "India", "Germany", "Brazil"],
    "CO2": [5000, 10000, 2500, 800, 400]
})

# 2. Criação do Seletor (Dropdown)
dropdown = alt.binding_select(options=data["Country"].tolist(), name='País:')
selector = alt.selection_single(fields=['Country'], bind=dropdown)

# 3. Criação do Gráfico
# Usamos mark_bar() para um gráfico de barras
chart = alt.Chart(data).mark_bar().encode(
    x=alt.X('Country', title='País'),
    y=alt.Y('CO2', title='Emissão de CO2'),
    color='Country',  # A cor também pode ser baseada no País
    tooltip=['Country', 'CO2']  # Adiciona uma dica ao passar o mouse
).add_selection(
    # 4. Adiciona o seletor ao gráfico
    selector
).transform_filter(
    # 5. Filtra os dados com base na seleção
    selector
).properties(
    # 6. Título do gráfico
    title='Emissão de CO2 por País (Filtrável)'
)

# 7. **MODIFICAÇÃO PRINCIPAL: Salvar o gráfico em um arquivo HTML**
# O arquivo 'grafico_co2.html' será gerado no mesmo diretório do seu script.
chart.save('grafico_co2.html')

print("O arquivo 'grafico_co2.html' foi gerado com sucesso!")