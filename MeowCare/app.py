from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


my_pet_registry = [
    {"name": "Pinto", "type": "Cat", "mood": "Sleepy Gremlin"},
    {"name": "BunBun", "type": "Rabbit", "mood": "Chewing on baseboards"},
    {"name": "Pip", "type": "Bird", "mood": "Singing beautifully"}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/booking')
def booking():
    return render_template('booking.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
        new_pet = {
            "name": request.form.get('petName'),
            "type": request.form.get('petType'),
            "mood": request.form.get('petMood')
        }
        my_pet_registry.append(new_pet)
        return redirect(url_for('dashboard'))
    return render_template('dashboard.html', pets=my_pet_registry)

if __name__ == '__main__':
    app.run(debug=True)