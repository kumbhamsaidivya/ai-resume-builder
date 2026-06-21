from flask import Flask,render_template,request
from ai.resume_generator import generate_resume
from ai.cover_generator import generate_cover

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate',methods=['POST'])
def generate():
    data=request.form.to_dict()
    return render_template('result.html',
        resume=generate_resume(data),
        cover=generate_cover(data),
        score=88)

if __name__=='__main__':
    app.run(debug=True)
