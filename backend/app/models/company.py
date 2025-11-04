from database import db

class Company(db.Model):
    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

    applications = db.relationship("Application", back_populates="company")

    def __repr__(self):
        return f'<Company {self.name}>'