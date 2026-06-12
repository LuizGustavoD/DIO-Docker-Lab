from flask import Blueprint, jsonify, request

from service.main_service import (
	create_student,
	delete_student,
	get_student_by_id,
	list_students,
	update_student,
)

main_bp = Blueprint('main', __name__)


@main_bp.get('/')
def get_students():
	students = list_students()
	return jsonify(students), 200


@main_bp.get('/<int:student_id>')
def get_student(student_id):
	student = get_student_by_id(student_id)
	if student is None:
		return jsonify({'message': 'Aluno não encontrado'}), 404
	return jsonify(student), 200


@main_bp.post('/')
def post_student():
	data = request.get_json(silent=True) or {}
	missing_fields = [field for field in ('nome', 'email', 'data_nascimento') if field not in data]
	if missing_fields:
		return jsonify({'message': 'Campos obrigatórios ausentes', 'fields': missing_fields}), 400

	try:
		student = create_student(data)
	except ValueError as error:
		return jsonify({'message': str(error)}), 400
	return jsonify(student), 201


@main_bp.put('/<int:student_id>')
def put_student(student_id):
	data = request.get_json(silent=True) or {}
	try:
		student = update_student(student_id, data)
	except ValueError as error:
		return jsonify({'message': str(error)}), 400

	if student is None:
		return jsonify({'message': 'Aluno não encontrado'}), 404
	return jsonify(student), 200


@main_bp.delete('/<int:student_id>')
def remove_student(student_id):
	deleted = delete_student(student_id)
	if not deleted:
		return jsonify({'message': 'Aluno não encontrado'}), 404
	return jsonify({'message': 'Aluno removido com sucesso'}), 200


