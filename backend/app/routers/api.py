from flask import Blueprint, jsonify, request
from crud import company as company_crud
from utils.validation import handle_errors, validate_fields

api_bp = Blueprint("api", __name__)

@api_bp.route("/companies", methods=["GET"])
@handle_errors
def get_companies():
    companies = company_crud.get_all_companies()
    return jsonify([{"name": c.name} for c in companies])

@api_bp.route("/companies/<int:id>", methods=["GET"])
@handle_errors
def get_company(id):
    company = company_crud.get_company_by_id(id)
    return jsonify({"name": company.name})

@api_bp.route("/companies", methods=["POST"])
@handle_errors
@validate_fields(name="alpha")
def create_company():
    data = request.json
    company = company_crud.create_company(data["name"])
    return jsonify({"id": company.id, "name": company.name}), 201