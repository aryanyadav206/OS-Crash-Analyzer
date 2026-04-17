from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
from analyzer import LogAnalyzer

app = Flask(__name__)
app.secret_key = 'super_secret_kernel_key'

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'txt', 'log'}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'logfile' not in request.files:
            flash('No file part')
            return redirect(request.url)
        
        file = request.files['logfile']
        
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            analyzer = LogAnalyzer(log_file=filepath, report_file=filepath + ".report")
            success = analyzer.analyze()
            
            if success:
                return render_template('results.html', stats=analyzer.stats, results=analyzer.results, filename=filename)
            else:
                flash('Error during analysis.')
                return redirect(request.url)
                
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
