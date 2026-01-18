from sqlalchemy import create_engine, Column, Integer, String, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship


DATABASE_URL = "sqlite:///./me_api_v2.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Association table for Project <-> Skill (Many-to-Many)
project_skills = Table(
    'project_skills', Base.metadata,
    Column('project_id', Integer, ForeignKey('projects.id')),
    Column('skill_id', Integer, ForeignKey('skills.id'))
)

class Profile(Base):
    __tablename__ = "profile"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String)
    bio = Column(Text)
    github_url = Column(String)
    linkedin_url = Column(String)
    portfolio_url = Column(String)

class Skill(Base):
    __tablename__ = "skills"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, unique=True)
    category = Column(String) # e.g., 'frontend', 'backend', 'tool'
    proficiency = Column(Integer) # 1-5

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    link = Column(String)
    skills = relationship("Skill", secondary=project_skills, backref="projects")

class Experience(Base):
    __tablename__ = "experience"
    id = Column(Integer, primary_key=True, index=True)
    company = Column(String)
    role = Column(String)
    start_date = Column(String)
    end_date = Column(String)
    description = Column(Text)


class Education(Base):
    __tablename__ = "education"
    id = Column(Integer, primary_key=True, index=True)
    institution = Column(String)
    degree = Column(String)
    start_date = Column(String)
    end_date = Column(String)
    grade = Column(String) # e.g. CGPA or Percentage
    description = Column(Text)

def init_db():
    Base.metadata.create_all(bind=engine)
