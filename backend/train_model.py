import pandas as pd
import numpy as np
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

np.random.seed(42)
crops = ['Tomato','Onion','Paddy','Wheat','Maize','Potato']
regions = ['Hyderabad','Bangalore','Chennai','Pune','Delhi','Kolkata']
seasons = ['Kharif','Rabi','Zaid']
base_price = {'Tomato':1800,'Onion':1500,'Paddy':2200,'Wheat':2400,'Maize':2000,'Potato':1200}

data = []
for i in range(5500):
    crop = np.random.choice(crops)
    region = np.random.choice(regions)
    season = np.random.choice(seasons)
    month = np.random.randint(1,13)
    rainfall = np.random.randint(0,200)
    temp = np.random.randint(18,40)
    price = base_price[crop] + (rainfall*2) - (temp*10) + np.random.randint(-300,300)
    data.append([crop,region,season,month,rainfall,temp,price])

df = pd.DataFrame(data, columns=['crop','region','season','month','rainfall','temperature','price'])
df.to_csv('dataset.csv', index=False)
print("Dataset created:", len(df))

le_crop, le_region, le_season = LabelEncoder(), LabelEncoder(), LabelEncoder()
df['crop_enc'] = le_crop.fit_transform(df['crop'])
df['region_enc'] = le_region.fit_transform(df['region'])
df['season_enc'] = le_season.fit_transform(df['season'])

X = df[['crop_enc','region_enc','season_enc','month','rainfall','temperature']]
y = df['price']
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("R2 Score:", r2_score(y_test,pred))
print("MAE:", mean_absolute_error(y_test,pred))

pickle.dump((model,le_crop,le_region,le_season), open('crop_model.pkl','wb'))
print("Model saved!")