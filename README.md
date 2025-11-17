# In Search of Happiness 🌎📊

This is a simple Streamlit application for analyzing and visualizing the correlation between various "happiness" indicators across different countries.

## Features

* **Dynamic Data Selection:** Choose the metrics for the X and Y axes using interactive select boxes.
* **Real-time Visualization:** Generates an interactive scatter plot using Plotly Express.
* **Trend Analysis:** Automatically includes an **Ordinary Least Squares (OLS)** trendline to visualize the linear relationship between the selected variables.

## 🛠️ Requirements

The application requires the following Python libraries:

* `streamlit`
* `pandas`
* `plotly-express`

You can install them using pip:

```bash
pip install streamlit pandas plotly-express
🚀 How to Run
Prepare Data: Ensure you have a CSV file named happy.csv in the same directory as the script. This file should contain the data you wish to analyze (e.g., happiness scores, GDP, social support, etc.).

Save the Script: Save the provided Python code as a file (e.g., app.py).

Run the App: Execute the following command in your terminal:

Bash

streamlit run app.py
The application will automatically open in your web browser.

⚙️ The Code Explained
The core of the application is minimal and efficient:

Python

# Selects columns from the DataFrame and passes them directly to Plotly
AXE_X = st.selectbox("Select the data for the X axis", options=headers)
AXE_Y = st.selectbox("Select the data for the Y axis", options=headers)

figure = px.scatter(
    x=df[AXE_X], 
    y=df[AXE_Y], 
    labels={"x": AXE_X, "y": AXE_Y}, 
    trendline="ols"
)

st.plotly_chart(figure)
By passing df[AXE_X] and df[AXE_Y] directly as the x and y arguments, we provide the plotting function with the two necessary Pandas Series, making the data retrieval step simple and direct.