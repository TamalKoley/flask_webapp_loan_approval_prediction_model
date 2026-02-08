from flask import Flask,request,render_template;
import pickle;

application=Flask(__name__);
app=application;

scalar_model=pickle.load(open('models/scalar_model.pkl','rb'))
grid_predict_model=pickle.load(open('models/grid_model.pkl','rb'))

@app.route('/',methods=['POST','GET'])
def predict():
    if request.method=='POST':
        age=int(request.form.get('age'));
        experience=int(request.form.get('experience'));
        income=int(request.form.get('income'))
        family_members=int(request.form.get('family_members'));
        credit_score=float(request.form.get('credit_score'));
        education=int(request.form.get('education'));
        mortgage=int(request.form.get('mortgage'));
        security_account=int(request.form.get('security_account'))
        cd_account=int(request.form.get('cd_account'))
        online_banking=int(request.form.get('online_banking'))
        credit_cards=int(request.form.get('credit_cards'))
        input_val_scaled=scalar_model.transform([[age,experience,income,family_members,credit_score,education,mortgage,security_account
                                                  ,cd_account,online_banking,credit_cards]]);
        pred_val=grid_predict_model.predict(input_val_scaled);
        if pred_val[0]==0:
            results='Not Approved'
        else:
            results='Approved'
        return render_template('predict.html',results=results)
    else:
        return render_template('predict.html')


if __name__=='__main__':
    app.run(host='0.0.0.0')
