from flask import Flask, request, render_template
from sklearn.preprocessing import LabelEncoder
import numpy as np
import pandas as pd
import pickle



##########################################||load dataset||######################################
data=pd.read_csv("datasets/dataset.csv")
symptom_description=pd.read_csv("datasets/symptom_Description.csv")
symptom_precaution=pd.read_csv("datasets/symptom_precaution.csv")

#new data
symptom_cols=[f"Symptom_{i}" for i in range(1,18)]
new_data=(
    data[symptom_cols]
    .stack()
    .str.get_dummies()
    .groupby(level=0).max()
)
new_data["Disease"]=data["Disease"]

X=new_data.drop("Disease",axis=1)
Y=new_data["Disease"]
###############################################################################################

#load model
svc=pickle.load(open("models/svc.pkl","rb"))

app=Flask(__name__)

##############################||Custome and helping functions||###################################
le=LabelEncoder()
encoded_Y=le.fit_transform(Y)

# inverse encoded_Y (numbers->words)
arr=[]
for i in range(41):
  arr.append(i)

original=le.inverse_transform(arr)

# diseases and symptoms dicts
diseases_dict={}
symptoms_dict={}

for i, disease in enumerate(original):
  diseases_dict[i]=disease
for i, symptom in enumerate(X.columns):
  symptoms_dict[symptom.strip()]=i

#Helper function
def helper(disease):

  description=symptom_description[symptom_description["Disease"]==disease]["Description"]
  desc=" ".join([w for w in description])

  precautions=symptom_precaution[symptom_precaution["Disease"]==disease][["Precaution_1","Precaution_2"]]
  precautions=[col for col in precautions.values][0]
  precautions=", ".join(precautions)

  return desc,precautions

#model prediction function
def get_predicted_value(symptoms):
  input_vector=np.zeros(len(symptoms_dict))
  for symptom in symptoms:
    input_vector[symptoms_dict[symptom]]=1

  return diseases_dict[svc.predict([input_vector])[0]]

###################################################################################################

#creating routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict',methods=['POST','GET'])
def predict():
    if request.method=='POST':
        symptoms=request.form.get('symptoms')

        symptoms = [s.strip() for s in symptoms.split(',')]
        disease = get_predicted_value(symptoms)
        desc, prec = helper(disease)

        return render_template("index.html",predicted_disease=disease, dis_description=desc, dis_precaution=prec)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/developer')
def developers():
    return render_template('developer.html')



#python_main
if __name__=="__main__":
    app.run(debug=True)

