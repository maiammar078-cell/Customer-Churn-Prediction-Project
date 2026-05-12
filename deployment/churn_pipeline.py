import pandas as pd
import joblib

class ChurnPredictor:
    def __init__(self):
        
        self.gender_encoder = joblib.load('Models/Gender_labelEncoder.pkl')
        self.geography_encoder = joblib.load('Models/Geography_encoder.pkl')
        self.scaler = joblib.load('Models/scaler.pkl')
        self.model = joblib.load('Models/lgbm_tuned_v1.pkl')
        

    def preprocess(self, df):

    
        df['Gender'] = self.gender_encoder.transform(df['Gender'])

    
        geo_encoded = self.geography_encoder.transform(df[['Geography']]).toarray()

    
        geo_df = pd.DataFrame(
        geo_encoded,
        columns=self.geography_encoder.get_feature_names_out(['Geography']))

      
        df = df.drop('Geography', axis=1)


        df = pd.concat([df.reset_index(drop=True), geo_df], axis=1)

        features = df.columns
        X = df[features]

        X_scaled = self.scaler.transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

        return X_scaled
    
    def predict(self, customer_data):
        df = pd.DataFrame([customer_data])

        X_processed = self.preprocess(df)

        prediction = self.model.predict(X_processed)[0]

        return prediction



predictor = ChurnPredictor()