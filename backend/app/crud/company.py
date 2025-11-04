from database import db
from models.company import Company
from utils import db_helpers as dbh

def get_all_companies():
    return Company.query.all()

def get_company_by_id(company_id):
    return Company.query.filter_by(id=company_id).first_or_404()

def create_company(company_name):
    company = Company(name=company_name)
    db.session.add(company)
    dbh.safe_commit()
    return company