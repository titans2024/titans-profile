# app.py (Flask Backend)
from flask import Flask, render_template

app = Flask(__name__)

# Your profile data
profile_data = {
    "name": "Muthukumaran",
    "title": "Software developer",
    "about": "Electronics engineer with a strong enthusiasm for software development, transitioning into a software developer role over the past 2.5 years. Passionate about solving complex problems, delivering effective solutions, and developing new features. Highly interested in DevOps practices and operations, with a keen desire to expand expertise in automation, deployment, and cloud technologies.",
    "skills": ["Python", "linux", "aws", "Devops", "Docker", "Kubernetes", "bash", "Git", "CI/CD", "Terraform","mongoDB"],
    "projects": [
        {
            "title": "VM's resource monitoring and employee tracking application", 
            "description": "resourecs and employee tracking application",
            "tech": ["python", "mongoDB"],
            "link": "#"
        },
        {
            "title": "Slicer for 3D Bio-printing", 
            "description": "convert stl object to gcode for 3D Bio-printing",
            "tech": ["python","serial communication"],
            "link": "#"
        },
        {
            "title": "machine control software for 3D Bio-printing", 
            "description": "control the 3D Bio-printing machine",
            "tech": ["python","kivy", "serial communication"],
            "link": "#"
        }
    ],
    "contact": {
        "email": "titansmuthu@gmail.com",
        "github": "https://github.com/titans2024",
        "linkedin": "https://linkedin.com/in/muthukumaran-v-48a411224"
    }
}

@app.route('/')
def home():
    return render_template('index.html', data=profile_data)

if __name__ == '__main__':
    app.run(debug=True)