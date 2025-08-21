# 🥤 Cold Drink Sales Prediction

## 📌 Overview
This project analyzes the relationship between **temperature (°C)** and **cold drink sales** in a supermarket.  
The goal is to train a **regression model** that predicts cold drink sales based on temperature and to evaluate performance by analyzing residuals.

It uses **Python** with **Pandas**, **Matplotlib**, and **Scikit-learn** for data preprocessing, regression modeling, and visualization.

---

## 🚀 Usage
1. Open the `cold_drink_sales.ipynb` notebook in **Jupyter Notebook** or **JupyterLab**.  
2. Run the cells sequentially to:
   - Load and explore the dataset.  
   - Train a **Linear Regression model**.  
   - Predict cold drink sales for a given temperature.  
   - Plot residuals to check model performance.  

---

## 📊 Results
Below are some sample outputs generated from the analysis:

### 🔹 Predicted Sales at 40°C
The model predicts the expected cold drink sales when the temperature reaches **40°C**.

### 🔹 Residual Plot
A residual plot is generated to check if prediction errors are equally spread across temperatures.

![Residual Plot](output5.png)     

---

## 🛠️ Technologies Used
- Python 🐍   
- Pandas 📊  
- Matplotlib 📈  
- Scikit-learn 🤖  

---

## 💡 Future Improvements
- Try **Polynomial Regression** for capturing non-linear trends.  
- Add more features (weekend/weekday, promotions, holidays).  
- Compare with advanced models (Random Forest, XGBoost).  

---

## ✅ Conclusion
The analysis confirms that **temperature has a direct impact on cold drink sales**.  
Using a simple **Linear Regression model**, we can predict sales with reasonable accuracy.  
However, residual analysis shows that predictions may not be equally accurate across all temperatures, suggesting that more advanced models or additional features could further improve performance.

---
# cold-drinks
