from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from appwrite.client import Client
from appwrite.services.databases import Databases
from appwrite.query import Query
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Appwrite configuration
client = Client()
client.set_endpoint(os.getenv('APPWRITE_ENDPOINT', 'https://hostelgatepass.ssn.edu.in/v1'))
client.set_project(os.getenv('APPWRITE_PROJECT', 'ssn-gatepass-1'))
client.set_key(os.getenv('APPWRITE_API_KEY'))  # Required for server-side operations
databases = Databases(client)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/approve/<student_id>', methods=['POST'])
def approve_gatepass(student_id):
    try:
        requests = databases.list_documents(
            database_id='ssndb',
            collection_id='gatepassRequests',
            queries=[
                Query.equal('students', student_id),
                Query.equal('status', 'pending')
            ]
        )
        
        if not requests['documents']:
            return jsonify({
                'success': False,
                'message': f'No pending requests found for Student ID: {student_id}'
            })
        
        approved_count = 0
        for request in requests['documents']:
            approval_data = {
                'status': 'approved',
                'wardenApproval': 'approved'
            }
            
            if request['requestType'] == 'workingDayPass':
                approval_data['mentorApproval'] = 'approved'
            else:
                approval_data['mentorApproval'] = 'exempted'
            
            if request['requestType'] in ['weekendPass', 'eveningOutPass', 'holidayPass']:
                approval_data['supervisorApproval'] = 'approved'
            else:
                approval_data['supervisorApproval'] = 'exempted'
            
            databases.update_document(
                database_id='ssndb',
                collection_id='gatepassRequests',
                document_id=request['$id'],
                data=approval_data
            )
            approved_count += 1
        
        return jsonify({
            'success': True,
            'message': f'Successfully approved {approved_count} gatepass request(s)',
            'count': approved_count
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/create', methods=['POST'])
def create_gatepass():
    data = request.json
    
    try:
        start_date = datetime.strptime(data['startDate'], "%Y-%m-%d %H:%M")
        end_date = datetime.strptime(data['endDate'], "%Y-%m-%d %H:%M")
        
        if end_date <= start_date:
            return jsonify({'success': False, 'message': 'End date must be after start date'}), 400
        
        duration_days = max((end_date - start_date).days, 1)
        
        gatepass_data = {
            'requestType': data['requestType'],
            'place': data['place'],
            'startDate': start_date.isoformat(),
            'endDate': end_date.isoformat(),
            'purpose': data['purpose'],
            'students': data['studentId'],
            'status': 'approved',
            'wardenApproval': 'approved',
            'mentorApproval': 'exempted' if data['requestType'] != 'workingDayPass' else 'approved',
            'supervisorApproval': 'approved' if data['requestType'] in ['weekendPass', 'eveningOutPass', 'holidayPass'] else 'exempted',
            'numberOfDays': duration_days
        }
        
        new_request = databases.create_document(
            database_id='ssndb',
            collection_id='gatepassRequests',
            document_id='unique()',
            data=gatepass_data
        )
        
        return jsonify({
            'success': True,
            'message': 'Fake gatepass created successfully',
            'request': new_request
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/list/<student_id>', methods=['GET'])
def list_gatepasses(student_id):
    try:
        requests = databases.list_documents(
            database_id='ssndb',
            collection_id='gatepassRequests',
            queries=[Query.equal('students', student_id)]
        )
        
        return jsonify({
            'success': True,
            'gatepasses': requests['documents']
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/delete/<document_id>', methods=['DELETE'])
def delete_gatepass(document_id):
    try:
        databases.delete_document(
            database_id='ssndb',
            collection_id='gatepassRequests',
            document_id=document_id
        )
        return jsonify({
            'success': True,
            'message': f'Gatepass deleted successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)