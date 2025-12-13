import pickle
from flask import Flask, request, jsonify
import mlflow

global model
global MODEL_ID

def prepare_mlflow_model():
    
    global model
    global MODEL_ID

    print('Mlflow function')
    RUN_ID = 'f92415a4814446b1879e5a19f2f2f0fa'
    MODEL_ID = 'm-bf0ac6be8cdb4b818ccb9dbe57e394f6'

    mlflow.set_tracking_uri('http://127.0.0.1:5000')
    mlflow.set_experiment('duration-prediction-exp')

    print('Downloading a model')
    # model = mlflow.pyfunc.load_model(f'runs:/{RUN_ID}/models_mlflow')
    model = mlflow.pyfunc.load_model(f'mlflow-artifacts:/1/models/{MODEL_ID}/artifacts')
    print('Download completed')

def prepare_features(ride):
    features = {}
    features['PU_DO'] = '%s_%s' % (ride['PULocationID'], ride['DOLocationID'])
    features['trip_distance'] = ride['trip_distance']
    return features


def predict(features):
    predictions = model.predict(features)

    return predictions[0]

app = Flask('duration-predictor')

@app.route('/predict', methods = ['POST'])
def predict_endpoint():
    prepare_mlflow_model()
    ride = request.get_json()
    features = prepare_features(ride)
    prediction = predict(features)

    result = {
        'duration': prediction,
        'model_id': MODEL_ID
    }

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, host = '0.0.0.0', port = 9696)