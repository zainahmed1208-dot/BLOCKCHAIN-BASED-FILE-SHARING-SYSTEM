from flask import Flask

UPLOAD_FOLDER = 'uploads'
DOWNLOAD_FOLDER = 'downloads'

app = Flask(__name__)
app.config['ENV'] = 'development'
app.secret_key = "f1006dcd31a6ec5023b9b964cd4556da"
app.config['UPLOAD_FOLDER'] = "C:\\Users\\91779\\Desktop\\uploadm"
app.config['DOWNLOAD_FOLDER'] = "C:\\Users\\91779\\Desktop\\downloadm"
app.config['ALLOWED_EXTENSIONS'] = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
app.config['BUFFER_SIZE'] = 64 * 1024
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
