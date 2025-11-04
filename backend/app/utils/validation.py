from functools import wraps
from flask import request, jsonify

def validate_fields(**field_rules):
    """
    Decorator for validating fields of POST requests.

    You can combine rules by using a list.

    Available rules:
        string: Field must be a string
        int: Field must be an integer
        bool: Field must be a boolean
        no-string: Field cannot be a string
        no-int: Field cannot be an integer
        alpha: Field must contain only letters

    Examples:
        @validate_fields(name='string', age='int')
        @validate_fields(name=['string', 'alpha'])
    """
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            data = request.json

            if not data:
                return jsonify({"error": "Request body is required"}), 400
            
            for field, rules in field_rules.items():
                if field not in data:
                    return jsonify({"error": f"Field {field} is required"}), 400
                
                if isinstance(rules, str):
                    rules = [rules]
                
                for rule in rules:
                    rule = rule.lower()
                    value = data[field]
                    if rule == "string":
                        if not isinstance(value, str):
                            return jsonify({"error": f"Field {field} must be a string"}), 400
                    elif rule == "int":
                        if not isinstance(value, int):
                            return jsonify({"error": f"Field {field} must be an integer"}), 400
                    elif rule == "bool":
                        if not isinstance(value, bool):
                            return jsonify({"error": f"Field {field} must be a bool"}), 400
                    elif rule == "no-string":
                        if isinstance(value, str):
                            return jsonify({"error": f"Field {field} cannot be a string"}), 400
                    elif rule == "no-int":
                        if isinstance(value, int) and not isinstance(value, bool):
                            return jsonify({"error": f"Field {field} cannot be an integer"}), 400
                    elif rule == "alpha":
                        if not value.isalpha():
                            return jsonify({"error": f"Field {field} must only contain letters"}), 400
            return f(*args, **kwargs)
        return decorated
    return decorator

def handle_errors(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValueError as e:
            return jsonify({"error:": str(e)}), 400
        except Exception as e:
            return jsonify({"error:": f"Internal server error - {str(e)}"}), 500
    return decorated