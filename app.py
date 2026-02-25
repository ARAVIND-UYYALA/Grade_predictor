from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/validate', methods=['POST'])
def validate():
    usern = request.form.get('uname')
    pdw = request.form.get('password')

    if usern == "Aravind" and pdw == "1234":
        return render_template('grade.html')
    else:
        return render_template("index.html", error="Invalid Username or Password")


@app.route('/grade')
def grade():
    return render_template('grade.html')


@app.route('/Predict', methods=['POST'])
def Predict():
    from sklearn.svm import SVC

    inputs = [[28],[35],[55],[60],[74],[100]]
    outputs = ['fail','pass','second class','first class','just miss','distinction']

    model = SVC()
    model.fit(inputs, outputs)
    
    num1 = int(request.form.get('num1'))
    num2 = int(request.form.get('num2'))
    res = model.predict([[num1], [num2]])

    return render_template(
        'test.html',
        s1=res[0],
        m1=num1,
        s2=res[1],
        m2=num2
    )


if __name__ == "__main__":
    app.run(debug=True)