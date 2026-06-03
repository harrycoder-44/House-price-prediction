from flask import Flask, render_template, request
import pickle


app = Flask(__name__)
model = pickle.load(open("C:/Users/haris/OneDrive/Desktop/linear regression/model/linear_model.pkl","rb"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict" , methods=["POST"])
def predict():
    area = float (request.form["area"])
    price = model.predict([[area]])
    return render_template("index.html",prediction=f"Estimated price:  {price[0]:,.2f}")
    

    
if __name__== "__main__" :
     app.run(debug=True)
