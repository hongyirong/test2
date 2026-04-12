from flask import Flask, jsonify, send_from_directory
import os

# 使用绝对路径指定静态文件夹
static_folder = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'static')
app = Flask(__name__, static_folder=static_folder, static_url_path='')

# 健康检查端点
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy'})

# 根路径返回前端页面
@app.route('/')
def index():
    print(f"Static folder: {app.static_folder}")
    print(f"Current working directory: {os.getcwd()}")
    print(f"Index.html exists: {os.path.exists(os.path.join(app.static_folder, 'index.html'))}")
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)
