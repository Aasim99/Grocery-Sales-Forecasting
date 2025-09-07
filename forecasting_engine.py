# Import required libraries
import pandas as pd  # For data handling
import numpy as np
from sklearn.ensemble import RandomForestRegressor  # Machine learning model
from sklearn.preprocessing import LabelEncoder
from datetime import datetime, timedelta

# Main function to forecast sales using trained ML model
def forecast_sales(data):
    """
    Trains a Random Forest model on the uploaded dataset and
    predicts sales for each item over the next 7 days.
    """
    df = pd.DataFrame(data)

    # Convert numeric columns
    df['Price'] = df['Price'].astype(float)
    df['Units Sold'] = df['Units Sold'].astype(int)

    # Label encoding for categorical variables
    label_encoders = {}
    for col in ['Item', 'Category']:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        label_encoders[col] = le

    # Define features and target variable
    X = df[['Item', 'Category', 'Price']]
    y = df['Units Sold']

    # Train a Random Forest Regressor
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Forecast for next 7 days for each item in the dataset
    forecast = []
    for _, row in df.iterrows():
        for i in range(7):  # Predict next 7 days
            date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')
            input_features = np.array([[row['Item'], row['Category'], row['Price']]])
            predicted_units = model.predict(input_features)[0]

            forecast.append({
                "Date": date,
                "Item": label_encoders['Item'].inverse_transform([int(row['Item'])])[0],
                "Forecasted Sales": int(round(predicted_units))
            })

    return forecast