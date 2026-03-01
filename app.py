from flask import Flask, jsonify
from flask_restx import Api, Resource

app = Flask(__name__)
api = Api(app, version='1.0', title='Test API',
          description='A simple Test API', doc='/docs')

ns = api.namespace('api', description='API operations')


@app.route('/', methods=['GET'])
def index():
    """Root endpoint."""
    return jsonify({'message': 'API is running'}), 200


@ns.route('/hello')
class Hello(Resource):
    """Basic API endpoint that returns a greeting message."""
    def get(self):
        return {'message': 'Hello, World!'}, 200


@ns.route('/health')
class Health(Resource):
    """Health check endpoint."""
    def get(self):
        return {'status': 'healthy'}, 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
