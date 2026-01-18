from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine, init_db, Profile, Project, Skill, Experience, Education

# Initialize DB
init_db()

app = FastAPI(title="Me-API Playground", description="API for my candidate profile")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all for now, can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to Me-API! Visit /docs for the API playground."}


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Pydantic Models for Response/Request
class SkillBase(BaseModel):
    name: str
    category: Optional[str] = "General"
    proficiency: Optional[int] = 1

class SkillOut(SkillBase):
    id: int
    class Config:
        orm_mode = True

class ProjectBase(BaseModel):
    title: str
    description: str
    link: Optional[str] = None

class ProjectOut(ProjectBase):
    id: int
    skills: List[SkillOut] = []
    class Config:
        orm_mode = True

class ProfileBase(BaseModel):
    name: str
    email: str
    bio: Optional[str] = None
    github_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    portfolio_url: Optional[str] = None

class ProfileOut(ProfileBase):
    id: int
    class Config:
        orm_mode = True

class ExperienceBase(BaseModel):
    company: str
    role: str
    start_date: str
    end_date: Optional[str] = None
    description: Optional[str] = None

class ExperienceOut(ExperienceBase):
    id: int
    class Config:
        orm_mode = True

class EducationBase(BaseModel):
    institution: str
    degree: str
    start_date: str
    end_date: Optional[str] = None
    grade: Optional[str] = None
    description: Optional[str] = None

class EducationOut(EducationBase):
    id: int
    class Config:
        orm_mode = True

# --- Endpoints ---

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "API is live"}

@app.get("/profile", response_model=ProfileOut)
def get_profile(db: Session = Depends(get_db)):
    profile = db.query(Profile).first()
    if not profile:
        return {} # Return empty or handle 404 client side, or rely on seed
    return profile

@app.put("/profile", response_model=ProfileOut)
def update_profile(profile_data: ProfileBase, db: Session = Depends(get_db)):
    profile = db.query(Profile).first()
    if not profile:
        profile = Profile(**profile_data.dict())
        db.add(profile)
    else:
        for key, value in profile_data.dict().items():
            setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile

@app.get("/projects", response_model=List[ProjectOut])
def get_projects(skill: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Project)
    if skill:
        query = query.filter(Project.skills.any(Skill.name.ilike(f"%{skill}%")))
    return query.all()

@app.get("/skills", response_model=List[SkillOut])
def get_skills(db: Session = Depends(get_db)):
    return db.query(Skill).all()

@app.get("/skills/top", response_model=List[SkillOut])
def get_top_skills(db: Session = Depends(get_db)):
    # Return top 5 skills by proficiency
    return db.query(Skill).order_by(Skill.proficiency.desc()).limit(5).all()

@app.get("/experience", response_model=List[ExperienceOut])
def get_experience(db: Session = Depends(get_db)):
    return db.query(Experience).all()

@app.get("/education", response_model=List[EducationOut])
def get_education(db: Session = Depends(get_db)):
    return db.query(Education).all()

@app.get("/search")
def search(q: str, db: Session = Depends(get_db)):
    # Simple search across projects and skills
    projects = db.query(Project).filter(Project.title.ilike(f"%{q}%") | Project.description.ilike(f"%{q}%")).all()
    skills = db.query(Skill).filter(Skill.name.ilike(f"%{q}%")).all()
    
    return {
        "projects": [p.title for p in projects],
        "skills": [s.name for s in skills]
    }

# --- Seeding Endpoint (for ease of use) ---
@app.post("/seed")
def seed_data(db: Session = Depends(get_db)):
    # Check if data exists
    if db.query(Profile).first():
       # Clean wipe for re-seeding with new data
       db.query(Profile).delete()
       db.query(Project).delete()
       db.query(Skill).delete()
       db.query(Experience).delete()
       db.query(Education).delete()
       # Also clear associations
       # (SQLAlchemy cascade might not be set up perfectly for M2M, but this is a playground)
       db.commit()

    # Profile
    profile = Profile(
        name="Karan Dhiman",
        email="231230030@nitdelhi.ac.in",
        bio="B.Tech graduate in Electrical Engineering from NIT Delhi with a passion for IoT, Embedded Systems, and Control Systems.",
        github_url=None, # Not provided
        linkedin_url=None, # Not provided
        portfolio_url=None # Not provided
    )
    
    # Skills
    # Core EE
    s_machines = Skill(name="Electrical Machines", category="Core Electrical", proficiency=4)
    s_power = Skill(name="Power Systems", category="Core Electrical", proficiency=4)
    s_control = Skill(name="Control Systems", category="Core Electrical", proficiency=5)
    
    # Programming
    s_c = Skill(name="C", category="Programming", proficiency=4)
    s_cpp = Skill(name="C++", category="Programming", proficiency=4)
    s_py = Skill(name="Python", category="Programming", proficiency=4)
    s_arduino = Skill(name="Arduino", category="Programming", proficiency=5)
    
    # Tools
    s_matlab = Skill(name="MATLAB", category="Tools", proficiency=4)
    s_simulink = Skill(name="Simulink", category="Tools", proficiency=4)
    s_autocad = Skill(name="AutoCAD", category="Tools", proficiency=3)
    
    # Domain
    s_iot = Skill(name="IoT & Embedded Systems", category="Domain", proficiency=5)
    s_cyber = Skill(name="Cyber Security", category="Domain", proficiency=3)

    db.add_all([s_machines, s_power, s_control, s_c, s_cpp, s_py, s_arduino, s_matlab, s_simulink, s_autocad, s_iot, s_cyber])
    
    # Projects
    p1 = Project(title="Arduino-based Temperature Controlled Fan", 
                 description="Designed a system that adjusts fan speed based on temperature using Arduino sensors and control logic.", 
                 link=None)
    p1.skills = [s_arduino, s_iot, s_c]

    p2 = Project(title="Ball Balancing Beam with PID Controller", 
                 description="Implemented a PID control system to balance a ball on a beam, demonstrating control system concepts.", 
                 link=None)
    p2.skills = [s_control, s_matlab, s_arduino]

    db.add_all([p1, p2])

    # Experience (Internships)
    e1 = Experience(company="Satluj Jal Vidyut Nigam Limited (SJVNL)", 
                    role="Intern", 
                    start_date="2023-06", # Approximate summer
                    end_date="2023-08",
                    description="Worked in generator/transformer hall at NJHPS; field training at RHPS; hands-on exposure to hydroelectric project at SJVNL.")
    
    db.add(e1)

    # Education
    edu1 = Education(institution="National Institute of Technology, Delhi",
                     degree="B.Tech. in Electrical Engineering",
                     start_date="2019",
                     end_date="2023",
                     grade="CGPA: 6.23/10",
                     description="Won Silver and Bronze medals in Powerlifting. Active in technical workshops.")
    
    edu2 = Education(institution="Ambience Public School, New Delhi",
                     degree="Class XII (CBSE)",
                     start_date="2022",
                     end_date="2023",
                     grade="87.6%")

    edu3 = Education(institution="Ambience Public School, New Delhi",
                     degree="Class X (CBSE)",
                     start_date="2020",
                     end_date="2021",
                     grade="96.6%")

    db.add_all([profile, edu1, edu2, edu3])

    db.commit()
    return {"message": "Database seeded with Karan Dhiman's data!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
