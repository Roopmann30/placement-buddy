from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Role(Base):
    __tablename__ = "roles"
    
    role_id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String, unique=True, index=True)

class MockInterview(Base):
    __tablename__ = "mock_interviews"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    role_id = Column(Integer, ForeignKey("roles.role_id"))
    score = Column(Integer)
    feedback = Column(String)

class RoleProgress(Base):
    __tablename__ = "role_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    role_id = Column(Integer, ForeignKey("roles.role_id"))
    readiness_score = Column(Integer)
    strengths = Column(String)
    weaknesses = Column(String)
