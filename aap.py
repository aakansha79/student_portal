from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
@login_required
def api_resources():
# filter by type if provided
rtype = request.args.get('type')
if rtype:
filtered = [r for r in resources if r['type'] == rtype]
else:
filtered = resources
return jsonify({ 'count': len(filtered), 'resources': filtered })


# API to add a resource (teacher/admin would use this) - demo only
@app.route('/api/resources', methods=['POST'])
@login_required
def add_resource():
data = request.json or {}
new_id = max(r['id'] for r in resources) + 1 if resources else 1
entry = {
'id': new_id,
'title': data.get('title', 'Untitled'),
'type': data.get('type', 'note'),
'content': data.get('content', ''),
'date': datetime.date.today().isoformat()
}
resources.append(entry)
return jsonify({'status': 'ok', 'resource': entry}), 201


# API to get a single resource
@app.route('/api/resources/<int:rid>')
@login_required
def get_resource(rid):
r = next((x for x in resources if x['id'] == rid), None)
if not r:
return jsonify({'error': 'Not found'}), 404
return jsonify(r)


# Simple user registration endpoint for demo
@app.route('/register', methods=['GET', 'POST'])
def register():
if request.method == 'POST':
name = request.form.get('name')
email = request.form.get('email')
password = request.form.get('password')
if email in users:
flash('User already exists.', 'danger')
else:
users[email] = {'name': name, 'password': hashlib.sha256(password.encode()).hexdigest()}
flash('Registration successful. Please log in.', 'success')
return redirect(url_for('login'))
return render_template('login.html')


if __name__ == '__main__':
app.run(debug=True)