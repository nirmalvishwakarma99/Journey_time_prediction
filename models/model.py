from src.preprocessing import final_df
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score,accuracy_score
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
import joblib


X=final_df[['Total_Distance','Num_Stops']]
y=final_df['Journey_time']

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

linear_model=LinearRegression()
linear_model.fit(X_train,y_train)

linear_prediction=linear_model.predict(X_test)
linear_mse = mean_squared_error(y_test, linear_prediction)
linear_r2 = r2_score(y_test, linear_prediction)


rf_model=RandomForestRegressor()
rf_model.fit(X_train,y_train)
random_prediction=rf_model.predict(X_test)
rf_mse=mean_squared_error(y_test,random_prediction)
rf_r2=r2_score(y_test,random_prediction)
# print(rf_mse)
# print(rf_r2)






xg_boost_model=XGBRegressor(n_estimators=100,learning_rate=0.1,random_state=42)
xg_boost_model.fit(X_train, y_train)


xgb_prediction=xg_boost_model.predict(X_test)
xgb_mse=mean_squared_error(y_test,xgb_prediction)
xgb_r2=r2_score(y_test,xgb_prediction)

# print(xgb_mse)
# print(xgb_r2)







plt.figure(figsize=(8, 8))

# Actual journey time (x-axis)
plt.scatter(y_test, random_prediction, color='blue', alpha=0.5, label='Random Forest')
plt.scatter(y_test, xgb_prediction, color='green', alpha=0.5, label='XGBoost')

# Perfect prediction line
plt.plot([y_test.min(), y_test.max()],
         [y_test.min(), y_test.max()],
         color='red', linewidth=2, label='Perfect Prediction')

plt.xlabel("Actual Journey Time")
plt.ylabel("Predicted Journey Time")
plt.title("Actual vs Predicted Journey Time: Model Comparison")
plt.legend()
plt.show()



joblib.dump(rf_model,"Random_model.pkl")