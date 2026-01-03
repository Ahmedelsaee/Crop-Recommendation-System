import joblib
import pandas as pd
from flask import Flask,request,jsonify

app=Flask(__name__)
with open('crop_recommendation_randomforest_model.pkl','rb') as f:
    model=joblib.load(f)
with open('label_encoder.pkl','rb') as f:
    encoder=joblib.load(f)


def make_prediction(data):
    prediction=model.predict(data)
    prediction_labels=encoder.inverse_transform(prediction)
    return prediction_labels


@app.route('/predict',methods=['GET','POST'])
def predict():
    if request.method=='GET':
        return jsonify({'response':'Please Use POST Method To Make Prediction'})
    data=request.get_json()
    features=data['features']
    data=pd.DataFrame([features])
    pred=make_prediction(data)

    out={}
    cnt=1
    for p in pred:
        out[f'prediction_{cnt}']=p
        cnt+=1

    return jsonify(out)

@app.route('/Crop Recommendation',methods=['GET','POST'])
def home():
    return jsonify({'response':'Welcome to the Crop Recommendation Prediction API'})

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)