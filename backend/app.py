from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tutoring.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
CORS(app)

db = SQLAlchemy(app)

# Database Models
class Tutor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True)
    specialization = db.Column(db.String(200))
    hourly_rate = db.Column(db.Float, nullable=False)
    rating = db.Column(db.Float, default=4.5)
    sessions = db.Column(db.Integer, default=0)
    bio = db.Column(db.Text)
    available = db.Column(db.Boolean, default=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'specialization': self.specialization,
            'hourly_rate': self.hourly_rate,
            'rating': self.rating,
            'sessions': self.sessions,
            'bio': self.bio,
            'available': self.available
        }

class Module(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    level = db.Column(db.String(50))
    category = db.Column(db.String(50))
    duration_weeks = db.Column(db.Integer)
    price = db.Column(db.Float)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'level': self.level,
            'category': self.category,
            'duration_weeks': self.duration_weeks,
            'price': self.price
        }

class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(50))
    description = db.Column(db.Text)
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'))
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'type': self.type,
            'description': self.description,
            'module_id': self.module_id
        }

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_name = db.Column(db.String(100), nullable=False)
    student_email = db.Column(db.String(100), nullable=False)
    tutor_id = db.Column(db.Integer, db.ForeignKey('tutor.id'))
    module_id = db.Column(db.Integer, db.ForeignKey('module.id'))
    booking_date = db.Column(db.String(100))
    duration_hours = db.Column(db.Integer, default=1)
    total_price = db.Column(db.Float)
    status = db.Column(db.String(50), default='pending')
    notes = db.Column(db.Text)
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_name': self.student_name,
            'student_email': self.student_email,
            'tutor_id': self.tutor_id,
            'module_id': self.module_id,
            'booking_date': self.booking_date,
            'duration_hours': self.duration_hours,
            'total_price': self.total_price,
            'status': self.status,
            'notes': self.notes
        }

# Create tables and seed data
with app.app_context():
    db.create_all()
    
    # Check if data exists
    if Tutor.query.count() == 0:
        # Add modules
        modules = [
            Module(name='Python Programming', description='Learn Python from basics to advanced', 
                   level='Beginner to Advanced', category='Programming', duration_weeks=8, price=299),
            Module(name='JavaScript Full-Stack', description='React, Node.js, Express, MongoDB', 
                   level='Intermediate', category='Web Development', duration_weeks=10, price=399),
            Module(name='Cloud Computing', description='AWS, Azure, GCP fundamentals', 
                   level='Intermediate', category='Cloud', duration_weeks=6, price=349),
            Module(name='Cybersecurity', description='Network security, ethical hacking', 
                   level='Advanced', category='Security', duration_weeks=12, price=449),
            Module(name='Data Science', description='Python, Pandas, Machine Learning', 
                   level='Intermediate', category='Data', duration_weeks=10, price=399),
            Module(name='DevOps', description='Docker, Kubernetes, CI/CD', 
                   level='Advanced', category='DevOps', duration_weeks=8, price=379)
        ]
        db.session.add_all(modules)
        db.session.commit()
        
        # Add tutors
        tutors = [
            Tutor(name='Alice Chen', email='alice@example.com', 
                  specialization='Python, Data Science', hourly_rate=18.0, rating=4.9, sessions=230,
                  bio='Senior Data Scientist with 8 years of experience'),
            Tutor(name='Marcus V.', email='marcus@example.com',
                  specialization='JavaScript, React', hourly_rate=15.0, rating=4.8, sessions=180,
                  bio='Full-stack developer and React specialist'),
            Tutor(name='Priya Sharma', email='priya@example.com',
                  specialization='Cloud, AWS', hourly_rate=22.0, rating=4.95, sessions=310,
                  bio='AWS Solutions Architect with 10+ years of experience'),
            Tutor(name='James Okafor', email='james@example.com',
                  specialization='Cybersecurity', hourly_rate=20.0, rating=4.7, sessions=145,
                  bio='Certified Ethical Hacker and Security Consultant'),
            Tutor(name='Sarah Johnson', email='sarah@example.com',
                  specialization='Data Engineering', hourly_rate=19.0, rating=4.85, sessions=195,
                  bio='Data Engineer specializing in big data pipelines'),
            Tutor(name='Mike Rodriguez', email='mike@example.com',
                  specialization='DevOps', hourly_rate=21.0, rating=4.75, sessions=167,
                  bio='DevOps engineer with cloud-native expertise')
        ]
        db.session.add_all(tutors)
        db.session.commit()
        
        # Add resources
        resources = [
            Resource(title='Python Crash Course', type='Book', 
                     description='Complete Python programming guide', module_id=1),
            Resource(title="You Don't Know JS", type='Book',
                     description='Deep dive into JavaScript', module_id=2),
            Resource(title='AWS Cloud Practitioner Guide', type='Book',
                     description='AWS certification preparation', module_id=3),
            Resource(title='Cybersecurity Essentials', type='Book',
                     description='Network security fundamentals', module_id=4),
            Resource(title='Data Science Handbook', type='Book',
                     description='Machine Learning and AI concepts', module_id=5),
            Resource(title='Docker Mastery', type='Video',
                     description='Containerization with Docker', module_id=6),
            Resource(title='React Tutorial 2024', type='Video',
                     description='Modern React development', module_id=2),
            Resource(title='SQL 50 Exercises', type='Article',
                     description='Practice SQL queries', module_id=5),
            Resource(title='Git and GitHub Guide', type='Tool',
                     description='Version control with Git', module_id=6)
        ]
        db.session.add_all(resources)
        db.session.commit()

# API Routes
@app.route('/api/tutors', methods=['GET'])
def get_tutors():
    tutors = Tutor.query.all()
    return jsonify([tutor.to_dict() for tutor in tutors])

@app.route('/api/modules', methods=['GET'])
def get_modules():
    modules = Module.query.all()
    return jsonify([module.to_dict() for module in modules])

@app.route('/api/resources', methods=['GET'])
def get_resources():
    resources = Resource.query.all()
    return jsonify([resource.to_dict() for resource in resources])

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    data = request.get_json()
    
    tutor = Tutor.query.get(data.get('tutor_id'))
    if not tutor:
        return jsonify({'error': 'Tutor not found'}), 404
    
    duration = data.get('duration_hours', 1)
    total_price = tutor.hourly_rate * duration
    
    booking = Booking(
        student_name=data.get('student_name'),
        student_email=data.get('student_email'),
        tutor_id=data.get('tutor_id'),
        module_id=data.get('module_id'),
        booking_date=data.get('booking_date', datetime.now().isoformat()),
        duration_hours=duration,
        total_price=total_price,
        notes=data.get('notes', '')
    )
    
    db.session.add(booking)
    tutor.sessions += 1
    db.session.commit()
    
    return jsonify(booking.to_dict()), 201

@app.route('/api/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    if not query:
        return jsonify({'tutors': [], 'modules': []})
    
    tutors = Tutor.query.filter(
        (Tutor.name.contains(query)) | 
        (Tutor.specialization.contains(query))
    ).all()
    
    modules = Module.query.filter(
        (Module.name.contains(query)) | 
        (Module.description.contains(query))
    ).all()
    
    return jsonify({
        'tutors': [tutor.to_dict() for tutor in tutors],
        'modules': [module.to_dict() for module in modules]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
