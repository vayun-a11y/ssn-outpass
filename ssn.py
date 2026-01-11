from appwrite.client import Client
from appwrite.services.databases import Databases

# Initialize Appwrite client
client = Client()
client.set_endpoint('https://hostelgatepass.ssn.edu.in/v1')
client.set_project('ssn-gatepass-1')
client.set_session('eyJpZCI6IjI0MTA3MDQiLCJzZWNyZXQiOiJjZTQxZGI0OGU4M2MyZTY0MWUwNTEzYTI5OTVjYmMwZTUyOGNiMjNiZDAyOTljYTIzNzY2ZGIyMzgyYzhhNjgxNjdkODJkZWVkZTliOGU2YTRiMWRjYzY3YzIwNzQ5NjMzYzA4NzI2YTkzMTdkNzI4OGI1MjI1OTFlZDY1MjQwYjgyMjVmM2NhYzliNjhiN2M2YmNhOTEzZTFkYjFkZmQwZTY4OWQ0ODE4NDY2NmNlNmU1OTFjNzczOGZiNGUxODY2ZGZkNzdlNTZlZjI5YmUwMDk3NTE3MWM1OGNjZmNjMjJkNDFjODhiNmViMmJiNzMzM2Q5NzQ2Yjk0NTM1YTQ3In0%3D%3D%3D%3D%3D%3D%3D%3D')  # Get from browser

databases = Databases(client)

# Update your pending request to approved
databases.delete_document(
    database_id='ssndb',
    collection_id='gatepassRequests',
    document_id='696358a2dd4ed2f882f5',  # The ID of your pending request
   
    
)



"""\
databases.listDocuments('ssndb', 'gatepassRequests', [
    Appwrite.Query.equal('students', currentUser.$id),
    Appwrite.Query.orderDesc('$createdAt')
]).then(result => {
    console.log('=== YOUR REQUESTS ===');
    result.documents.forEach(doc => {
        console.log('─────────────────────');
        console.log('REQUEST ID:', doc.$id);
        console.log('Type:', doc.requestType);
        console.log('Status:', doc.status);
        console.log('Departure:', doc.startDate);
        console.log('Supervisor:', doc.supervisorApproval);
        console.log('Warden:', doc.wardenApproval);
    });
});


data={
        'status': 'approved',
        'mentorApproval': 'approved',
        'supervisorApproval': 'approved',  # If needed
        'wardenApproval': 'approved'
    }
"""