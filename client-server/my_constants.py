from flask import Flask
from pyparsing import C

UPLOAD_FOLDER = 'uploads'
DOWNLOAD_FOLDER = 'downloads'

app = Flask(__name__)
app.secret_key = "f1006dcd31a6ec5023b9b964cd4556da"
app.config['UPLOAD_FOLDER'] = "C:\\Users\\91779\\Desktop\\uploadc"
app.config['DOWNLOAD_FOLDER'] ="C:\\Users\\91779\\Desktop\\downloadc"
app.config['ALLOWED_EXTENSIONS'] = set(['txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'])
app.config['SERVER_IP'] = '127.0.0.1:5111'
app.config['NODE_ADDR'] = {'Host' : '127.0.0.2', 'Port' : 5113}

app.config['BUFFER_SIZE'] = 64 * 1024
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
